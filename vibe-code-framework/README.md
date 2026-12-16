# Vibe-Code Framework (`vibe-code-framework/`)
### Rapid Frontend-First Sensory Prototyping, Intentional UI/UX & Production-Ready Guidance

> 💡 **Developer Profile & Scope:**
> - **Target Audience:** **Non-Coder / Basic Coding Knowledge** & Rapid Prototypers (Vibe-Coding mode)
> - **Workflow Mode:** **Stage A Frontend-First Sensory Demo (`:3000`)** with strictly **Flat Mode** feature notes (`docs/features/NNN-kebab-name.md`, `PROTOTYPE` → `DRAFT`)
> - **Custom Commands (`*-ca-agent`):** **Optional** (`12` lightweight Vibe commands included — plain-English prompts always work too!)
> - **Production Path:** Includes production & deployment reference guides (`guides/vibe-code-Production-Guide-*.md`). When ready for formal `APPROVED` spec locks, Red-Green-Refactor TDD, and release gates, graduate to [`../sdlc-framework/`](../sdlc-framework/README.md) or [`../adlc-framework/`](../adlc-framework/README.md).

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Sensory Prototyping 3D Stack](docs/diagrams/3d-sdd-vibe-pipeline.svg)

<div align="center">

[![Framework](https://img.shields.io/badge/Framework-Vibe--Code_Prototyping-9333ea?style=for-the-badge&logo=sparkles)](.)
[![Release](https://img.shields.io/badge/Version-3.1.0-indigo?style=for-the-badge)](../CHANGELOG.md)
[![Commands](https://img.shields.io/badge/Commands-12_Optional_*-ca--agent-blue?style=for-the-badge)](.agents/commands/README.md)
[![Skills](https://img.shields.io/badge/Skills-23_Vibe_Skills-purple?style=for-the-badge)](docs/skills.md)
[![Features](https://img.shields.io/badge/Features-Flat_Mode_Only-teal?style=for-the-badge)](docs/features/README.md)
[![In-IDE Dashboard](https://img.shields.io/badge/Dashboard-Port_4400_%2F_4002-0ea5e9?style=for-the-badge)](project-dashboard/README.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../LICENSE.md)

[🌟 What Is Included](#-what-is-included) • [🛡️ Optional Commands](#️-12-optional-slash-commands) • [⚡ Quick Start](#-quick-start) • [📁 Structure](#-repository-structure--component-map) • [📚 Guides](#-guides-guides)

</div>

> **Part of [`Agentic-SDD-Vibe`](../README.md)** — Standalone, zero-dependency Vibe-Coding starter. Read [`docs/INDEX.md`](docs/INDEX.md) to explore all governance docs or [`../llms.txt`](../llms.txt) for machine-readable discovery.

---

## 🌟 What Is Included

1. **Intentional UI/UX Design ([`docs/design.md`](docs/design.md), [`docs/design-patterns.md`](docs/design-patterns.md)):**
   - 4-Layer Design Stack, 8-role Hyper-Color, 5-category Visual Effects, Brand Identity (Logo-Removed Test), Non-Repetitive Section Composition, and anti-AI-slop guardrails powered by `ui-ux-design-expert` and `ui-fidelity-review`.
2. **Just-In-Time Prompting ([`docs/prompts.md`](docs/prompts.md), `prompt-builder`):**
   - Helps builders turn short ideas into structured, high-clarity UI and feature prompts.
3. **Strictly Flat Mode Feature Notes ([`docs/features/`](docs/features/README.md)):**
   - Lightweight `PROTOTYPE` → `DRAFT` feature files (`docs/features/NNN-kebab-name.md` only; no modular subfolders).
4. **12 Optional Custom Commands ([`.agents/commands/`](.agents/commands/README.md)) & 23 Core Skills ([`docs/skills.md`](docs/skills.md)):**
   - Full IDE sync across Claude Code, Cursor, Windsurf, Antigravity, Codex, and Copilot, plus GitHub skill resolution (`scripts/resolve_skills.py`).
5. **Mission Control Dashboard ([`project-dashboard/`](project-dashboard/README.md)):**
   - Local workspace & token telemetry tracker (Frontend **`:4400`** · Backend **`:4002`**).
6. **Mandatory `logs/` Hygiene:**
   - Keeps sanitized runtime, dev, server, and error logs inside `logs/*.log` with secrets redacted.

---

## 🛡️ 12 Optional Slash Commands

| Command | Purpose |
|---|---|
| `/activate-ca-agent` | Initialize IDE adapters, verify `logs/` and `MANIFEST.json`. |
| `/plan-ca-agent` | Research, UI/UX & architecture synthesis, `docs/plan.md`, and Flat Mode `docs/features/`. |
| `/system-design-ca-agent` | System design & architecture (`diagram-design` editorial 2D SVGs, boundaries). |
| `/frontend-design-ca-agent` | Frontend research team, Golden Rules, visual concepts, and UI prototype shell. |
| `/backend-design-ca-agent` | Backend / BaaS design (API contracts, data models, auth assumptions). |
| `/implement-ca-agent` | Frontend-first UI implementation, styling, and mock/client-side state. |
| `/run-ca-agent` | Launch local dev server (`:3000`) and verify live sensory UI demo. |
| `/review-ca-agent` | Pre-commit diff, lint, and UI fidelity review. |
| `/verify-ca-agent` | Verify prototype acceptance checks, `check_docs.py`, and `manifest.py --check`. |
| `/security-audit-ca-agent` | Secret leak detection, dependency hygiene, and input/XSS safety check. |
| `/dashboard-ca-agent` | Launch Mission Control Dashboard (`:4400` UI / `:4002` API). |
| `/errorlogs-ca-agent` | Triage `logs/error.log` and `docs/error-tracker.md`. |

---

## ⚡ Quick Start

```bash
# 1. (Optional) Activate IDE adapters (auto-detects active IDE; pass --ides all for multi-IDE)
python scripts/init_project.py --ides auto

# 2. Validate docs (Flat Mode), manifest & AEO
python scripts/check_docs.py
python scripts/manifest.py --check
python scripts/check_aeo.py

# 3. Run framework tests
node scripts/run-tests.js

# 4. Launch Mission Control Dashboard (Frontend :4400, Backend :4002)
node scripts/run_dashboard.js --install
```

---

## 📁 Repository Structure & Component Map

| Path | Purpose |
|---|---|
| [`.agents/`](.agents/README.md) | `12` optional `*-ca-agent` commands, `23` Vibe skills, `skill-triggers.json`, hooks & AEO templates |
| [`docs/`](docs/INDEX.md) | Design system, prompts, `docs/features/` (Flat Mode only), `docs/adrs/`, diagrams |
| [`guides/`](guides/vibe-code-Activation-Guide.md) | 8 Vibe-Code & production/deployment reference guides (`vibe-code-*.md`) |
| [`playbooks/`](playbooks/01-Setup-Project.txt) | 11 operational `.txt` playbooks (`01`–`11`) |
| [`project-dashboard/`](project-dashboard/README.md) | Local Mission Control UI (`:4400`) & API (`:4002`) |
| `scripts/` | `init_project.py`, `check_docs.py`, `resolve_skills.py`, `manifest.py`, `check_aeo.py`, `sync_ide_adapters.py` |
| `logs/` | Sanitized runtime, server & error logs (`logs/*.log`, gitignored via `logs/.gitkeep`) |

---

## 📚 Guides (`guides/`)

- **[vibe-code-Activation-Guide.md](guides/vibe-code-Activation-Guide.md)** — One-word chat bootstrap (`activate`, `activate ca agents`, or `/activate-ca-agent`) for all `9` optional commands and `16` skills.
- **[vibe-code-Custom-Slash-Command-Universal.md](guides/vibe-code-Custom-Slash-Command-Universal.md)** — Operational reference for the `12` optional `*-ca-agent` commands.
- **[vibe-code-External-Skills-Guide.md](guides/vibe-code-External-Skills-Guide.md)** — External UI/UX skills & GitHub skill references (`scripts/resolve_skills.py`).
- **[vibe-code-Production-Guide-Universal.md](guides/vibe-code-Production-Guide-Universal.md)** — Universal prototype-to-production & deployment reference guide.
- **[vibe-code-Production-Guide-SMS.md](guides/vibe-code-Production-Guide-SMS.md)** — Domain reference guide (EduSphere SMS).
- **[vibe-code-Suggestion-Agent-and-Deployment-Guide.md](guides/vibe-code-Suggestion-Agent-and-Deployment-Guide.md)** — Suggestion & deployment guidance from discovery to launch.
- **[vibe-code-Time-Estimation-Guide.md](guides/vibe-code-Time-Estimation-Guide.md)** — Stage A & prototype-to-production time estimation benchmarks.
- **[vibe-code-Token-Optimization-Guide.md](guides/vibe-code-Token-Optimization-Guide.md)** — Dual-Budget token strategy and effort routing.
