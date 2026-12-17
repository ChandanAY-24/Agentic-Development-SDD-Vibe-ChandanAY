# SDLC Framework (`sdlc-framework/` — Full 1-in-2 SDLC)
### Spec-Driven Development (SDD) + Red-Green-Refactor TDD + Sensory UI Verification

> ✅ **Developer Profile & Production Readiness:**
> - **Target Audience:** **Junior, Intermediate, Senior & Advanced Developers**
> - **Workflow Mode:** **Full SDLC** (Architecture → Sensory UI Demo → Formal Spec Lock `APPROVED` → Red-Green-Refactor TDD → SAST & Release Gates)
> - **Custom Commands (`*-ca-agent`):** **Mandatory** (`20` canonical `*-ca-agent` slash commands)
> - **Production Readiness:** **✅ Great approach for production** (deterministic web apps, SaaS, APIs, databases, and auth). *(For non-coder/basic Vibe-only prototyping, use [`../vibe-code-framework/`](../vibe-code-framework/README.md); for Senior/Advanced multi-agent orchestration, use [`../adlc-framework/`](../adlc-framework/README.md).)*

<!-- SDD-VIBE-3D-DIAGRAM -->
![SDLC 1-in-2 Single Workflow 3D Stack](docs/diagrams/3d-sdd-vibe-pipeline.svg)

<div align="center">

[![Framework](https://img.shields.io/badge/Framework-1--in--2_Single_Workflow-blue?style=for-the-badge&logo=shield)](.)
[![Release](https://img.shields.io/badge/Version-3.3.0-indigo?style=for-the-badge)](../CHANGELOG.md)
[![Methodology](https://img.shields.io/badge/Methodology-Vibe_UI_+_SDD_TDD-indigo?style=for-the-badge)](.)
[![Governance](https://img.shields.io/badge/Governance-Zero_Speculative_Backend-red?style=for-the-badge)](.)
[![In-IDE Dashboard](https://img.shields.io/badge/Dashboard-Port_4200-teal?style=for-the-badge)](.)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../LICENSE.md)

**Framework Lead:** Chandan Adhikary · **Release:** `v3.3.0` (Production-Grade Universal)  
**Target Domains:** SaaS MVPs · Enterprise Core · FinTech · HealthTech · Modern Web Apps · Regulated Systems  
**Supported AI Brains (Any Brain — Closed & Open-Weight NLP / LLM / VLM / VVLM):** Gemini `2.5+` · Claude `3.5/3.7+` · OpenAI `GPT-4o/o3-mini/4.1+` · DeepSeek `V3/R1+` · Qwen `2.5-Coder-32B/Qwen3+` · Kimi `k1.5/K2+` · Mistral `Small 3/Codestral 25.01/Large 2+` · Llama `3.3 70B/4+` · Gemma `3 12B/27B+` (see `adlc-framework/docs/model-compatibility.md`)

[🌟 Framework Overview](#-framework-overview) • [🏛️ Hybrid Pipeline](#️-1-in-2-hybrid-staged-pipeline) • [🔄 Traceability Flow](#-spec-to-code-traceability-contract) • [⚡ Quick-Start](#-quick-start-guide) • [🛡️ Slash Commands](#️-collision-free-agent-slash-commands--ca-agent) • [📁 Structure](#-repository-structure--component-map) • [📋 Governance](#-governance-rules--policies)

</div>

> **🤖 Agent Instructions (`llms.txt`):** Read [`../llms.txt`](../llms.txt) or [`../llms-full.txt`](../llms-full.txt) for concise machine-readable discovery. For projects instantiated from this blueprint, use the starter AEO templates in [`.agents/templates/aeo/`](.agents/templates/aeo/) and validate with `python scripts/check_aeo.py --check`.

---

## 🌟 Framework Overview

**SDLC** is a unified **1-in-2 Single Workflow Framework** that combines **Vibe-Coding's** frontend-first sensory prototyping and fluid conversational iteration with **Spec-Driven Development (SDD) + Test-Driven Development (TDD)** contract authority, Red-Green-Refactor discipline, and production quality gates.

### The 4 Pillars of SDLC:
1. **Architecture, JIT Prompting & Vibe Discovery First:** Synthesize domain knowledge, HLD/LLD (`docs/system-architecture.md`), intentional 4-layer UI/UX direction (`ui-ux-design-expert`, `docs/design-patterns.md`, `docs/design.md`), and scope-matched **Just-In-Time (JIT) Prompt Suggestions** (`prompt-builder`, `docs/plan.md`, `docs/prompts.md`) before generating code.
2. **Frontend-First Sensory Demo:** Build the frontend UI first with `PROTOTYPE` → `DRAFT` living specs, verify interactively via `/run-ca-agent` (`http://localhost:3000`), and tune the experience conversationally until approved.
3. **Formal Spec Lock & Red-Green-Refactor TDD:** Lock feature specs (`IN REVIEW` → `APPROVED` in `docs/spec.md` & `docs/approvals/`), write failing tests against `AC-FEAT###-##` (`RED`), implement minimal backend/persistence/auth/logic (`GREEN`), and refactor cleanly.
4. **Mandatory Development Logging (`logs/` Folder):** Always record clean, sanitized development logs (`logs/dev.log`, `logs/test.log`, `logs/server.log`, `logs/error.log`) inside a dedicated `logs/` directory.

---

## 🏛️ 1-in-2 Hybrid Staged Pipeline

![SDLC Prompt Workflow (Stage A -> Stage B)](docs/diagrams/workflow-prompt-pipeline.svg)

<details>
<summary>Mermaid pipeline source (text fallback)</summary>

![SDLC 1-in-2 Single Workflow Pipeline](docs/diagrams/sdlc-readme-pipeline.svg)

</details>

---

## 🔄 Spec-to-Code Traceability Contract

Every line of production code traces back to a root business capability:

![Spec-to-Code Traceability Contract](docs/diagrams/workflow-traceability-contract.svg)

<details>
<summary>Mermaid traceability source (text fallback)</summary>

![End-to-End Traceability Chain](docs/diagrams/sdlc-readme-traceability.svg)

</details>

---

## ⚡ Quick-Start Guide

> **Prerequisites (Zero External Dependencies):** **Python 3.9+** (`python --version`) and **Node.js ≥ 18.0.0** (`node --version`). No `npm install` or `pip install` is required for the framework itself. **Git / GitHub is optional** — works 100% locally from a ZIP download, or connect your own GitHub repo in your IDE anytime.

### Step 1: Scaffolding into Your Project Workspace
Extract or copy the `sdlc-framework/` directory into your project root:
```bash
# Rename to your target project name (any casing style is your choice: e.g., MyApp, my-app, MY_APP, myApp)
mv sdlc-framework MyProductionApp
cd MyProductionApp
```

### Step 2: One-Word Chat Activation (`activate`) & Slash Commands
After renaming `sdlc-framework/` to your chosen project folder name (e.g., `MyProductionApp/` — see [`guides/sdlc-Activation-Guide.md`](guides/sdlc-Activation-Guide.md) for full details):
1. **In AI Chat (Zero-Friction):** Just type **`activate`** (or `activate ca agents` / `/activate-ca-agent`) — automatically runs `python scripts/init_project.py --ides auto` (detecting your active IDE, pruning unused IDE adapters unless `--no-prune`, and generating Prettier/ESLint/pre-commit configs only when declared in `package.json` or opted in via `--with-runtime-configs` / `--install-git-hooks`), verifies `logs/` + `check_docs.py` + `manifest.py --check`, self-resolves any setup errors, and readies all `20` `*-ca-agent` commands. *(In terminal/shell scripts, keep collision-free `activate-ca-agents` / `activate-ca-agents.bat` to avoid Python `venv` conflicts.)*
2. **In Terminal (Wrapper or `.py`):**
   ```bash
   # Windows (CMD / PowerShell)
   .\activate-ca-agents.bat
   # macOS / Linux
   ./activate-ca-agents
   # Direct Python method (auto-detects active IDE; pass --ides all for multi-IDE)
   python scripts/init_project.py --ides auto
   ```
3. Focus your AI agent chat and type `/`. Confirm all `20` `*-ca-agent` commands appear with descriptions.

---

## 🛡️ Collision-Free Agent Slash Commands (`-ca-agent`)

All custom commands carry the `-ca-agent` namespace to guarantee zero collisions with IDE-reserved tokens:

| Command | Category | Operational Purpose |
| :--- | :--- | :--- |
| `/activate-ca-agent` | Setup | Activates and syncs all 20 `*-ca-agent` commands, 27 skills, and hooks for the current IDE. |
| `/plan-ca-agent` | Planning | Scoped, read-only discovery, research, and Task-Tracker Gate #1. |
| `/system-design-ca-agent` | Architecture | System design & architecture (`diagram-design` editorial 2D SVGs) → Gate #2. |
| `/frontend-design-ca-agent` | Design | Frontend research team, Golden Rules, UI concepts & prototype → Gates #3/#4. |
| `/backend-design-ca-agent` | Architecture | Backend / BaaS design (API contracts, DB schema, AuthN/AuthZ, RLS) → Gate #5. |
| `/task-ca-agent` | Planning | Atomic task harness initialization and contract tracking. |
| `/spec-check-ca-agent` | Specs | Validates feature spec compliance against acceptance criteria. |
| `/change-request-ca-agent` | Specs | Formal change request, impact assessment, and spec revision. |
| `/testing-ca-agent` | Execution | Targeted test execution; confirms failing tests in Red phase. |
| `/tdd-ca-agent` | Execution | Red-Green-Refactor implementation satisfying acceptance criteria. |
| `/implement-ca-agent` | Execution | Scope-restricted feature implementation. |
| `/run-ca-agent` | Execution | Local runtime verification (Phase 2 sensory demo & backend runtime). |
| `/dashboard-ca-agent` | Dashboard | Launches and verifies the live In-IDE Project-Manager-Dashboard (`:4200`). |
| `/review-ca-agent` | Quality | Pre-commit diff, lint, and security review. |
| `/verify-ca-agent` | Quality | Objective scorecard validation against specification contracts. |
| `/security-audit-ca-agent` | Security | SAST, secret leak, and dependency audit across codebase. |
| `/release-check-ca-agent` | Release | Production readiness gate and ship/no-ship decision. |
| `/errorlogs-ca-agent` | Diagnostics | Structured runtime error triage and stack trace analysis. |
| `/gitlogs-ca-agent` | Diagnostics | Commit history and git traceability validation against task IDs. |
| `/handoff-ca-agent` | Handoff | Generates verifiable engineering handoff report for team transfer. |

> *Note:* For 14-team orchestration (`/team-ecosystem-ca-agent` and `/team-1-ca-agent` .. `/team-14-ca-agent`), use `adlc-framework/`. Every `/*-ca-agent` command also triggers **Just-In-Time (JIT) Prompt Suggestions** (`prompt-builder`) matched to active project scope.

---

## 📁 Repository Structure & Component Map

![SDLC Framework Repository Anatomy](docs/diagrams/sdlc-readme-anatomy.svg)

---

## 📋 Governance Rules & Policies

- **Release & Guideline Baseline:** Framework release **`v3.3.0`** ([`CHANGELOG.md`](../CHANGELOG.md)); controlled guideline baseline `1.0.0` (modifications require explicit justification and logging in `docs/guideline-CHANGELOG.md`).
- **Feature Lifecycle:** `PROTOTYPE` (Frontend Sensory Demo) → `DRAFT` → `IN REVIEW` → `APPROVED` (Formal Lock for Backend/Auth/Persistence) → `SUPERSEDED` / `DEPRECATED`.
- **Dual Format Policy (Developer Choice Per Feature + `NNN-` Prefix + Post-Planning Handoff):**
  - **Flat Format (`docs/features/NNN-name.md`):** Tier 1 (Easy) and Tier 2 (Intermediate) features.
  - **Modular 2.1 (`docs/features/NNN-name/{feature,acceptance,test-plan}.md`):** Tier 3 standalone complex features.
  - **Modular 2.2 (`docs/features/<module>/NNN-name/{feature,acceptance,test-plan}.md`):** Multi-feature domain modules.
  - **Mandatory Post-Planning `docs/*.md` Handoff:** Enforce globally unique `NNN-` prefix on whichever format you choose, register in `docs/INDEX.md` + `docs/spec.md` + `docs/task.md` + `docs/memory.md`, and verify with `check_docs.py` + `manifest.py`.
- **Traceability Requirement:** All tests must carry `TEST-FEAT###-## / AC-FEAT###-##: <behavior>` in their title.
- **Development Logging:** All command runs and background test suites must write sanitized output to `logs/*.log`.
- **Execution Playbooks (`playbooks/`):** Operational `.txt` runbooks (`01-Setup-Project.txt` through `11-Checklist.txt`) govern setup, implementation, feature specs, auth, MCP, integrations, QA, debugging, validation, error handling, and release checklists.
- **Granular Feature Workflow, Design Patterns & External Skills:** Follow [`docs/granular-feature-workflow.md`](docs/granular-feature-workflow.md) for Tier 1–3 feature pacing, [`docs/design-patterns.md`](docs/design-patterns.md) (`ui-ux-design-expert`) for intentional 4-layer UI/UX design, [`docs/developer-resources.md`](docs/developer-resources.md) for curated security/performance/launch checklists, and [`docs/skills.md`](docs/skills.md) for verified GitHub/official external skills and plugins.
- **Dual-Track ADLC vs. SDLC & Forward Deployed Engineering (FDE):** For probabilistic `ADLC` builds, `HYBRID` apps, or `FDE` engagements, compose with [`adlc-framework/`](../adlc-framework/README.md) — see [`adlc-ADLC-vs-SDLC-and-FDE-Guide.md`](../adlc-framework/guides/adlc-ADLC-vs-SDLC-and-FDE-Guide.md).
- **AEO & AI-Agent Discoverability:** Reusable `llms.txt`, `robots.txt`, `sitemap.xml`, and `Schema.org` JSON-LD starter templates live in [`.agents/templates/aeo/`](.agents/templates/aeo/), validated by `python scripts/check_aeo.py --check`.
- **Time Estimation Benchmarks:** See [`guides/sdlc-Time-Estimation-Guide.md`](guides/sdlc-Time-Estimation-Guide.md) for granular domain-by-domain time breakdowns across Vibe Coding, SDD, and TDD builds.