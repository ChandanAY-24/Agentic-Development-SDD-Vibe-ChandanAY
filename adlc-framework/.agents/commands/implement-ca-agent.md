---
description: "Implement only explicitly approved task behavior; in SDD require test-first red-green-refactor evidence."
argument-hint: "[TASK-### and FEAT-### version]"
---

# /implement-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![SDLC 1-in-2 Single Workflow 3D Stack](../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Implement only explicitly approved task behavior; in SDD require test-first red-green-refactor evidence. *(Canonical command: `/implement-ca-agent`; also covers `/impliment-ca-agent` typo/alias.)*

## Pre-Flight JIT Gate

1. **MUST** run `python scripts/resolve_skills.py --command /implement-ca-agent --auto`.
2. **MUST** run `python scripts/route_model.py --command /implement-ca-agent --job bounded-api` (automatically escalates to `high` / `deep-think` for auth, security, schema, or >200-line diffs).
3. **MUST** verify prerequisite stage gates: Stage A frontend prototype requires Gate #3 (`FrontendDesign`); Stage B/C backend/BaaS implementation requires Gate #4 (`FrontendPrototype`) & Gate #5 (`BackendDesign`).
4. **Git/GitHub Opt-In:** Never create branches, commit, or push automatically unless the developer explicitly requests Git/GitHub actions.

## When to run

**MUST** invoke only for a task whose intent and permissions match this command.

## Inputs

- **MUST** capture task ID, goal, guideline baseline, applicable approved spec/version, acceptance IDs and allowed files.
- **MUST** identify required tools and human approval for destructive, external or production effects.

## Procedure

1. **MUST** read `AGENTS.md` and the relevant `docs/` source of truth.
2. **MUST** inspect existing artifacts and identify missing approvals or conflicts.
3. **MUST** perform only the approved operation: Implement only explicitly approved task behavior; in SDD require test-first red-green-refactor evidence.
   - **Skill Trigger:** Invoke `tdd-enforcer` (`.agents/skills/tdd-enforcer/SKILL.md`); also trigger `domain-driven-design` (`.agents/skills/domain-driven-design/SKILL.md`) on domain/aggregate/event/ACL changes, `system-design-architect` (`.agents/skills/system-design-architect/SKILL.md`) on gateway/cache/rate-limit/queue/sharding/circuit-breaker/resilience changes, `api-contract-review` (`.agents/skills/api-contract-review/SKILL.md`) on API changes, `database-migration-review` (`.agents/skills/database-migration-review/SKILL.md`) on schema/migration changes, and `ui-fidelity-review` (`.agents/skills/ui-fidelity-review/SKILL.md`) on UI changes.
4. **MUST** run applicable objective checks; never invent execution results.
5. **MUST** report changed files, actual results, deviations and next authorized action.

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions

**MUST** stop on an unauthorized feature, baseline conflict, credential exposure, failed blocking gate, or missing approval.