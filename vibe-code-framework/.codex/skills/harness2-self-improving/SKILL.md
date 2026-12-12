---
name: harness2-self-improving
description: "Harness² (recursive agent harnessing) for self-improving AI agents in Vibe-Code: Propose-Probe-Compose tuning across the 8 harness components plus Experience Library memory without retraining weights."
---

# Skill: harness2-self-improving

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Sensory Prototyping Pipeline](../../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Enable self-improving agent execution in `vibe-code-framework/` using **Harness²** (recursive agent harnessing) — refining the surrounding execution environment rather than inflating prompts or retraining model weights.

## The 8 Modifiable Harness Components

1. **System Prompts & Base Instructions** (`AGENTS.md`, `GEMINI.md`, command prompts)
2. **Guardrails & Safety/Logic Checks** (`mnc-guardrail`, `clean-room-bla`, `security-auditor`)
3. **Memory & Context Tracking** (`docs/memory.md` Experience Library)
4. **Tool Guidance** (`skill-triggers.json`, CLI/script usage notes)
5. **Dynamic Skills** (`.agents/skills/*/SKILL.md`)
6. **Standalone Scripts** (`scripts/`)
7. **Subagents** (bounded research/UI-check subagents)
8. **Control-Loop Middleware / Hooks** (`.agents/hooks.json`)

## Trigger

- **SHOULD** invoke during `/plan-ca-agent`, `/errorlogs-ca-agent`, `/verify-ca-agent`, or `/review-ca-agent` when an agent hits repeated `:3000` UI/script stumbles or recurring errors in `logs/error.log`.

## Inputs

- **MUST** read `docs/memory.md`, `docs/plan.md`, and relevant `logs/*.log` failure evidence.

## Workflow (Two-Level Recursion)

1. **Task-Level Recursion (`Propose → Probe → Compose`):**
   - **Propose:** Diagnose the concrete stumble (`logs/error.log` or failed `:3000` check) and propose targeted, minimal edits to 1–2 of the 8 harness components (never bloat system prompts).
   - **Probe:** Run bounded, contrastive checks (e.g., `node scripts/run-tests.js` or `:3000` Playwright/DOM check) to compare behavior before vs. after. Limit probes to `<= 3` lightweight candidates to avoid unnecessary token overhead.
   - **Compose:** Merge only edits that measurably fix the failure without breaking MNC (`YAGNI`/`KISS`) or Flat Mode; discard regressions.
2. **Harnessing-Level Recursion (Experience Library):**
   - Distill generalized, reusable lessons into `docs/memory.md` (`source:` file/commit + `DD-MM-YYYY`), and prune stale notes once verified.

## Restrictions

- **MUST NOT** create modular feature subfolders (`docs/features/` stays Flat Mode).
- **MUST NOT** run unbounded multi-run probe loops on routine turns; reserve probes for actual stumbles or `/verify-ca-agent`.
- **MUST NOT** claim production readiness from Vibe-Code prototype harness tuning.
