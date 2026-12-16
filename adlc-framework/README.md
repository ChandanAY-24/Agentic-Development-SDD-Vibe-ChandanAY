# ADLC Framework (`adlc-framework/` — Full Orchestration)
### Autonomous AI Agents, ADLC Evals, 14-Team Ecosystem, FDE & AI Security

> 🏆 **Developer Profile & Production Readiness:**
> - **Target Audience:** **Senior & Advanced Developers**
> - **Workflow Mode:** **Full Orchestration** (4-Phase ADLC + 14-Team Agentic Ecosystem + Golden/Trajectory/Red-Team Evals + FDE + AI Security)
> - **Custom Commands (`*-ca-agent`):** **Mandatory** (`35` `*-ca-agent` slash commands: `20` canonical + `/team-ecosystem-ca-agent` + `14` `/team-1-ca-agent` .. `/team-14-ca-agent`)
> - **Production Readiness:** **🏆 Best approach for production** (complex, multi-team, AI-native, probabilistic, and enterprise-scale systems).

<!-- SDD-VIBE-3D-DIAGRAM -->
![ADLC 14-Team Agentic Ecosystem 3D Stack](docs/diagrams/3d-agentic-ecosystem.svg)

<div align="center">

[![Framework](https://img.shields.io/badge/Framework-ADLC_Full_Orchestration-7c3aed?style=for-the-badge&logo=shield)](.)
[![Release](https://img.shields.io/badge/Version-3.1.0-indigo?style=for-the-badge)](../CHANGELOG.md)
[![Commands](https://img.shields.io/badge/Slash_Commands-35_*-ca--agent-blue?style=for-the-badge)](.agents/commands/README.md)
[![Skills](https://img.shields.io/badge/Skills-31_ADLC_Skills-purple?style=for-the-badge)](docs/skills.md)
[![In-IDE Dashboard](https://img.shields.io/badge/Dashboard-Port_4300_%2F_4100-teal?style=for-the-badge)](project-dashboard/README.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../LICENSE.md)

**Framework Lead:** Chandan Adhikary · **Release:** `v3.1.0` (Production-Grade Universal)  
**Target Domains:** Multi-Agent AI · RAG & MCP Platforms · LLM Fine-Tuning · Enterprise SaaS · Forward Deployed Engineering (FDE)  
**Supported AI Brains (Closed & Open-Weight NLP / LLM / VLM / VVLM):** Gemini `2.5+` · Claude `3.5/3.7+` · OpenAI `GPT-4o/o3-mini/4.1+` · DeepSeek `V3/R1+` · Qwen `2.5-Coder-32B/Qwen3+` · Kimi `k1.5/K2+` · Mistral `Small 3/Codestral 25.01/Large 2+` · Llama `3.3 70B/4+` · Gemma `3 12B/27B+` (see [`docs/model-compatibility.md`](docs/model-compatibility.md))

[🌟 Core Capabilities](#-core-capabilities) • [🤖 14-Team Ecosystem](#-agentic-team-ecosystem-workflow-first-choice) • [⚡ Quick Start](#-quick-start) • [📁 Structure](#-repository-structure--component-map) • [📚 Guides](#-guides-guides)

</div>

> **Part of [`Agentic-SDD-Vibe`](../README.md)** — Standalone, copy-ready framework for probabilistic AI agents, multi-agent orchestration, LLM fine-tuning, ML/DL evaluation, and Forward Deployed Engineering (ADLC). For deterministic web/SaaS/API software (Full SDLC), use [`../sdlc-framework/`](../sdlc-framework/README.md); for non-coder Vibe-only prototyping, use [`../vibe-code-framework/`](../vibe-code-framework/README.md).

---

## 🌟 Core Capabilities

1. **4-Phase Agent Development Lifecycle ([`docs/adlc.md`](docs/adlc.md)):**
   - **Phase 1:** Domain synthesis, autonomy tiers (`READ_ONLY`, `WRITE_WITH_HITL`, `AUTONOMOUS_BOUNDED`), token/latency/cost budgets, and tool/MCP matrices.
   - **Phase 2:** Prompt, tool-loop & trajectory sandbox (`PROTOTYPE` → `DRAFT`) with masked fixtures.
   - **Phase 3:** Locked `AGENT-###` contracts in [`docs/agents/`](docs/agents/README.md) (`IN REVIEW` → `APPROVED` in `docs/approvals/`) + Golden, Trajectory, Rubric, and Adversarial Red-Team eval gates (`EVAL-AGENT###-##` → `TEST-AGENT###-##`).
   - **Phase 4:** AgentOps span tracing, model/prompt pinning, drift monitoring, and release gates.
2. **14-Team Agentic Ecosystem (`/team-ecosystem-ca-agent`, `/team-1-ca-agent` .. `/team-14-ca-agent`):**
   - Full multi-team orchestration skill ([`agentic-team-ecosystem`](.agents/skills/agentic-team-ecosystem/SKILL.md)) with Kanban, Google Sheets, and token-ops playbooks.
3. **AI Security & Guardrails ([`docs/ai-security.md`](docs/ai-security.md), `scripts/ai_security_check.py`):**
   - OWASP LLM & Agentic Top-10 checks, prompt-injection defense, HITL gates, and PII redaction.
4. **ML / LLM Fine-Tuning & FDE ([`docs/llm-fine-tuning.md`](docs/llm-fine-tuning.md), [`docs/feature-engineering.md`](docs/feature-engineering.md), [`docs/forward-deployed-engineering.md`](docs/forward-deployed-engineering.md)):**
   - `SFT`/`LoRA`/`QLoRA`/`DPO`/`RLHF` specs, leakage/drift guards, and Field-to-Core FDE engagement templates.
5. **Intentional UI/UX Design Expert & Developer Resources ([`docs/design-patterns.md`](docs/design-patterns.md), [`docs/developer-resources.md`](docs/developer-resources.md)):**
   - 5-signal project diagnosis, 4-Layer Design Stack, 8-role Hyper-Color, 5-category Visual Effects, 4-level Transitions, Brand Identity (10 touchpoints + Logo-Removed Test), and Non-Repetitive Section Composition replacing generic AI defaults, backed by 28 curated checklists and GitHub skill references (`scripts/resolve_skills.py`).
6. **Mission Control Dashboard ([`project-dashboard/`](project-dashboard/README.md)):**
   - Live workspace scanner tracking `docs/agents/`, `docs/adlc.md`, `docs/approvals/`, `docs/task.md`, `logs/`, and `.git/` (Frontend **`:4300`** · Backend **`:4100`**).

---

## 🤖 Agentic Team Ecosystem Workflow (First Choice)

> **First-Choice Development Model (ADLC / Multi-Team):** Whole features and agentic workflows in `adlc-framework/` are developed through [`agentic-team-ecosystem`](.agents/skills/agentic-team-ecosystem/SKILL.md) (`/team-ecosystem-ca-agent`). **All `35` `*-ca-agent` slash commands (`20` canonical + `/team-ecosystem-ca-agent` + `14` `/team-1-ca-agent` .. `/team-14-ca-agent`), spec/agent locks, and Red-Green-Refactor / ADLC eval gates trigger automatically at each step**, while **Team 14 (Manual Workflow Guider)** surfaces the exact next command and gate at every turn.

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

### Adding New Custom Features & Multi-IDE Sync
- **New Custom Features:** Run `/change-request-ca-agent` if touching an `APPROVED` contract, then invoke `/team-ecosystem-ca-agent` so **Team 14** guides it end-to-end.
- **IDE Sync:** Run `python scripts/sync_ide_adapters.py --ides auto` (or `python scripts/init_project.py --ides auto`; pass `--ides all` for multi-IDE) to sync all `35` commands and `31` skills for your active IDE across `.claude/`, `.codex/`, `.cursor/`, `.github/prompts/`, `.windsurf/`, and `.agents/workflows/`.

---

## ⚡ Quick Start

```bash
# 1. Initialize workspace & sync active IDE adapter (pass --ides all for multi-IDE)
python scripts/init_project.py --ides auto

# 2. Validate docs, agent contracts, manifest, AEO & AI security
python scripts/check_docs.py
python scripts/manifest.py --check
python scripts/check_aeo.py
python scripts/ai_security_check.py

# 3. Run framework tests
node scripts/run-tests.js

# 4. Launch Project Dashboard (Frontend :4300, Backend :4100)
node scripts/run_dashboard.js --install
```

---

## 📁 Repository Structure & Component Map

| Path | Purpose |
|---|---|
| [`.agents/`](.agents/README.md) | Canonical `35` `*-ca-agent` commands, `31` skills, `skill-triggers.json`, hooks & AEO templates |
| [`docs/`](docs/INDEX.md) | ADLC governance, `docs/agents/` (`AGENT-###`), `docs/features/` (Flat/Modular), `docs/adrs/`, diagrams |
| [`guides/`](guides/adlc-Activation-Guide.md) | 12 ADLC & Hybrid reference guides (`adlc-*.md`) |
| [`playbooks/`](playbooks/01-Setup-Project.txt) | 11 operational `.txt` playbooks (`01`–`11`) |
| [`project-dashboard/`](project-dashboard/README.md) | Local Mission Control UI (`:4300`) & API (`:4100`) |
| `scripts/` | `init_project.py`, `check_docs.py`, `ai_security_check.py`, `resolve_skills.py`, `manifest.py`, `check_aeo.py`, `sync_ide_adapters.py` |
| `logs/` | Sanitized runtime, test, server & error logs (`logs/*.log`, gitignored via `logs/.gitkeep`) |

---

## 📚 Guides (`guides/`)

- **[adlc-Activation-Guide.md](guides/adlc-Activation-Guide.md)** — One-word chat bootstrap (`activate`, `activate ca agents`, or `/activate-ca-agent`) for all `35` slash commands, `31` skills, and 6+ IDE adapters.
- **[adlc-ADLC-vs-SDLC-and-FDE-Guide.md](guides/adlc-ADLC-vs-SDLC-and-FDE-Guide.md)** — Dual-track guide for ADLC vs. SDLC vs. Hybrid and Forward Deployed Engineering (FDE).
- **[adlc-Team-Based-Guide.md](guides/adlc-Team-Based-Guide.md)** — Operational playbook for the 4-Group / 14-Team `agentic-team-ecosystem`.
- **[adlc-External-Skills-Guide.md](guides/adlc-External-Skills-Guide.md)** — External skills & MCP registry with Rank #1 selection criteria and 5-Point Security Vetting.
- **[adlc-Token-Optimization-Guide.md](guides/adlc-Token-Optimization-Guide.md)** — Dual-Budget token strategy and effort routing.
- **[adlc-Suggestion-Agent-and-Deployment-Guide.md](guides/adlc-Suggestion-Agent-and-Deployment-Guide.md)** — First-to-last suggestion & deployment guidance across single-agent and multi-team workflows.
- **[adlc-Custom-Slash-Command-Universal.md](guides/adlc-Custom-Slash-Command-Universal.md)** — Operational reference for all `35` `*-ca-agent` commands.
- **[adlc-Production-Guide-Universal.md](guides/adlc-Production-Guide-Universal.md)** — Universal ADLC & Hybrid production playbook.
- **Domain & Estimation Guides:** [Custom-Slash-Command-RMS.md](guides/adlc-Custom-Slash-Command-RMS.md) · [Custom-Slash-Command-SMS.md](guides/adlc-Custom-Slash-Command-SMS.md) · [Production-Guide-SMS.md](guides/adlc-Production-Guide-SMS.md) · [Time-Estimation-Guide.md](guides/adlc-Time-Estimation-Guide.md)
