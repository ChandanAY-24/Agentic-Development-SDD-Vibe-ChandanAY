---
description: "Compare actual results to approved acceptance criteria and record deviations without claiming guaranteed 100% fidelity."
argument-hint: "[FEAT-### version or TASK-###]"
---

# /verify-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![3D Isometric Testing Pyramid & AC Traceability](../../docs/diagrams/3d-testing-pyramid.svg)

**Purpose:** Compare actual results to approved acceptance criteria and record deviations without claiming guaranteed 100% fidelity.

## When to run

**MUST** invoke only for a task whose intent and permissions match this command.

## Inputs

- **MUST** capture task ID, goal, guideline baseline, applicable approved spec/version, acceptance IDs and allowed files.
- **MUST** identify required tools and human approval for destructive, external or production effects.

## Procedure

1. **MUST** read `AGENTS.md` and the relevant `docs/` source of truth.
2. **MUST** inspect existing artifacts and identify missing approvals or conflicts.
3. **MUST** perform only the approved operation: Compare actual results to approved acceptance criteria and record deviations without claiming guaranteed 100% fidelity.
   - **Skill Trigger:** Invoke `ui-fidelity-review` (`.agents/skills/ui-fidelity-review/SKILL.md`), `accessibility-auditor` (`.agents/skills/accessibility-auditor/SKILL.md`), `documentation-sync` (`.agents/skills/documentation-sync/SKILL.md`), and `readme-architect` (`.agents/skills/readme-architect/SKILL.md` when `README.md` exists).
   - **MNC Audit Gate:** Confirm `8/8` on the **8-Point Overengineering Audit** (`docs/minimum-necessary-complexity.md`) before sign-off.
4. **MUST** run applicable objective checks; never invent execution results.
5. **MUST** report changed files, actual results, deviations and next authorized action.

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions

**MUST** stop on an unauthorized feature, baseline conflict, credential exposure, failed blocking gate, or missing approval.