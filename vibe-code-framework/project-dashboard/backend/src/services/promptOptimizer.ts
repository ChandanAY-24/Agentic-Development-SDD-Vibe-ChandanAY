export type PromptPattern = 'zero-shot' | 'few-shot' | 'chain-of-thought' | 'role-rose';

export interface PromptModeDecision {
  patterns: PromptPattern[];
  label: string;
  requiresExamples: boolean;
  reasoningSteps?: string[];
}

export interface WeightedKeyword {
  term: string;
  searchTerm: string;
  weight: number;
  category: 'id_path' | 'symbol' | 'domain' | 'verb' | 'alias';
}

export interface OptimizedKeywordsResult {
  rawKeywords: string[];
  searchTerms: string[];
  weighted: WeightedKeyword[];
}

const STOP_WORDS = new Set([
  'what', 'when', 'where', 'which', 'who', 'why', 'how', 'the', 'and', 'for',
  'with', 'that', 'this', 'from', 'about', 'have', 'has', 'are', 'was', 'were',
  'can', 'you', 'show', 'tell', 'list', 'find', 'project', 'history', 'last',
  'please', 'help', 'want', 'need', 'just', 'like', 'make', 'could', 'would',
  'should', 'into', 'using', 'used', 'based', 'properly', 'given',
]);

const ACTION_VERBS = new Set([
  'add', 'audit', 'build', 'check', 'create', 'debug', 'design', 'edit',
  'explain', 'extract', 'fix', 'implement', 'inspect', 'migrate', 'optimize',
  'plan', 'refactor', 'review', 'run', 'test', 'update', 'verify', 'write',
]);

const DOMAIN_ALIASES: Record<string, string[]> = {
  auth: ['authentication', 'session'],
  db: ['database', 'schema'],
  perf: ['performance', 'latency'],
  ui: ['frontend', 'component'],
  test: ['tests', 'assert'],
  sec: ['security', 'owasp'],
  rose: ['role-based', 'objective'],
  cot: ['chain-of-thought', 'reasoning'],
  api: ['endpoint', 'route'],
};

const ID_PATTERN = /\b(?:FEAT|TASK|AGENT|AC|EVAL)-\d+(?:-\d+)?\b/gi;
const PATH_PATTERN = /(?:[a-zA-Z0-9_.-]+\/)+[a-zA-Z0-9_.-]+|\b[a-zA-Z0-9_.-]+\.(?:ts|tsx|js|jsx|py|md|sql|json|ya?ml|css|html)\b/gi;
const BACKTICK_PATTERN = /`([^`]{2,64})`/g;

function isCodeSymbol(token: string): boolean {
  return /[a-z][A-Z]/.test(token) || /_[a-zA-Z0-9]/.test(token);
}

/**
 * 5-Stage deterministic key-term extraction & keyword optimization:
 * 1. Preserve spec/task IDs, file paths, and code symbols before splitting.
 * 2. Filter conversational filler and stop words.
 * 3. Score by entity priority (IDs/paths > symbols > domain nouns > verbs).
 * 4. Expand terse shorthand via bounded domain aliases (max +2/term).
 * 5. Return deduplicated core keywords and capped search terms.
 */
export function optimizePromptKeywords(
  query: string,
  maxCore = 8,
  maxTotal = 10
): OptimizedKeywordsResult {
  if (!query || !query.trim()) {
    return { rawKeywords: [], searchTerms: [], weighted: [] };
  }

  const scored = new Map<string, WeightedKeyword>();
  const addTerm = (
    term: string,
    weight: number,
    category: WeightedKeyword['category']
  ) => {
    const clean = term.trim();
    if (clean.length < 2) return;
    const key = clean.toLowerCase();
    const existing = scored.get(key);
    if (!existing || weight > existing.weight) {
      scored.set(key, { term: clean, searchTerm: key, weight, category });
    }
  };

  // Stage 1: Entity preservation
  for (const m of query.match(ID_PATTERN) ?? []) {
    addTerm(m.toUpperCase(), 3.0, 'id_path');
  }
  for (const m of query.match(PATH_PATTERN) ?? []) {
    addTerm(m, 3.0, 'id_path');
  }
  let match: RegExpExecArray | null;
  BACKTICK_PATTERN.lastIndex = 0;
  while ((match = BACKTICK_PATTERN.exec(query)) !== null) {
    addTerm(match[1], 2.5, 'symbol');
  }

  // Stage 2 & 3: Tokenize remaining words, strip filler, score by priority
  const tokens = query
    .replace(/[`'"?!.,()[\]{}:;]/g, ' ')
    .split(/\s+/)
    .map((t) => t.trim())
    .filter(Boolean);

  for (const token of tokens) {
    const lower = token.toLowerCase();
    if (lower.length < 3 && !DOMAIN_ALIASES[lower]) continue;
    if (STOP_WORDS.has(lower)) continue;

    if (isCodeSymbol(token)) {
      addTerm(token, 2.5, 'symbol');
    } else if (ACTION_VERBS.has(lower)) {
      addTerm(lower, 1.5, 'verb');
    } else {
      addTerm(token, 2.0, 'domain');
    }
  }

  const core = Array.from(scored.values())
    .sort((a, b) => b.weight - a.weight)
    .slice(0, maxCore);

  // Stage 4: Controlled domain alias expansion (capped at +2 aliases/term, maxTotal overall)
  const finalWeighted: WeightedKeyword[] = [...core];
  const seenSearch = new Set(core.map((c) => c.searchTerm));

  for (const item of core) {
    if (finalWeighted.length >= maxTotal) break;
    const aliases = DOMAIN_ALIASES[item.searchTerm];
    if (!aliases) continue;
    for (const alias of aliases.slice(0, 2)) {
      if (finalWeighted.length >= maxTotal) break;
      if (!seenSearch.has(alias)) {
        seenSearch.add(alias);
        finalWeighted.push({
          term: alias,
          searchTerm: alias,
          weight: 1.2,
          category: 'alias',
        });
      }
    }
  }

  return {
    rawKeywords: core.map((c) => c.term),
    searchTerms: finalWeighted.map((w) => w.searchTerm),
    weighted: finalWeighted,
  };
}

/**
 * Classifies a developer prompt into a Mixed-Pattern runtime composition
 * combining Zero-Shot, Few-Shot, Chain-of-Thought, and Role / ROSE-Based layers.
 */
export function selectPromptingMode(
  query: string,
  targetAgent = 'sdd'
): PromptModeDecision {
  const lower = query.toLowerCase();
  const needsFewShot =
    /\b(example|few-?shot|pattern|matching|format|schema|template|unit test|vitest|pytest|spec)\b/i.test(
      lower
    );
  const needsCoT =
    /\b(why|debug|error|fail|failing|root cause|design|architect|plan|trade-?off|refactor|migrate|audit|security|cot|chain-of-thought|optimize)\b/i.test(
      lower
    );
  const explicitRose =
    /\b(rose|role-?based|persona)\b/i.test(lower) || targetAgent !== 'sdd';

  const patterns: PromptPattern[] = [];
  if (explicitRose || needsCoT || needsFewShot) {
    patterns.push('role-rose');
  }
  if (needsCoT) {
    patterns.push('chain-of-thought');
  }
  if (needsFewShot) {
    patterns.push('few-shot');
  }
  if (!needsCoT && !needsFewShot) {
    patterns.push('zero-shot');
    if (!patterns.includes('role-rose')) {
      patterns.push('role-rose');
    }
  }

  const labelParts: string[] = [];
  if (patterns.includes('zero-shot')) labelParts.push('Zero-Shot');
  if (patterns.includes('role-rose')) {
    labelParts.push(patterns.includes('zero-shot') ? 'Role' : 'ROSE');
  }
  if (patterns.includes('chain-of-thought')) labelParts.push('CoT');
  if (patterns.includes('few-shot')) labelParts.push('Few-Shot');

  return {
    patterns,
    label: labelParts.join(' + '),
    requiresExamples: needsFewShot,
    reasoningSteps: needsCoT
      ? [
          '1. Inspect verified files, logs, and key-term matches.',
          '2. Identify root cause, scope constraints, and Non-Goal boundaries.',
          '3. Evaluate minimal trade-offs before proposing or editing code.',
          '4. Verify with exact commands/tests and cite [VERIFIED: path#Lline].',
        ]
      : undefined,
  };
}

export interface RuntimePromptEnvelopeOptions {
  roleTitle: string;
  targetAgent: string;
  projectName: string;
  projectRoot: string;
  query: string;
  decision: PromptModeDecision;
  keywords: OptimizedKeywordsResult;
  roleContract?: string;
  projectSummary: string;
  specExcerpt?: string;
  memoryExcerpt?: string;
  codeMatches: Array<{ path: string; line: number; snippet: string }>;
}

/**
 * Assembles the mixed-pattern ROSE + Zero-Shot/Few-Shot/CoT runtime system prompt.
 */
export function buildRuntimePromptEnvelope(opts: RuntimePromptEnvelopeOptions): string {
  const sections: string[] = [
    `Role (ROSE): ${opts.roleTitle} (@${opts.targetAgent}) for project "${opts.projectName}" (${opts.projectRoot}).`,
    `Active Prompting Pattern: ${opts.decision.label}`,
    opts.keywords.rawKeywords.length > 0
      ? `Optimized Key Terms: ${opts.keywords.rawKeywords.join(', ')}`
      : '',
    `Objective (ROSE): Address the developer request accurately within approved project scope.`,
    `STRICT ACCURACY RULES:`,
    `1. Only cite file paths, symbols, and commits present in the provided context. Format file citations as [VERIFIED: relative/path#Lline] or Markdown links.`,
    `2. Mark any unverified inference as [ASSUMPTION — NEEDS CONFIRMATION].`,
    `3. Never expose secrets, credentials, or PII.`,
  ];

  if (opts.decision.reasoningSteps) {
    sections.push(`\nSteps (ROSE + CoT):\n${opts.decision.reasoningSteps.join('\n')}`);
  }
  if (opts.decision.requiresExamples) {
    sections.push(
      `\nFew-Shot Pattern Rule:\nMatch existing repo conventions and <examples> from Matched Code Snippets or docs/features/ rather than inventing new formats.`
    );
  }
  if (opts.roleContract) {
    sections.push(`\nRole Contract:\n${opts.roleContract}`);
  }
  sections.push(`\nProject Context:\n${opts.projectSummary}`);
  if (opts.specExcerpt) sections.push(`\ndocs/spec.md:\n${opts.specExcerpt}`);
  if (opts.memoryExcerpt) sections.push(`\ndocs/memory.md:\n${opts.memoryExcerpt}`);
  if (opts.codeMatches.length > 0) {
    sections.push(
      `\nMatched Code Snippets:\n${opts.codeMatches
        .map((m) => `${m.path}:${m.line}: ${m.snippet}`)
        .join('\n')}`
    );
  }
  sections.push(
    `\nExpected Output (ROSE): Concise technical answer, verified file citations, and recommended next step.`
  );

  return sections.filter(Boolean).join('\n');
}
