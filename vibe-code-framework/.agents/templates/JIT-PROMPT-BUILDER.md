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

---

## 5. Mixed-Pattern Runtime Composer (Zero-Shot · Few-Shot · CoT · Role / ROSE)

Combine these 4 layers at runtime depending on UI/prototype complexity:

```markdown
Role (ROSE): [UI/UX Designer / Frontend Prototyper — Stage A boundaries]
Objective (ROSE): [Single bounded UI goal for FEAT-### / TASK-###]
Key Terms: [Preserved IDs, file paths, component names, and <=2 domain aliases/term]

Steps (ROSE + Chain-of-Thought when debugging/designing multi-screen flows):
1. Inspect verified UI/design cues in [docs/design.md / allowed files].
2. Identify layout/state constraints and minimal prototype path.
3. Implement Stage A mock/client-side change.
4. Verify live on :3000 against [AC-FEAT###-01..NN].

Examples (Few-Shot when matching existing component/layout patterns):
<examples>
  [2-3 canonical repo examples from src/components/ or docs/features/]
</examples>

Expected Output (ROSE): Files changed, live demo status, and next step.
```

- **Fast Path (`Zero-Shot + Role`):** Omit `Steps` and `Examples` for simple, unambiguous UI tweaks.
- **Pattern-Locked (`ROSE + Few-Shot`):** Keep `Examples` when matching existing design tokens or component structure.
- **Deep Reasoning (`ROSE + CoT`):** Keep `Steps` for multi-screen flows or debugging UI state.
