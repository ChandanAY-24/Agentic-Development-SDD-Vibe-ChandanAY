---
name: harness2-self-improving
description: "Harness² (recursive agent harnessing) for self-improving AI agents in ADLC: eval-gated Propose-Probe-Compose tuning across the 8 harness components, 14-team Experience Library, and AGENT-### contracts."
---

# Skill: harness2-self-improving

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](../../../docs/diagrams/3d-cross-ide-portability.svg)

**Purpose:** Equip `ADLC` agents and the 14-team `agentic-team-ecosystem` with **Harness²** (recursive agent harnessing) — enabling systematic self-improvement across tasks without weight retraining, prompt bloat, or bypassing ADLC eval and security gates.

## The 8 Modifiable Harness Components

1. **System Prompts & Base Instructions** (`AGENTS.md`, `GEMINI.md`, `docs/agents/AGENT-###.md`)
2. **Guardrails & Safety/Logic Checks** (`mnc-guardrail`, `security-auditor`, `scripts/ai_security_check.py`)
3. **Memory & Context Tracking** (`docs/memory.md` Experience Library & role lanes)
4. **Tool Guidance** (`skill-triggers.json`, MCP/A2A tool contracts)
5. **Dynamic Skills** (`.agents/skills/*/SKILL.md`, `agentic-team-ecosystem`)
6. **Standalone Scripts** (`scripts/`)
7. **Subagents** (Teams 1–14 coordinators, ADK `LlmAgent`/`LoopAgent`, bounded subagents)
8. **Control-Loop Middleware / Hooks** (`.agents/hooks.json`)

## Trigger

- **SHOULD** invoke during `/plan-ca-agent`, `/errorlogs-ca-agent`, `/verify-ca-agent`, `/review-ca-agent`, or `/team-ecosystem-ca-agent` (Steps 5, 6, 9, and Team 14 guidance) when agents hit eval misses, trajectory drift, or recurring `ERR-###` failures.

## Inputs

- **MUST** read `docs/memory.md`, `docs/agent-capabilities.md`, `logs/test.log` / `logs/error.log`, and the active `docs/features/FEAT-###.md` or `docs/agents/AGENT-###.md`.

## Workflow (Two-Level Recursion)

1. **Task-Level Recursion (`Propose → Probe → Compose`):**
   - **Propose:** Diagnose execution stumbles or eval misses (`scripts/run_agent_evals.py`) and propose surgical edits to 1–2 of the 8 harness components.
   - **Probe:** Run bounded contrastive probes against golden, trajectory, and red-team evals (`python scripts/run_agent_evals.py --json`), `node scripts/run-tests.js`, and `python scripts/ai_security_check.py`, using `scripts/route_model.py` to bound inference cost.
   - **Compose:** Merge only edits that measurably improve eval/test outcomes and pass `python scripts/check_reasoning.py --job <job> --effort-used <effort> --adlc-multi-agent --strict`; discard regressions.
2. **Harnessing-Level Recursion (Persistent Experience Library):**
   - Extract generalized, verified structural improvements into `docs/memory.md` (`Related-Agent Memory Lanes` across Teams 1–14) with `source:` and `DD-MM-YYYY` provenance, pruning stale entries on phase close.

## Restrictions

- **MUST NOT** alter `APPROVED` specs in `docs/features/` or `AGENT-###` contracts without `/change-request-ca-agent`.
- **MUST NOT** trigger dormant Teams 1–13 without Developer opt-in confirmation (`agentic-team-ecosystem` consent gate).
- **MUST NOT** run unbounded 4–20x probe loops on live user turns; run offline/prep or during explicit triage/eval/verification gates.
