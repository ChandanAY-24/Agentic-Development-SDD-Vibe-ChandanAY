# Agentic Development Framework
### Autonomous AI Agents, ADLC Evals, 14-Team Ecosystem, FDE & AI Security

> **Part of [`Agentic-SDD-Vibe`](../README.md)** — Standalone, copy-ready framework for probabilistic AI agents, multi-agent orchestration, LLM fine-tuning, ML/DL evaluation, and Forward Deployed Engineering (ADLC). For deterministic web/SaaS/API software (SDLC + TDD), use [`SDD-Vibe-Framework/`](../SDD-Vibe-Framework/README.md). Both compose cleanly for `HYBRID` AI-native applications.

---

## Core Capabilities

1. **4-Phase Agent Development Lifecycle (`docs/adlc.md`):**
   - **Phase 1:** Domain synthesis, autonomy tiers (`READ_ONLY`, `WRITE_WITH_HITL`, `AUTONOMOUS_BOUNDED`), token/latency/cost budgets, and tool/MCP matrices.
   - **Phase 2:** Prompt, tool-loop & trajectory sandbox (`PROTOTYPE` → `DRAFT`) with masked fixtures.
   - **Phase 3:** Locked `AGENT-###` contracts in `docs/agents/` (`IN REVIEW` → `APPROVED` in `docs/approvals/`) + Golden, Trajectory, Rubric, and Adversarial Red-Team eval gates (`EVAL-AGENT###-##` → `TEST-AGENT###-##`).
   - **Phase 4:** AgentOps span tracing, model/prompt pinning, drift monitoring, and release gates.
2. **14-Team Agentic Ecosystem (`/team-ecosystem-ca-agent`, `/team-1-ca-agent` .. `/team-14-ca-agent`):**
   - Full multi-team orchestration skill (`agentic-team-ecosystem`) with Kanban/Google Sheets/token-ops playbooks.
3. **AI Security & Guardrails (`docs/ai-security.md`, `scripts/ai_security_check.py`):**
   - OWASP LLM & Agentic Top-10 checks, prompt-injection defense, HITL gates, and PII redaction.
4. **ML / LLM Fine-Tuning & FDE (`docs/llm-fine-tuning.md`, `docs/feature-engineering.md`, `docs/forward-deployed-engineering.md`):**
   - `SFT`/`LoRA`/`QLoRA`/`DPO`/`RLHF` specs, leakage/drift guards, and Field-to-Core FDE engagement templates.
5. **Intentional UI/UX Design Expert & Curated Developer Resources (`ui-ux-design-expert`, `docs/design-patterns.md`, `docs/developer-resources.md`):**
   - 5-signal project diagnosis and 4-Layer Design Stack prediction (replacing generic AI defaults), backed by Hallmark references, `ui-ux-pro-max-skill`, `vercel-labs/agent-skills`, `wasp-lang/open-saas`, `NousResearch/hermes-agent`, and 28 curated security, performance, DPDP, and launch checklists.
6. **Project Dashboard (`project-dashboard/`):**
   - Live workspace scanner tracking `docs/agents/`, `docs/adlc.md`, `docs/approvals/`, `docs/task.md`, `logs/`, and `.git/` (Frontend **`:4300`** · Backend **`:4100`**).

---

## 🤖 Agentic Team Ecosystem Workflow (First Choice)

> **First-Choice Development Model (ADLC / Multi-Team):** Whole features and agentic workflows in `Agentic-Development-Framework/` are developed through the bundled [`agentic-team-ecosystem`](.agents/skills/agentic-team-ecosystem/SKILL.md) skill (`/team-ecosystem-ca-agent`). **All `32` `-ca-agent` slash commands (`18` canonical + `14` `/team-1-ca-agent` .. `/team-14-ca-agent`), spec/agent locks, and Red-Green-Refactor / ADLC eval gates trigger automatically at each step**, while **Team 14 (Manual Workflow Guider)** tells you the exact next command and gate at every turn.

### Steps 0–9 Execution & Trigger Matrix

| Step | Owning Group / Teams | Commands Triggered | External Skills Triggered (Max 1–3/Step, Rank #1 Only) |
|---|---|---|---|
| **0. Intake** | Main Agent + Team 14 | `/team-ecosystem-ca-agent` | `anthropics/skills`, `claude-mem` (Core) |
| **1. Discovery** | Group 1 (Team 2) + Team 12 (+13 Brand) | `/plan-ca-agent` | `grill-me` (Phase-Gate) |
| **2. Architecture** | Group 1 (Team 2) | `/plan-ca-agent` → `/task-ca-agent` | `find-skill` (Phase-Gate), `serena` (Core) |
| **3. Sandbox / Demo** | Group 2 (Team 3 + Team 4) | `/implement-ca-agent` → `/run-ca-agent` | `vercel-labs` / `modern-web-guidance`, `recharts` / `motion-dev` (Domain) |
| **4. Kanban Sync** | Group 1 (Team 1) | `/dashboard-ca-agent` (`:4300`, `#ecosystem` + `/api/kanban-export`) | — |
| **5. Contract Lock, TDD & Evals** | Group 2 (Team 4) | `/spec-check-ca-agent` → `/testing-ca-agent` → `/tdd-ca-agent` | `playwright` (Core), `dify` / `openhands` / `REA` (Domain) |
| **6. Audit, QA & AI Security** | Group 3 (Teams 5, 6, 7, 8) | `/review-ca-agent` → `/verify-ca-agent` → `/security-audit-ca-agent` | `gitleaks` (Core), `semgrep` · `trivy` · `trufflehog` (Phase-Gate) |
| **7. Docs & Brand** | Group 4 (Team 11 + Team 13) | `/handoff-ca-agent` | `ppt-master` (Phase-Gate), `claude-seo` · `postiz-app` (Domain) |
| **8. Deploy Ops** | Group 3 (Team 9) | `/release-check-ca-agent` | — |
| **9. 24×7 Ops** | Group 3 (Team 10) + Teams 12, 13 | `/errorlogs-ca-agent` • `/gitlogs-ca-agent` | — |

### Adding New Custom Features Later & Preset Multi-IDE Chat Tabs
- **New Custom Features (Mid-Project or Post-Launch):** Run `/change-request-ca-agent` if touching an `APPROVED` contract, then invoke `/team-ecosystem-ca-agent` for the new feature so **Team 14** guides it through `/plan-ca-agent` → `/task-ca-agent` → `/run-ca-agent` → `/dashboard-ca-agent` → `/spec-check-ca-agent` → `/testing-ca-agent` → `/tdd-ca-agent` → `/review-ca-agent` → `/security-audit-ca-agent`.
- **Preset Multi-IDE Chat Tabs:** Run `python scripts/sync_ide_adapters.py --ides all` (or `python scripts/init_project.py --ides all`) to preset all `32` commands and `22` skills in **Claude Code** (`.claude/`), **Antigravity** (`.agents/workflows/`), **Cursor**, **Windsurf**, **Codex**, and **Copilot**. Use separate chat tabs per Group/Step to keep context windows lean.

---

## Quick Start

```bash
# 1. Sync IDE adapters (.agents/ -> Claude, Codex, Cursor, Copilot, Windsurf)
python scripts/sync_ide_adapters.py --ides all

# 2. Validate docs, agent contracts & AI security
python scripts/check_docs.py
python scripts/ai_security_check.py

# 3. Run framework tests
node tests/test_framework_scripts.js

# 4. Launch Project Dashboard
node scripts/run_dashboard.js
```

---

## Guides (`guides/`)

- **[Agentic-Development-Activation-Guide.md](guides/Agentic-Development-Activation-Guide.md)** — Zero-conflict bootstrap (`activate ca agents` / `/activate-ca-agent`) for all 32 slash commands, 21 skills, and 6+ IDE adapters.
- **[Agentic-Development-ADLC-vs-SDLC-and-FDE-Guide.md](guides/Agentic-Development-ADLC-vs-SDLC-and-FDE-Guide.md)** — Dual-track guide for ADLC vs. SDLC vs. Hybrid and Forward Deployed Engineering (FDE).
- **[Agentic-Development-Team-Based-Guide.md](guides/Agentic-Development-Team-Based-Guide.md)** — Operational playbook for the 4-Group / 14-Team `agentic-team-ecosystem`.
- **[Agentic-Development-External-Skills-Guide.md](guides/Agentic-Development-External-Skills-Guide.md)** — External skills & MCP registry with Rank #1 selection criteria and 5-Point Security Vetting.
- **[Agentic-Development-Token-Optimization-Guide.md](guides/Agentic-Development-Token-Optimization-Guide.md)** — Dual-Budget token strategy and effort routing.
- **[Agentic-Development-Suggestion-Agent-and-Deployment-Guide.md](guides/Agentic-Development-Suggestion-Agent-and-Deployment-Guide.md)** — First-to-last suggestion & deployment guidance across single-agent and multi-team workflows.
- **[Agentic-Development-Custom-Slash-Command-Universal.md](guides/Agentic-Development-Custom-Slash-Command-Universal.md)** — Operational reference for all 32 `*-ca-agent` commands.
- **[Agentic-Development-Production-Guide-Universal.md](guides/Agentic-Development-Production-Guide-Universal.md)** — Universal ADLC & Hybrid production playbook.
- **Domain Reference Guides:** [Custom-Slash-Command-RMS.md](guides/Agentic-Development-Custom-Slash-Command-RMS.md) · [Custom-Slash-Command-SMS.md](guides/Agentic-Development-Custom-Slash-Command-SMS.md) · [Production-Guide-SMS.md](guides/Agentic-Development-Production-Guide-SMS.md) · [Time-Estimation-Guide.md](guides/Agentic-Development-Time-Estimation-Guide.md)
