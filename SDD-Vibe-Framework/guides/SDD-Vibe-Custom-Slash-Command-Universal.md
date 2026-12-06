# AI-Powered Project Development — Universal Custom Slash Commands for 1-in-2 Single Workflow (`SDD-Vibe`)
### Operational Reference for `.agents/commands/` Across All 4 Hybrid Pipeline Phases

<!-- SDD-VIBE-3D-DIAGRAM -->
![SDD-Vibe 1-in-2 Single Workflow 3D Stack](../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Framework:** SDD-Vibe (1-in-2 Single Workflow)  
**Author / Engineering Lead:** Chandan Adhikary  
**Version:** 2.0.0 (Production-Grade Universal Release)  
**Applies to:** Claude Code, Cursor, Windsurf, Antigravity, GitHub Copilot, Codex, Trae, VS Code with AI Agents  

---

## 1. Command Pipeline Overview

All **32** custom slash commands (18 canonical workflow commands + 14 direct `/team-1-ca-agent` .. `/team-14-ca-agent` team commands) carry the `-ca-agent` suffix to prevent collisions with IDE-native commands and map cleanly across the 4-phase **SDD-Vibe** pipeline:

```text
+---------------------------------------------------------------------------------+
|                    1-IN-2 SINGLE WORKFLOW COMMAND PIPELINE                      |
+---------------------------------------------------------------------------------+
|  PHASE 1 (Discovery) : /plan-ca-agent --> /task-ca-agent                        |
|  PHASE 2 (Vibe UI)   : /implement-ca-agent (UI) --> /run-ca-agent (:3000 Demo)  |
|  PHASE 3 (Spec+TDD)  : /spec-check-ca-agent --> /testing-ca-agent (RED)         |
|                        --> /tdd-ca-agent (GREEN/REFACTOR)                       |
|  PHASE 4 (Audit)     : /review-ca-agent --> /verify-ca-agent                    |
|                        --> /security-audit-ca-agent --> /release-check-ca-agent |
|  CONTINUOUS TOOLS    : /dashboard-ca-agent | /change-request-ca-agent           |
|                        /errorlogs-ca-agent | /gitlogs-ca-agent | /handoff-ca-agent |
+---------------------------------------------------------------------------------+
```

---

## 2. Complete 17 Canonical SDLC Workflow Commands

| Slash Command | Phase | Operational Purpose & Contract |
|---|---|---|
| `/plan-ca-agent` | Phase 1 | Read-only research, domain & HLD/LLD synthesis, `docs/plan.md` & plan artifact generation. |
| `/task-ca-agent` | Phase 1 | Initializes atomic task entries in `docs/task.md` and `docs/phases.md`. |
| `/run-ca-agent` | Phase 2 & 3 | Starts local dev/backend server, verifies live UI sensory demo (`:3000`) and runtime health. |
| `/spec-check-ca-agent` | Phase 3 | Validates `docs/features/` (Flat/Modular), `AC-*` Given/When/Then, and `docs/spec.md` indexing. |
| `/change-request-ca-agent` | Phase 3 | Impact assessment (`CR-###`) and spec revision before altering `APPROVED` contracts. |
| `/testing-ca-agent` | Phase 3 | Runs targeted test suites; confirms expected `RED` failures before backend implementation. |
| `/tdd-ca-agent` | Phase 3 | Executes Red-Green-Refactor cycle against approved `AC-*` contracts. |
| `/implement-ca-agent` | Phase 2 & 3 | Scope-restricted implementation (UI shell in Phase 2; spec-locked code in Phase 3). |
| `/review-ca-agent` | Phase 4 | Pre-commit diff, lint, and traceability review. |
| `/verify-ca-agent` | Phase 4 | Objective verification scorecard against `AC-*` and `TEST-*` evidence. |
| `/security-audit-ca-agent` | Phase 4 | SAST scan, secret leak detection, and auth/RLS audit. |
| `/release-check-ca-agent` | Phase 4 | Final ship/no-ship gate (`docs/release-checklist.md`, `check_docs.py`, `manifest.py`). |
| `/dashboard-ca-agent` | Continuous | Launches the In-IDE Project-Manager-Dashboard on `http://127.0.0.1:4200`. |
| `/errorlogs-ca-agent` | Continuous | Analyzes `logs/error.log` and `docs/error-tracker.md` for root-cause triage. |
| `/gitlogs-ca-agent` | Continuous | Audits git commits against authorized task IDs and spec references. |
| `/handoff-ca-agent` | Continuous | Generates verifiable engineering handoff dossier (`docs/handoff.md`). |
| `/activate-ca-agent` | Step 0 (Setup) | Zero-friction, idempotent workspace activation (`activate ca agents`), IDE adapter sync, and `logs/` hygiene. |

### 2.1 Deterministic Skill Resolver

Run anytime to inspect which exact Mode 1 skills trigger for a command, phase, or file edit:

```bash
python scripts/resolve_skills.py --command /tdd-ca-agent
python scripts/resolve_skills.py --file docs/features/001-pos-checkout.md --json
```

---

## 3. Paired External GitHub / Official Skills & Execution Playbooks

- **Curated External Skills Registry:** Follow [`docs/skills.md`](../docs/skills.md) (Tier 1–3, Rank #1 per category: [`anthropics/skills`](https://github.com/anthropics/skills), [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills), [`backnotprop/plannotator`](https://github.com/backnotprop/plannotator), [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design), [`juxtopposed/realtimecolors`](https://github.com/juxtopposed/realtimecolors), [`ibelick/motion-primitives`](https://github.com/ibelick/motion-primitives), [`microsoft/playwright`](https://github.com/microsoft/playwright), [`gitleaks/gitleaks`](https://github.com/gitleaks/gitleaks), [`semgrep/semgrep`](https://github.com/semgrep/semgrep), [`aquasecurity/trivy`](https://github.com/aquasecurity/trivy)).
- **11 Execution Playbooks (`playbooks/*.txt`):** `01-Setup-Project.txt` through `11-Checklist.txt` inside `SDD-Vibe-Framework/playbooks/` enforce step-by-step gates for setup, TDD, features, auth, MCP, integrations, QA, debugging, validation, error handling, and release.