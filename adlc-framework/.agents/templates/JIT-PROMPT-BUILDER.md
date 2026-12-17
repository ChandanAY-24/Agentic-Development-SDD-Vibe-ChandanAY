# Just-In-Time (JIT) Prompt Builder Template

> **Purpose:** Quick copy-pasteable prompt structures for developers of any skill level (short or long prompts), grounded in ChatGPT, Claude XML, and ADLC Spec-Bound patterns. Always match your active project scope (`docs/product.md`, `docs/tech-stacks.md`, `docs/phases.md`, `docs/spec.md`).

---

## 1. Quick-Fire Short Prompt (1–2 Lines)

```text
For [AGENT-### / FEAT-### / TASK-###] in [Track: ADLC|SDLC|HYBRID | Phase: N], using [stack from docs/tech-stacks.md]:
[Single clear goal] in [allowed file paths]; verify against [EVAL-AGENT###-## / AC-###] and log to logs/.
```

---

## 2. ChatGPT / OpenAI Pattern (Delimited Role–Task–Context–Format)

```markdown
Role: [Agent Architect / Eval Engineer / Full-Stack Dev / Security Auditor]
Task: [Single bounded objective for TASK-###]
Context: Read `docs/spec.md`, `docs/agents/NNN-agent.md` (or `docs/features/NNN-name.md`), and `docs/tech-stacks.md`.
Constraints:
- Stay strictly within active track (`ADLC` / `SDLC` / `HYBRID`) and current phase (`docs/phases.md`).
- Allowed files: [explicit file paths]. Do NOT edit unrelated files, unapproved tools, or expose secrets.
- Respect Non-Goals in `docs/product.md`.
Output Format: Return files changed, commands/evals run with actual results, and the recommended next step.
```

---

## 3. Claude / Anthropic Pattern (XML-Tagged Structured Prompt)

```xml
<context>
  Track: [ADLC | SDLC | HYBRID] | Phase: [from docs/phases.md]
  Contract: docs/agents/NNN-agent.md | Task: TASK-###
  Approved Stack & Models: [from docs/tech-stacks.md]
</context>
<task>[Single clear objective]</task>
<constraints>
  - Follow AGENTS.md and the approved contract only.
  - Do not touch unrelated modules, unapproved tools/MCPs, or secrets.
</constraints>
<acceptance_criteria>[EVAL-AGENT###-01..NN or AC-FEAT###-01..NN]</acceptance_criteria>
<output_format>Files changed, verified command/eval outputs, deviations, and next step.</output_format>
```

---

## 4. Long-Prompt Distiller (When Pasting Notes or Specs)

If you have a long, messy brain-dump, paste it and add:
> *"Distill this into the Claude XML / ChatGPT pattern matched to `docs/product.md` and `docs/spec.md`. Flag any Non-Goal conflicts, split multi-feature or multi-agent requests into 1 spec at a time, and let me choose Option A, Option B, or my own prompt."*

---

## 5. Mixed-Pattern Runtime Composer (Zero-Shot · Few-Shot · CoT · Role / ROSE)

Combine these 4 layers at runtime depending on task complexity and format strictness:

```markdown
Role (ROSE): [Agent Architect / Eval Engineer / Security Auditor — authority & boundaries]
Objective (ROSE): [Single bounded goal for AGENT-### / FEAT-### / TASK-###]
Key Terms: [Preserved IDs, file paths, code symbols, and <=2 domain aliases/term]

Steps (ROSE + Chain-of-Thought when debugging/designing):
1. Inspect verified evidence in [allowed file paths].
2. Identify root cause / constraints and evaluate trade-offs.
3. Implement minimal change within scope.
4. Verify against [EVAL-AGENT###-## / AC-FEAT###-01..NN].

Examples (Few-Shot when pattern/format-strict):
<examples>
  [2-3 canonical repo examples from tests/ or docs/agents/]
</examples>

Expected Output (ROSE): Files changed, exact eval/command output, and next step.
```

- **Fast Path (`Zero-Shot + Role`):** Omit `Steps` and `Examples` for simple, unambiguous single-file tasks.
- **Pattern-Locked (`ROSE + Few-Shot`):** Keep `Examples` + `Role/Objective/Expected Output` when matching existing eval, test, or contract schemas.
- **Deep Reasoning (`ROSE + CoT`):** Keep `Steps` for root-cause debugging, architecture, or security audits.
