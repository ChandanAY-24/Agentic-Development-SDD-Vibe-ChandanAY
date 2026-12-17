# Just-In-Time (JIT) Prompt Builder Template

> **Purpose:** Quick copy-pasteable prompt structures for developers of any skill level (short or long prompts), grounded in ChatGPT, Claude XML, and SDLC Spec-Bound patterns. Always match your active project scope (`docs/product.md`, `docs/tech-stacks.md`, `docs/phases.md`, `docs/spec.md`).

---

## 1. Quick-Fire Short Prompt (1–2 Lines)

```text
For [FEAT-### / TASK-###] in [Stage A Frontend-First | Phase 3 TDD], using [stack from docs/tech-stacks.md]:
[Single clear goal] in [allowed file paths]; verify against [AC-FEAT###-01..NN] and log to logs/.
```

---

## 2. ChatGPT / OpenAI Pattern (Delimited Role–Task–Context–Format)

```markdown
Role: [Senior Frontend / Backend / QA / Security Engineer]
Task: [Single bounded objective for TASK-###]
Context: Read `docs/spec.md`, `docs/features/NNN-name.md`, and `docs/tech-stacks.md`.
Constraints:
- Stay strictly within [Stage A | Stage B | Stage C | Stage D] and `FEAT-###` scope.
- Allowed files: [explicit file paths]. Do NOT edit unrelated files or expose secrets.
- Respect Non-Goals in `docs/product.md`.
Output Format: Return files changed, commands run with actual results, and the recommended next step.
```

---

## 3. Claude / Anthropic Pattern (XML-Tagged Structured Prompt)

```xml
<context>
  Track: SDLC | Phase: [from docs/phases.md]
  Spec: docs/features/NNN-name.md | Task: TASK-###
  Approved Stack: [from docs/tech-stacks.md]
</context>
<task>[Single clear objective]</task>
<constraints>
  - Follow AGENTS.md and the approved spec only.
  - Do not touch unrelated modules, unapproved libraries, or secrets.
</constraints>
<acceptance_criteria>[AC-FEAT###-01..NN]</acceptance_criteria>
<output_format>Files changed, verified command outputs, deviations, and next step.</output_format>
```

---

## 4. Long-Prompt Distiller (When Pasting Notes or Specs)

If you have a long, messy brain-dump, paste it and add:
> *"Distill this into the Claude XML / ChatGPT pattern matched to `docs/product.md` and `docs/spec.md`. Flag any Non-Goal conflicts, split multi-feature requests into 1 spec at a time, and let me choose Option A, Option B, or my own prompt."*

---

## 5. Mixed-Pattern Runtime Composer (Zero-Shot · Few-Shot · CoT · Role / ROSE)

Combine these 4 layers at runtime depending on task complexity and format strictness:

```markdown
Role (ROSE): [Senior Engineer / TDD / Security Auditor — authority & boundaries]
Objective (ROSE): [Single bounded goal for FEAT-### / TASK-###]
Key Terms: [Preserved IDs, file paths, code symbols, and <=2 domain aliases/term]

Steps (ROSE + Chain-of-Thought when debugging/designing):
1. Inspect verified evidence in [allowed file paths].
2. Identify root cause / constraints and evaluate trade-offs.
3. Implement minimal change within scope.
4. Verify against [AC-FEAT###-01..NN].

Examples (Few-Shot when pattern/format-strict):
<examples>
  [2-3 canonical repo examples from tests/ or docs/features/]
</examples>

Expected Output (ROSE): Files changed, exact test/command output, and next step.
```

- **Fast Path (`Zero-Shot + Role`):** Omit `Steps` and `Examples` for simple, unambiguous single-file tasks.
- **Pattern-Locked (`ROSE + Few-Shot`):** Keep `Examples` + `Role/Objective/Expected Output` when matching existing test or spec schemas.
- **Deep Reasoning (`ROSE + CoT`):** Keep `Steps` for root-cause debugging, architecture, or security audits.
