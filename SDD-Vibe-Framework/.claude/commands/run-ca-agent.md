---
description: "Execute documented local startup; report observed URL only if actually provided by runtime output."
argument-hint: "[service or entry point]"
---

# /run-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![SDD-Vibe 1-in-2 Single Workflow 3D Stack](../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Execute documented local startup; report observed URL only if actually provided by runtime output.

## When to run

**MUST** invoke only for a task whose intent and permissions match this command.

## Inputs

- **MUST** capture task ID, goal, guideline baseline, applicable approved spec/version, acceptance IDs and allowed files.
- **MUST** identify required tools and human approval for destructive, external or production effects.

## Procedure

1. **MUST** read `AGENTS.md` and the relevant `docs/` source of truth.
2. **MUST** inspect existing artifacts and identify missing approvals or conflicts.
3. **MUST** perform only the approved operation: Execute documented local startup; report observed URL only if actually provided by runtime output.
   - **Skill Trigger:** For Stage A frontend sensory demos, invoke `ui-fidelity-review` (`.agents/skills/ui-fidelity-review/SKILL.md`), `accessibility-auditor` (`.agents/skills/accessibility-auditor/SKILL.md`), and `workflow-deployment-guider` (`.agents/skills/workflow-deployment-guider/SKILL.md`). On runtime errors, invoke `debugging-analyst` (`.agents/skills/debugging-analyst/SKILL.md`).
4. **MUST** run applicable objective checks; never invent execution results.
5. **MUST** report changed files, actual results, deviations and next authorized action.

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###` / `AGENT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions

**MUST** stop on an unauthorized feature, baseline conflict, credential exposure, failed blocking gate, or missing approval.