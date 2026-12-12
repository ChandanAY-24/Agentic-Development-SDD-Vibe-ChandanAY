---
description: "Implement only explicitly approved task behavior; in SDD require test-first frontend-first sensory demo evidence."
argument-hint: "[TASK-### and FEAT-### version]"
---

# /implement-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code 1-in-2 Single Workflow 3D Stack](../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Implement only explicitly approved task behavior; in SDD require test-first frontend-first sensory demo evidence.

## When to run

**MUST** invoke only for a task whose intent and permissions match this command.

## Inputs

- **MUST** capture task ID, goal, guideline baseline, applicable approved spec/version, acceptance IDs and allowed files.
- **MUST** identify required tools and human approval for destructive, external or production effects.

## Procedure

1. **MUST** read `AGENTS.md` and the relevant `docs/` source of truth.
2. **MUST** inspect existing artifacts and identify missing approvals or conflicts.
3. **MUST** perform only the approved operation: Implement only explicitly approved task behavior; in SDD require test-first frontend-first sensory demo evidence.
   - **Skill Trigger:** Invoke `ui-ux-design-expert` (`.agents/skills/ui-ux-design-expert/SKILL.md`) and `ui-fidelity-review` (`.agents/skills/ui-fidelity-review/SKILL.md`) on UI changes; for **SaaS, CRM, or business-oriented products**, consult only the matching `.agents/skills/ui-ux-design-expert/references/01-*.md`..`06-*.md` catalog files. Trigger `domain-driven-design` (`.agents/skills/domain-driven-design/SKILL.md`) for domain entities/aggregates/ACLs and `system-design-architect` (`.agents/skills/system-design-architect/SKILL.md`) for caching, rate limiting, queues, sharding, or circuit breakers.
4. **MUST** run applicable objective checks; never invent execution results.
5. **MUST** report changed files, actual results, deviations and next authorized action.

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions

**MUST** stop on an unauthorized feature, baseline conflict, credential exposure, failed blocking gate, or missing approval.