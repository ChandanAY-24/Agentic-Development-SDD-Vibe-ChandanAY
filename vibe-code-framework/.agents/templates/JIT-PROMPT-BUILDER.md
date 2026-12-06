# Just-In-Time (JIT) Prompt Builder Template (Vibe-Code Framework)

> **Purpose:** Quick copy-pasteable prompt structures for **Non-Coders & Basic Coding Knowledge** builders in **Vibe-Coding mode** (grounded in ChatGPT, Claude XML, and Prompt Builder patterns). Always match your active prototype scope (`docs/product.md`, `docs/design.md`, `docs/tech-stacks.md`, `docs/phases.md`).
>
> ⚠️ **Prototype-Only Reminder:** `vibe-code-framework/` is not for production. Graduate to `sdlc-framework/` or `adlc-framework/` before production launch.

---

## 1. Quick-Fire Short Prompt (1–2 Lines)

```text
For [FEAT-### / TASK-###] in Vibe-Code Stage A (Frontend-First), using [stack from docs/tech-stacks.md]:
[Single clear UI/prototype goal] in [allowed file paths]; verify against [AC-FEAT###-01..NN] and log to logs/.
```

---

## 2. ChatGPT / OpenAI Pattern (Delimited Role–Task–Context–Format)

```markdown
Role: [UI/UX Designer / Frontend Prototyper]
Task: [Single bounded prototype objective for TASK-###]
Context: Read `docs/plan.md`, `docs/design.md`, `docs/features/NNN-name.md`, and `docs/tech-stacks.md`.
Constraints:
- Stay in Vibe-Coding Stage A (Frontend-First sensory demo with mock/client state).
- Allowed files: [explicit file paths]. Do NOT edit unrelated files or expose secrets.
- Respect Non-Goals in `docs/product.md`.
Output Format: Return files changed, live demo status, Best Next Move, and Developer Choice.
```

---

## 3. Claude / Anthropic Pattern (XML-Tagged Structured Prompt)

```xml
<context>
  Mode: Vibe-Code (Prototype Only) | Phase: [from docs/phases.md]
  Feature Note: docs/features/NNN-name.md | Task: TASK-###
  Stack: [from docs/tech-stacks.md]
</context>
<task>[Single clear UI/prototype objective]</task>
<constraints>
  - Follow AGENTS.md, docs/design.md, and the feature note only.
  - Do not touch unrelated modules, unapproved libraries, or secrets.
</constraints>
<acceptance_criteria>[AC-FEAT###-01..NN]</acceptance_criteria>
<output_format>Files changed, live demo status, Best Next Move, and Developer Choice.</output_format>
```

---

## 4. Long-Prompt Distiller (When Pasting Notes or Ideas)

If you have a long, messy brain-dump, paste it and add:
> *"Distill this into the Claude XML / ChatGPT pattern matched to `docs/product.md` and `docs/design.md`. Flag any Non-Goal conflicts, split flat-mode requests into 1 prototype at a time, and let me choose Option A, Option B, or my own prompt."*
