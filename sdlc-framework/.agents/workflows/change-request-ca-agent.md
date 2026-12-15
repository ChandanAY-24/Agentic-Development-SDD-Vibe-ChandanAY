---
description: "Create CR, impact assessment and versioned approval path without coding."
argument-hint: "[FEAT-### and proposed change summary]"
---

# /change-request-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![Feature Spec Lifecycle & Change Control](../../docs/diagrams/flow-feature-lifecycle.svg)

**Purpose:** Create CR, impact assessment and versioned approval path without coding.

## When to run

**MUST** invoke only for a task whose intent and permissions match this command.

## Inputs

- **MUST** capture task ID, goal, guideline baseline, applicable approved spec/version, acceptance IDs and allowed files.
- **MUST** identify required tools and human approval for destructive, external or production effects.

## Pre-Flight JIT Gate

1. **MUST** run `python scripts/resolve_skills.py --command /change-request-ca-agent --auto`.
2. **MUST** run `python scripts/route_model.py --command /change-request-ca-agent --job change-impact` (`high` reasoning effort).

## Procedure

1. **MUST** read `AGENTS.md` and the relevant `docs/` source of truth.
2. **MUST** inspect existing artifacts (`docs/spec.md`, `docs/system-architecture.md`, `docs/design.md`, `docs/apis.md`, `task-tracker/Task-Tracking.xlsx`) and identify missing approvals or conflicts.
3. **MUST** support **Mid-Flight Feature Addition & Existing-Feature Modification** between any stage:
   - **Add New Feature (`add-feature`):** Assign the next unique `NNN-` prefix, scaffold `docs/features/NNN-name.md` (or Modular 2.1/2.2), assess impact on System Design / Frontend Design / Backend Design, and register new tasks in `Task-Tracking.xlsx`.
   - **Modify Existing Feature (`modify-feature`):** Create a versioned CR (`DRAFT` -> `IN REVIEW` -> `APPROVED`), record affected `AC-*` / `TEST-*` IDs, and re-gate only the impacted downstream stages without resetting unrelated completed work.
   - **Skill Trigger:** Invoke `spec-validator` (`.agents/skills/spec-validator/SKILL.md`), `architecture-review` (`.agents/skills/architecture-review/SKILL.md`), and `documentation-sync` (`.agents/skills/documentation-sync/SKILL.md`).
4. **MUST** run applicable objective checks (`python scripts/check_docs.py`, `python scripts/check_reasoning.py --job change-impact --effort-used high --strict`); never invent execution results.
5. **MUST** report changed files, actual results, deviations and next authorized action (and never auto-trigger Git/GitHub actions unless explicitly requested by the developer).

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions

**MUST** stop on an unauthorized feature, baseline conflict, credential exposure, failed blocking gate, or missing approval.