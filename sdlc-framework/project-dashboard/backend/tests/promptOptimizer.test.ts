import assert from 'node:assert/strict';
import test from 'node:test';
import {
  buildRuntimePromptEnvelope,
  optimizePromptKeywords,
  selectPromptingMode,
} from '../src/services/promptOptimizer.js';

test('optimizePromptKeywords preserves spec IDs, file paths, and code symbols with priority weighting', () => {
  const res = optimizePromptKeywords(
    'Please help me debug why FEAT-002 fails in src/auth.ts inside `verifyUserToken`'
  );

  assert.ok(res.rawKeywords.includes('FEAT-002'));
  assert.ok(res.rawKeywords.includes('src/auth.ts'));
  assert.ok(res.rawKeywords.includes('verifyUserToken'));
  assert.equal(res.weighted[0].weight, 3.0);
  assert.ok(!res.searchTerms.includes('please'));
});

test('optimizePromptKeywords expands domain shorthand with bounded aliases', () => {
  const res = optimizePromptKeywords('fix auth and db perf');
  assert.ok(res.searchTerms.includes('authentication'));
  assert.ok(res.searchTerms.includes('database'));
  assert.ok(res.searchTerms.includes('performance'));
  assert.ok(res.searchTerms.length <= 10);
});

test('selectPromptingMode routes to mixed-pattern compositions', () => {
  const fast = selectPromptingMode('fix typo in README.md', 'sdd');
  assert.equal(fast.label, 'Zero-Shot + Role');

  const fewShot = selectPromptingMode('write unit test matching chat.test.ts', 'tdd');
  assert.equal(fewShot.label, 'ROSE + Few-Shot');
  assert.equal(fewShot.requiresExamples, true);

  const cot = selectPromptingMode('debug why auth refresh fails', 'debugger');
  assert.equal(cot.label, 'ROSE + CoT');
  assert.ok(cot.reasoningSteps && cot.reasoningSteps.length === 4);

  const fullRigor = selectPromptingMode(
    'refactor auth schema matching existing unit test pattern',
    'architect'
  );
  assert.equal(fullRigor.label, 'ROSE + CoT + Few-Shot');
});

test('buildRuntimePromptEnvelope formats ROSE sections and active pattern', () => {
  const decision = selectPromptingMode('debug auth failure in src/auth.ts', 'security');
  const keywords = optimizePromptKeywords('debug auth failure in src/auth.ts');
  const envelope = buildRuntimePromptEnvelope({
    roleTitle: 'AI Security Auditor Agent',
    targetAgent: 'security',
    projectName: 'Demo',
    projectRoot: '/tmp/demo',
    query: 'debug auth failure in src/auth.ts',
    decision,
    keywords,
    projectSummary: '- Branch: main',
    codeMatches: [{ path: 'src/auth.ts', line: 1, snippet: 'export function auth() {}' }],
  });

  assert.match(envelope, /Role \(ROSE\): AI Security Auditor Agent/);
  assert.match(envelope, /Active Prompting Pattern: ROSE \+ CoT/);
  assert.match(envelope, /Steps \(ROSE \+ CoT\):/);
  assert.match(envelope, /Expected Output \(ROSE\):/);
});
