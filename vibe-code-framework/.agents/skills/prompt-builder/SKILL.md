---
name: prompt-builder
description: "Just-In-Time (JIT) Prompt Suggestion & Distiller engine matching active project scope using ChatGPT, Claude XML, and Prompt Builder patterns with step justifications and non-blocking Developer Choice."
---

# Skill: prompt-builder

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Prompt Workflow (Stage A -> Stage B)](../../../docs/diagrams/workflow-prompt-pipeline.svg)

**Purpose:** Help every developer—whether they write short/vague prompts or long/unstructured paragraphs—get **scope-matched, pattern-backed prompt suggestions** just in time during development and whenever invoking any `/*-ca-agent` command, while always honoring **Developer Choice** to use or edit their own prompt.

## Trigger

- **SHOULD** activate automatically when:
  1. The user invokes any of the `9` optional `/*-ca-agent` slash commands without full task/feature context.
  2. The user writes a **short/ambiguous prompt** (e.g., `"add login"`, `"fix bug"`, `"make UI better"`) missing feature IDs, target files, or acceptance criteria.
  3. The user pastes a **long/unstructured prompt** mixing multiple features or contradicting `docs/product.md` Non-Goals.
  4. Transitioning between Vibe steps where the user needs the exact next prompt.

## Inputs & Strict Project-Scope Alignment

Before generating any JIT prompt suggestion, **MUST** read the active project scope:
- `docs/product.md` (vision, target domain, explicit **Non-Goals**)
- `docs/design.md` & `docs/design-patterns.md` (4-layer design direction)
- `docs/tech-stacks.md` (chosen frontend/prototype libraries)
- `docs/phases.md` & `docs/task.md` (active `FEAT-###` and `TASK-###`)
- `DEVELOPER-INTENT-BRIEF.md` (if present) and `logs/error.log` (when debugging)

**Scope-Match Rules:**
1. **Pre-Fill Real Context:** Replace generic placeholders with actual active `FEAT-###` / `TASK-###`, stack, and allowed file paths from the project.
2. **Stage A Guardrail:** Keep prompts focused on frontend sensory demos (`:3000`) and mock/client state. If the user asks for production DB/auth/deployment, warn that `vibe-code-framework/` is **not good for production** and suggest graduating to `sdlc-framework/` or `adlc-framework/`.
3. **Non-Goal & Stack Guard:** Never suggest features listed in Non-Goals or libraries outside `docs/tech-stacks.md`.

## Workflow

### 1. Short/Vague Prompt -> JIT Prompt Expansion
Expand terse prompts into **Option A (Quick-Fire)** and **Option B (Detailed)** pre-filled with active project scope.

### 2. Long/Rambling Prompt -> Distiller & Scope Splitter
1. Distill the long prompt into clean **ChatGPT (Delimited)** or **Claude (XML-tagged)** structure.
2. Flag any conflicts with `docs/product.md` Non-Goals.
3. If multiple features are bundled, offer to split them into sequential `FEAT-001`, `FEAT-002` prompts (1 spec at a time).

### 3. Specialized Presets (When Applicable)
- **Planning & Feature Notes (`/plan-ca-agent`):** Highlight the **Developer's Per-Feature Format Choice** (`1. Flat: docs/features/NNN-name.md`, `2. Modular 2.1: docs/features/NNN-name/{feature,acceptance,test-plan}.md`, `3. Modular 2.2: docs/features/<module>/NNN-name/{feature,acceptance,test-plan}.md`) and keep `docs/INDEX.md`, `docs/task.md`, and `docs/memory.md` in sync.
- **UI / Stage A:** Reference `docs/design.md` & `docs/design-patterns.md` (4-Layer Design Stack).
- **Debugging / Errors:** Reference `logs/error.log`, `docs/error-tracker.md`, and `debugging-analyst`.

### 4. JIT Prompt Suggestion Card (Output Format)
Present one concise, non-blocking card:
```markdown
### 💡 JIT Prompt Suggestion ([Command / Phase])
- **Prompt Health & Token Tip:** [e.g., Missing acceptance criteria & target files | Tip: Reference docs/features/001-auth.md instead of pasting code]
- **Why This Step Matters (Reference):** [1-line justification citing docs/prompts.md, docs/phases.md, or AGENTS.md]
- **Option A (Recommended — Quick-Fire):**
  > `<concise prompt pre-filled with active FEAT-###/TASK-###, stack, and allowed files>`
- **Option B (Detailed — ChatGPT Delimited / Claude XML Pattern):**
  > `<structured prompt with Role/Context/Task/Constraints/Acceptance Criteria/Output Format + Secret-Safety>`
- **Option C (Your Choice):** Reply with `"use my own prompt"` to run yours as-is, or reply `"Option A"` / `"Option B"` (or edit any line).
```

### 5. Optional Prompt Versioning
When a chosen prompt produces strong, reusable results for a `FEAT-###`, offer to record its version and outcome in `docs/prompts.md` (§6 Iteration).

## Restrictions

- **MUST NOT** block or force a developer who chooses Option C (their own prompt), unless a `CRITICAL` security, secret-leak, or unapproved production change-control stop condition applies.
- **MUST NOT** invent `FEAT-###`, `TASK-###`, or file paths not verified in `docs/`.
- **MUST NOT** include secrets, credentials, or PII in any suggested prompt (`docs/prompts.md` §10).
