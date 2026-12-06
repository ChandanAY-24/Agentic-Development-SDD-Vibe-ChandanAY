# Vibe-Code Framework — Universal Custom Slash Commands
### Operational Reference for `.agents/commands/` (9 Optional Lightweight Commands)

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code 1-in-2 Single Workflow 3D Stack](../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Framework:** Vibe-Code (`vibe-code-framework/`)  
**Author / Engineering Lead:** Chandan Adhikary  
**Version:** 2.2.0 (Vibe-Coding Release)  
**Applies to:** Claude Code, Cursor, Windsurf, Antigravity, GitHub Copilot, Codex, Trae, VS Code with AI Agents  

---

## 1. Command Pipeline Overview

All **9** custom slash commands in `vibe-code-framework/` are **optional** (plain-English prompts always work too!) and carry the `-ca-agent` suffix to prevent collisions with IDE-native commands:

```text
+---------------------------------------------------------------------------------+
|                      VIBE-CODE FRAMEWORK COMMAND PIPELINE                       |
+---------------------------------------------------------------------------------+
|  STEP 0 (Setup)     : /activate-ca-agent                                        |
|  DISCOVERY & PLAN   : /plan-ca-agent                                            |
|  FRONTEND DEMO      : /implement-ca-agent --> /run-ca-agent (:3000 Live Demo)   |
|  QUALITY & SAFETY   : /review-ca-agent --> /verify-ca-agent                     |
|                       --> /security-audit-ca-agent                              |
|  CONTINUOUS TOOLS   : /dashboard-ca-agent (:4400) | /errorlogs-ca-agent         |
+---------------------------------------------------------------------------------+
```

> **Production Graduation Note:** If you graduate your prototype to full production with formal `PROTOTYPE` / `DRAFT` feature note locks, Frontend-First Sensory Demo & Verification TDD, and release gates, switch to `sdlc-framework/` (`17` canonical commands) or `adlc-framework/` (`32` commands).

---

## 2. Complete 9 Optional Vibe-Code Slash Commands

| Slash Command | Phase | Operational Purpose |
|---|---|---|
| `/activate-ca-agent` | Step 0 (Setup) | Zero-friction, idempotent workspace activation (`activate ca agents`), IDE adapter sync, and `logs/` hygiene. |
| `/plan-ca-agent` | Discovery | Read-only research, UI/UX & architecture synthesis, `docs/plan.md`, and Flat Mode `docs/features/NNN-kebab-name.md` notes. |
| `/implement-ca-agent` | Stage A UI | Frontend-first UI implementation, styling, and mock/client-side state. |
| `/run-ca-agent` | Stage A Demo | Starts local dev server (`http://localhost:3000`) and verifies live sensory UI demo & `logs/server.log`. |
| `/review-ca-agent` | Quality | Pre-commit diff, lint, and UI fidelity review. |
| `/verify-ca-agent` | Quality | Objective verification against prototype acceptance checks, `check_docs.py`, and `manifest.py --check`. |
| `/security-audit-ca-agent` | Safety | Secret leak detection, dependency hygiene, and input/XSS safety check. |
| `/dashboard-ca-agent` | Continuous | Launches the In-IDE Project-Manager-Dashboard on `http://127.0.0.1:4400` (API `:4002`). |
| `/errorlogs-ca-agent` | Continuous | Analyzes `logs/error.log` and `docs/error-tracker.md` for root-cause triage. |

### 2.1 Deterministic Skill Resolver

Run anytime to inspect which exact Mode 1 skills and GitHub skill references (`best_git_refs`) trigger for a command, phase, or file edit:

```bash
python scripts/resolve_skills.py --command /implement-ca-agent
python scripts/resolve_skills.py --file docs/features/001-example-feature.md --json
```
