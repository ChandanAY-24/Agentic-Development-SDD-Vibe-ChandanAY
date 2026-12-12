---
name: harness2-self-improving
description: "Harness² (recursive agent harnessing) for self-improving AI agents in SDLC: spec-locked Propose-Probe-Compose tuning across the 8 harness components plus Experience Library memory in docs/memory.md."
---

# Skill: harness2-self-improving

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](../../../docs/diagrams/3d-cross-ide-portability.svg)

**Purpose:** Equip `SDLC` agents with **Harness²** (recursive agent harnessing) so they self-improve across tasks without retraining model weights, inflating prompts, or violating `APPROVED` spec locks and TDD gates.

## The 8 Modifiable Harness Components

1. **System Prompts & Base Instructions** (`AGENTS.md`, `GEMINI.md`, command contracts)
2. **Guardrails & Safety/Logic Checks** (`mnc-guardrail`, `security-auditor`, `spec-validator`)
3. **Memory & Context Tracking** (`docs/memory.md` Experience Library)
4. **Tool Guidance** (`skill-triggers.json`, `scripts/` CLI usage)
5. **Dynamic Skills** (`.agents/skills/*/SKILL.md`)
6. **Standalone Scripts** (`scripts/`)
7. **Subagents** (bounded research/verification subagents)
8. **Control-Loop Middleware / Hooks** (`.agents/hooks.json`)

## Trigger

- **SHOULD** invoke during `/plan-ca-agent`, `/errorlogs-ca-agent`, `/verify-ca-agent`, or `/review-ca-agent` when diagnosing recurring `ERR-###` failures, flaky `RED → GREEN` cycles, or tool/skill misfires.

## Inputs

- **MUST** read `docs/memory.md`, `docs/error-tracker.md` (if present), `logs/test.log` / `logs/error.log`, and the active `docs/features/FEAT-###.md`.

## Workflow (Two-Level Recursion)

1. **Task-Level Recursion (`Propose → Probe → Compose`):**
   - **Propose:** Identify the exact harness bottleneck from real failure evidence (`logs/test.log`, `logs/error.log`) and propose surgical edits to 1–2 of the 8 harness components.
   - **Probe:** Validate candidate harness edits with bounded contrastive runs (`RED → GREEN` tests, `scripts/resolve_skills.py`, or `node scripts/run-tests.js`) using `scripts/route_model.py` to keep token cost bounded.
   - **Compose:** Merge only edits that measurably improve pass rates and pass `python scripts/check_reasoning.py --job <job> --effort-used <effort> --strict`; discard regressions.
2. **Harnessing-Level Recursion (Experience Library):**
   - Record generalized, verified patterns and `ERR-###` do-not-repeat lessons in `docs/memory.md` (`Related-Agent Memory Lanes`) with `source:` and `DD-MM-YYYY` provenance, pruning stale entries when `FEAT-###` reaches `APPROVED`.

## Restrictions

- **MUST NOT** alter `APPROVED` specs in `docs/features/` without `/change-request-ca-agent`.
- **MUST NOT** bypass Red-Green-Refactor TDD, SAST (`/security-audit-ca-agent`), or `0/8` Overengineering Audit.
- **MUST NOT** run heavy probe loops on routine coding turns; invoke intentionally during triage, planning, or verification.
