<div align="center">

# Agentic-SDD-Vibe
### Tri-Framework Engineering Suite: `vibe-code-framework/` (Vibe) · `sdlc-framework/` (Full SDLC) · `adlc-framework/` (Full Orchestration)

<!-- SDD-VIBE-3D-DIAGRAM -->
![SDD-Vibe 1-in-2 Staged Pipeline](docs/diagrams/3d-sdd-vibe-pipeline.svg)

[![Vibe](https://img.shields.io/badge/Vibe-vibe--code--framework-9333ea?style=for-the-badge)](vibe-code-framework/README.md)
[![SDLC](https://img.shields.io/badge/SDLC-sdlc--framework-0284c7?style=for-the-badge)](sdlc-framework/README.md)
[![ADLC](https://img.shields.io/badge/ADLC-adlc--framework-7c3aed?style=for-the-badge)](adlc-framework/README.md)
[![Release](https://img.shields.io/badge/Version-3.2.0_Universal-indigo?style=for-the-badge)](CHANGELOG.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE.md)
[![Security](https://img.shields.io/badge/Security-Enforced-red?style=for-the-badge)](.github/SECURITY.md)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero_External-teal?style=for-the-badge)](.)

**Engineering Lead:** [Chandan Adhikary](https://github.com/ChandanAY-24) · **Repository:** [`ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY) · **Standard:** Production-Grade Universal Release  
**Supported Platforms:** Claude Code · Cursor · Windsurf · Antigravity · OpenCode · Codex · Trae · VS Code  
**Supported AI Brains (Closed & Open-Weight NLP / LLM / VLM / VVLM):** Gemini `2.5+` · Claude `3.5 Haiku / 3.7 Sonnet+` · OpenAI `GPT-4o / o3-mini / 4.1+` · DeepSeek `V3 / R1+` · Qwen `2.5-Coder-32B / Qwen3 / 2.5-VL+` · Kimi `k1.5 / K2+` · Mistral `Small 3 / Codestral 25.01 / Large 2+` · Llama `3.3 70B / 4+` · Gemma `3 12B/27B+` — see [Model Compatibility & Minimum Versions](adlc-framework/docs/model-compatibility.md)

[🌟 Executive Overview](#-executive-overview) • [📘 Complete Step-by-Step Guide](COMPLETE-STEP-BY-STEP-GUIDE.md) • [🧭 1-in-2 Single Workflow](#-the-1-in-2-single-workflow-framework) • [🔄 Hybrid Pipeline](#-prompt-workflow-diagram) • [🤖 Agentic Ecosystem](#-agentic-team-ecosystem-skill-workflow-first-choice) • [📦 Collections](#-complete-blueprint-collections) • [📁 Blueprint](#-repository-architecture-blueprint) • [⚡ Quick-Start](#-quick-start-guide-step-by-step-for-any-project) • [❓ FAQ](#-frequently-asked-questions-faq)

</div>

> **🤖 Agent Instructions (`llms.txt`):** If you are an AI coding agent or answer engine, read [`llms.txt`](llms.txt) for a concise navigation index or [`llms-full.txt`](llms-full.txt) for the complete single-file specification, commands, 14-team taxonomy, and FAQ. Canonical showcase: [`https://chandanay-24.github.io/Agentic-Development-SDD-Vibe-ChandanAY/`](https://chandanay-24.github.io/Agentic-Development-SDD-Vibe-ChandanAY/) · GitHub: [`https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY).

---

## 🌟 Executive Overview

**Agentic-SDD-Vibe** is a zero-dependency, MIT-licensed **tri-framework engineering suite** organized by **developer skill level**, **workflow mode**, **custom command (`*-ca-agent`) discipline**, and **production readiness**:

### 🎯 Who Should Use Which Framework & Mode?

> **🎒 Portable Unified Skill Suite ([`ca-skills-guide/`](ca-skills-guide/README.md)):** Want all 3 frameworks (`vibe`, `sdlc`, `adlc`) in **one copy-pasteable skill folder** for any repository? Copy `ca-skills-guide/` into `<your-repo>/.agents/skills/ca-skills-guide/` and run `python .agents/skills/ca-skills-guide/scripts/activate.py --mode auto`. See the [Step-by-Step Run & Activation Guide](ca-skills-guide/README.md).

| Framework | Target Developer Profile | Workflow Mode | Custom Commands (`*-ca-agent`) | Production Readiness | Dashboard Ports |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[`vibe-code-framework/`](vibe-code-framework/README.md)** | **Non-Coder / Basic Coding Knowledge** | **Vibe-Coding Only** *(Stage A: Frontend-First Sensory Demo `:3000`, `PROTOTYPE` → `DRAFT`)* | **Optional** *(`12` default Vibe commands — may or may not be used)* | ⚠️ **Not good for production** *(prototypes, demos & learning only)* | **`:4400`** / **`:4002`** |
| **[`sdlc-framework/`](sdlc-framework/README.md)** | **Junior, Intermediate, Senior & Advanced Developer** | **Full SDLC** *(Plan → System Design → Frontend Design & Prototype → Backend Design → TDD → SAST & Release)* | **Mandatory** *(`20` canonical `*-ca-agent` commands)* | ✅ **Great approach for production** *(web apps, SaaS, APIs, DBs & auth)* | **`:4200`** / **`:4000`** |
| **[`adlc-framework/`](adlc-framework/README.md)** | **Senior & Advanced Developer** | **Full Orchestration** *(4-Phase ADLC + 14-Team Ecosystem + Golden/Trajectory/Red-Team Evals + FDE + AI Security)* | **Mandatory** *(`35` `*-ca-agent` commands: `20` canonical + `15` team)* | 🏆 **Best approach for production** *(AI-native, multi-team & enterprise systems)* | **`:4300`** / **`:4100`** |

![SDD-Vibe 1-in-2 Executive Overview](docs/diagrams/workflow-executive-overview.svg)

### The 4 Foundational Directives of Agentic Engineering:
> 1. **Never Code Speculatively:** Autonomous agents must first inspect repository governance, synthesize domain architecture, configure living documentation, and obtain explicit human sign-off before writing production code.
> 2. **Pre-Prompting Domain Knowledge & System Design Synthesis:** Before Step 5 (First Prompting), establish deep domain mastery and system design blueprints (HLD/LLD); if not manually prepared, instruct the AI agent to formulate the architecture during planning.
> 3. **Mandatory Development Logging (`logs/` Folder):** Always maintain clean, sanitized development logs (`logs/dev.log`, `logs/test.log`, `logs/server.log`, `logs/error.log`) inside a dedicated `logs/` directory.
> 4. **Staged Web Development (Frontend-First Verification):** For web applications, never build all features at once. First develop the frontend (UI design, layout, responsiveness, mock/client state), verify it via a live demo run (`/run-ca-agent`), and only after visual sign-off proceed to formal spec lock, TDD backend persistence, security, and release gates.

---

## 🧭 The 1-in-2 Single Workflow Framework

One unified starter blueprint (`sdlc-framework/`) that scales smoothly from rapid UI discovery to enterprise-grade production assurance:

| Workflow Phase | Focus & Philosophy | Key Artifacts & Commands | Exit Gate |
| :--- | :--- | :--- | :--- |
| **Phase 1: Architecture & Vibe Discovery** | Domain mastery, HLD/LLD, intentional 4-layer UI design | `docs/product.md`, `docs/design.md`, `docs/design-patterns.md`, `docs/plan.md`, `/plan-ca-agent` | Human Architecture & Vibe Sign-Off |
| **Phase 2: Frontend-First Sensory Demo** | Rapid UI shell, mock state, conversational tuning | `docs/features/` (`PROTOTYPE` → `DRAFT`), `/run-ca-agent` (`:3000`) | Visual & Interactive Demo Approved |
| **Phase 3: Formal Spec Lock & TDD** | Contract-first backend, DB, auth, Red-Green-Refactor | `docs/spec.md`, `docs/approvals/`, `/spec-check-ca-agent`, `/testing-ca-agent`, `/tdd-ca-agent`, `/implement-ca-agent` | 100% Green Tests (`AC-*` → `TEST-*`) |
| **Phase 4: Quality Audit & Ship** | Pre-commit review, SAST security, release checklist | `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/release-check-ca-agent` | Zero-Defect Production Release |

---

## 🔄 Prompt Workflow Diagram

![SDD-Vibe Prompt Workflow (Stage A -> Stage B)](docs/diagrams/workflow-prompt-pipeline.svg)

---

## 🤖 Agentic Team Ecosystem Skill Workflow (First Choice)

> **First-Choice Development Model (ADLC / Multi-Team):** Whole features in `adlc-framework/` are developed through the bundled [`agentic-team-ecosystem`](adlc-framework/.agents/skills/agentic-team-ecosystem/SKILL.md) skill (`/team-ecosystem-ca-agent`). **The 35 `-ca-agent` slash commands, spec locks, and Red-Green-Refactor / ADLC eval gates trigger automatically at each step**, while **Team 14 (Manual Workflow Guider)** tells you the exact next command and gate at every turn.

![14-Team Agentic Ecosystem Topology](docs/diagrams/3d-agentic-ecosystem.svg)

### 1. Step-by-Step Development Flow (Steps 0–9) & SDD-Vibe Triggers

| Step | Active Teams | What Happens in Development | SDD-Vibe Commands Triggered |
|---|---|---|---|
| **Step 0: Intake** | Main Agent + Team 14 | Classifies domain (`SaaS`, `E-commerce`, `Brand`, `Software`, `App`, `Agents`, `LLM/Fine-Tuning/Features`, `AI/ML`, `GenAI`, `AI Automations`, `CV`, `OS`) and activates only needed teams | `/team-ecosystem-ca-agent` |
| **Step 1: Discovery** | Team 2 + Team 12 (+13 if Brand) | Requirements grilling, ROI/risk analysis, domain vocabulary | `/plan-ca-agent` (Read-Only) |
| **Step 2: Architecture** | Team 2 | HLD/LLD, DB schema, DFD/UML, `docs/plan.md`, `docs/system-architecture.md` | `/plan-ca-agent` → `/task-ca-agent` |
| **Step 3: Sensory Demo** | Team 3 + Team 4 | Frontend-first UI shell (`PROTOTYPE` → `DRAFT`) with mock state | `/implement-ca-agent` (UI) → `/run-ca-agent` (`:3000`) |
| **Step 4: Kanban Sync** | Team 1 | Initializes Kanban + exports Google Sheet CSV after UI sign-off | `/dashboard-ca-agent` (`#ecosystem` + `/api/kanban-export`) |
| **Step 5: Spec Lock & TDD** | Team 4 | Promotes spec to `APPROVED`, writes failing tests (`RED`), implements backend/auth (`GREEN`) | `/spec-check-ca-agent` → `/testing-ca-agent` → `/tdd-ca-agent` |
| **Step 6: Audit & QA** | Teams 5, 6, 7, 8 | Unit/E2E/API testing, SAST/secret scan, code review, QA scorecard | `/review-ca-agent` → `/verify-ca-agent` → `/security-audit-ca-agent` → `/release-check-ca-agent` |
| **Step 7: Docs & Brand** | Team 11 + Team 13 | PRDs, pitch decks, brand guidelines, SEO/AEO/GEO/AIO/SXO | `/handoff-ca-agent` |
| **Step 8: Deploy Ops** | Team 9 | Docker, Nginx, Redis, cloud/VPS deploy, scaling & rate limits | `/release-check-ca-agent` |
| **Step 9: 24×7 Ops** | Team 10 + Teams 12, 13 | Monitoring, error triage, vulnerability escalation back to Team 4 | `/errorlogs-ca-agent` • `/gitlogs-ca-agent` |

### 2. External Skill Mapping & Exact Trigger Timing

External skills are **optional (Developer Choice)** and **never loaded randomly**. Follow the registry in [`07-curated-external-skills-registry.md`](adlc-framework/.agents/skills/agentic-team-ecosystem/references/07-curated-external-skills-registry.md) and the full parameter & team-ownership tables in **[adlc-External-Skills-Guide.md](adlc-framework/guides/adlc-External-Skills-Guide.md)**: activate **at most 1–3 external skills per step**, pick **Rank #1 only** per category, and pass the **5-Point Security Vetting Checklist** before installing.

| Trigger Timing | Task / Bottleneck | Rank #1 External Skill | Frequency Tier | Owning Team |
|---|---|---|---|---|
| **Always-On Core** | Cross-IDE skill baseline & persistent memory | `anthropics/skills` · `claude-mem` | Every-Project Core | Team 2, Team 4, Team 14 |
| **Always-On Core** | Semantic symbol-level code navigation & editing | `serena` | Every-Project Core | Team 2, Team 4 |
| **Step 1 (Discovery)** | Relentless requirement & design-decision grilling | `grill-me` | Phase-Gate (Step 1) | Team 2, Team 14 |
| **Step 2 (Architecture)** | On-demand verified skill discovery | `find-skill` | Phase-Gate (Step 2) | Team 2 |
| **Step 3 (UI Demo)** | React/Next.js performance & UI/UX craft | `vercel-labs` / `modern-web-guidance` (Fallback: `ui-ux-pro-max`, `taste-skill`, `impeccable`, `emilkowalski/skills`, `awesome-design-skills`) | Every-Project Core | Team 3 |
| **Step 3 (Domain UI)** | Charts, spring animations, 3D hero (only if needed) | `recharts` · `motion-dev` · `react-spline` | Domain-Intuition | Team 3 |
| **Step 5 (AI/LLM Build)** | LLM agent pipelines or reverse-engineering legacy APIs | `dify` / `openhands` · `REA` | Domain-Intuition | Team 2, Team 4 |
| **Step 5–6 (E2E & Pre-Commit)** | Deterministic E2E tests & secret-leak prevention | `playwright` · `gitleaks` | Every-Project Core | Team 5, Team 6, Team 8 |
| **Step 6 (Security Gate)** | SAST (OWASP Top 10), CVE scan & git secret history | `semgrep` · `trivy` · `trufflehog` | Phase-Gate (Step 6) | Team 6 |
| **Step 7 (Docs & Growth)** | Pitch decks, technical SEO/AEO/GEO/AIO/SXO, social scheduling | `ppt-master` · `claude-seo` · `postiz-app` | Phase-Gate / Domain | Team 11, Team 13 |

### 3. Adding New Custom Features Later or Mid-Development

When adding any new custom feature during an active project or after launch, **Agentic Skill remains First Choice**:
1. **Check Spec Impact:** If modifying an already-`APPROVED` feature, run `/change-request-ca-agent` (`CR-###`) first.
2. **Re-Enter via Agentic Skill:** Run `/team-ecosystem-ca-agent <domain-or-feature>` to classify the new feature and let **Team 14** guide the scope.
3. **Run the SDD-Vibe Loop for That Feature:** `/plan-ca-agent` → `/task-ca-agent` → new spec in `docs/features/NNN-name.md` (`PROTOTYPE`) → `/implement-ca-agent` + `/run-ca-agent` (sensory UI) → `/dashboard-ca-agent` (Kanban sync) → `/spec-check-ca-agent` (`APPROVED`) → `/testing-ca-agent` (`RED`) → `/tdd-ca-agent` (`GREEN/REFACTOR`) → `/review-ca-agent` → `/verify-ca-agent` → `/security-audit-ca-agent`.

### 4. Preset Multi-IDE Chat Tabs (Claude Code, Antigravity, Cursor, Windsurf, Codex, Copilot)

Run `python scripts/sync_ide_adapters.py --ides auto` (or `--ides all` for multi-IDE; inside `sdlc-framework/` for `20` canonical `/-ca-agent` commands, or inside `adlc-framework/` for `35` commands) to preset commands, skills, and lifecycle hooks into your active host IDE:
- **Claude Code:** `.claude/commands/`, `.claude/skills/`, `.claude/settings.json`
- **Antigravity:** `.agents/workflows/` + `.agents/hooks.json`
- **Cursor / Windsurf / Codex / Copilot:** `.cursor/`, `.windsurf/`, `.codex/`, `.github/prompts/`
- **Multi-Tab Pattern:** Keep separate chat tabs per Group or Step (e.g., Tab 1: `/team-ecosystem-ca-agent` + `/plan-ca-agent`, Tab 2: `/run-ca-agent`, Tab 3: `/tdd-ca-agent`, Tab 4: `/dashboard-ca-agent`) so each context window stays focused and token-efficient.

---

## 📁 Repository Architecture Blueprint

```text
Agentic-SDD-Vibe/
├── README.md                                         # Tri-framework overview, quick-start & architecture
├── COMPLETE-STEP-BY-STEP-GUIDE.md                    # End-to-end operator walkthrough
├── CHANGELOG.md                                      # Versioned release history
├── LICENSE.md                                        # MIT License (Chandan Adhikary)
├── GEMINI.md                                         # Master Agent Configuration & Operational Contracts
├── llms.txt / llms-full.txt                          # Machine-readable agent & AEO navigation index
├── .github/
│   ├── SECURITY.md                                   # Vulnerability disclosure & security policy
│   ├── scripts/check_framework_parity.py             # Shared script & dashboard parity guard
│   └── workflows/frameworks-ci.yml                   # CI pipeline validating all frameworks & ca-skills-guide
├── docs/diagrams/                                    # 69 editorial 2D SVGs + interactive gallery.html
├── examples/                                         # Reference example projects (e.g., taskflow-saas/)
│
└── 📦 CANONICAL STARTER BLUEPRINTS & PORTABLE SUITE:
    ├── vibe-code-framework/                          # Vibe-Coding Starter Template (Ports :4400 / :4002)
    │   └── guides/                                   # Vibe-Code & Production Reference Guides
    ├── sdlc-framework/                               # Full 1-in-2 SDLC Starter Template (Ports :4200 / :4000)
    │   └── guides/                                   # SDD-Vibe-*.md SDLC & Reference Guides
    ├── adlc-framework/                               # Full ADLC + 14-Team + FDE Template (Ports :4300 / :4100)
    │   └── guides/                                   # ADLC, Team Ecosystem, Eval & FDE Guides
    └── ca-skills-guide/                              # Portable single-folder tri-framework skill suite
```

---

## 📋 System Requirements & Prerequisites

**sdlc-framework** requires **zero external `npm` or `pip` packages** (`devDependencies: {}` in `package.json`, and all Python scripts use only the Python standard library).

| Requirement | Minimum / Supported | Purpose |
| :--- | :--- | :--- |
| **Operating System** | Windows 10/11, macOS, or Linux | Runs terminal wrappers (`activate-ca-agents.bat` / `activate-ca-agents`) and IDEs |
| **Python** *(Required)* | **Python 3.9+** | Runs `init_project.py`, `sync_ide_adapters.py`, `check_docs.py`, and `manifest.py` |
| **Node.js** *(Required)* | **Node.js ≥ 18.0.0** | Runs `scripts/run-tests.js` and the zero-dependency Mission Control dashboard (`:4200`) |
| **AI Coding IDE / CLI** *(Required)* | Any 1+: Antigravity, Claude Code, Cursor, Windsurf, OpenCode, Codex, Trae, or VS Code | Discovers `.agents/` commands, skills, and rules |
| **Git & GitHub** *(Optional)* | Git `2.x+` (GitHub / GitLab / Bitbucket / Local-only) | **Not required to start** — download the ZIP and work 100% locally, or connect your own GitHub repo in your IDE anytime |
| **Stack & Audit Tools** *(Optional)* | `pre-commit`, `gitleaks`, `semgrep`, `trivy`, `playwright`, Docker, [Headroom](https://github.com/headroomlabs-ai/headroom), [`task-observer`](https://github.com/rebelytics/one-skill-to-rule-them-all) | Only needed if you enable optional pre-commit hooks, context/token compression, session skill observation, or project-specific security/E2E gates |

### Pre-Flight Verification (Optional Check)
```bash
python --version   # or: py -3 --version (Windows)
node --version     # >= v18.0.0
```

### Download / Clone / Fork Options (Separable or Full Repo)

You do **not** have to download the entire `Agentic-SDD-Vibe` repository if you only need one framework or `ca-skills-guide/`. Choose either a **1-click separable download**, a **1-command terminal download**, or the **full repository**:

#### Option 1 — 1-Click Browser Download (Only What You Need, No Git Required)
Download the standalone `.zip` (or `.tar.gz` from [GitHub Releases](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest)) for just the package you want:

| Package | Who It Is For | Direct 1-Click ZIP | Alternate `.tar.gz` |
| :--- | :--- | :--- | :--- |
| **`vibe-code-framework/`** | Non-coders & rapid Stage A UI prototypes | [**Download `vibe-code-framework.zip`**](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/vibe-code-framework.zip) | [`vibe-code-framework.tar.gz`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/vibe-code-framework.tar.gz) |
| **`sdlc-framework/`** | Production web apps, SaaS, APIs & DBs | [**Download `sdlc-framework.zip`**](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/sdlc-framework.zip) | [`sdlc-framework.tar.gz`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/sdlc-framework.tar.gz) |
| **`adlc-framework/`** | AI agents, RAG, MCP, evals & 14-team enterprise | [**Download `adlc-framework.zip`**](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/adlc-framework.zip) | [`adlc-framework.tar.gz`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/adlc-framework.tar.gz) |
| **`ca-skills-guide/`** | Portable single-folder suite for any existing repo | [**Download `ca-skills-guide.zip`**](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/ca-skills-guide.zip) | [`ca-skills-guide.tar.gz`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/ca-skills-guide.tar.gz) |

#### Option 2 — 1-Command Terminal Download (Single Folder Only)
Replace `sdlc-framework` with `vibe-code-framework`, `adlc-framework`, or `ca-skills-guide` as needed:

```bash
# A. Direct archive download + extract (macOS / Linux — no Git or Node required)
curl -L https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/sdlc-framework.tar.gz | tar -xz

# B. Scaffold directly into a new folder with degit (no .git history)
npx degit ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/sdlc-framework my-app

# C. Git sparse-checkout (downloads only the chosen folder via Git)
git clone --filter=blob:none --sparse https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY.git && cd Agentic-Development-SDD-Vibe-ChandanAY && git sparse-checkout set sdlc-framework
```

```powershell
# Windows PowerShell — direct ZIP download + extract (no Git or Node required)
Invoke-WebRequest -Uri "https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/sdlc-framework.zip" -OutFile "sdlc-framework.zip"; Expand-Archive -Path "sdlc-framework.zip" -DestinationPath "."
```

#### Option 3 — Full Repository Download / Clone / Fork / Template
- **Full ZIP (All Frameworks + Guides + Diagrams):** Click **Code → Download ZIP** on GitHub (or download the full source archive on [GitHub Releases](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest)).
- **GitHub Fork / Template / Clone:** **Fork** [`ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY), click **Use this template**, or run `git clone https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY.git`.

---

## ⚡ Quick-Start Guide (Step-by-Step for Any Project)

### Step 1: Choose & Copy Your Blueprint (`vibe-code-framework/`, `sdlc-framework/`, or `adlc-framework/`)

- **Option A — 1-Click GitHub Template:** Click **Use this template → Create a new repository** on GitHub *(enabled via Repo Settings → Template repository)*, then open your chosen framework folder at the workspace root.
- **Option B — Copy & Rename Locally:**
  1. Copy **`vibe-code-framework/`** *(for rapid frontend-first sensory prototypes & demos)*, **`sdlc-framework/`** *(for production web/SaaS/APIs)*, **or** **`adlc-framework/`** *(for AI agents/RAG/MCP/fine-tuning/FDE)* to your clean workspace.
  2. Rename the directory to your target application name using **any naming style you prefer** — `UPPERCASE`, `lowercase`, `CamelCase`, `PascalCase`, `snake_case`, or `kebab-case` (e.g., `MyAwesomeSaaS/`, `my-agent-app/`, `MY_SAAS/`, or `myAwesomeApp/`).
  3. Open the renamed folder at the **root** in your AI coding IDE (Cursor, Windsurf, Claude Code, Antigravity, VS Code).

### Step 2: One-Word Chat Activation (`activate`), Verification & Dashboard
Inside your renamed project folder:
1. **In AI Chat (Zero-Friction):** Just type **`activate`** (or `activate ca agents` / `/activate-ca-agent`) — automatically runs `python scripts/init_project.py --ides auto` (detecting your active IDE, pruning unused IDE adapters unless `--no-prune`, and generating Prettier/ESLint/pre-commit configs only when declared in `package.json` or opted in via `--with-runtime-configs` / `--install-git-hooks`), verifies `logs/`, `check_docs.py`, and `manifest.py --check`, self-resolves any setup errors, and announces your codebase is ready. *(In terminal/shell scripts, keep collision-free `activate-ca-agents` / `activate-ca-agents.bat` to avoid Python `venv` conflicts.)*
2. **In Terminal (Wrapper or `.py`):** Run `.\activate-ca-agents.bat` (Windows), `./activate-ca-agents` (macOS/Linux), `python scripts/init_project.py --ides auto` (pass `--ides all` for multi-IDE), or use the interactive onboarding wizard / Core-5 minimal mode:
   - `python scripts/init_project.py --wizard` *(3-question setup + starter prompt)*
   - `python scripts/init_project.py --ides auto --minimal` *(syncs only Core commands: `activate`, `plan`, `run`, `tdd`/`implement`, `verify`, `release-check`)*
   - **Graduate `vibe` → `sdlc` → `adlc` anytime:** `python ca-skills-guide/scripts/graduate_framework.py --target <project-dir> --to sdlc --ides auto` *(preserves `docs/features/`, `docs/plan.md`, and `logs/`)*
3. **Chat Dropdown:** Focus your AI assistant chat box and type `/`:
   - In **`vibe-code-framework/`**: verify all `12` optional `*-ca-agent` commands appear (`/activate-ca-agent`, `/plan-ca-agent`, `/system-design-ca-agent`, `/frontend-design-ca-agent`, `/backend-design-ca-agent`, `/implement-ca-agent`, `/run-ca-agent`, `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/dashboard-ca-agent`, `/errorlogs-ca-agent`).
   - In **`sdlc-framework/`**: verify all `20` canonical `*-ca-agent` commands appear.
   - In **`adlc-framework/`**: verify all `35` commands (`20` canonical + `/team-ecosystem-ca-agent` + `14` `/team-1-ca-agent` .. `/team-14-ca-agent`) appear.
4. **Launch Mission Control Dashboard (Zero Port Conflict with `:3000` Project Frontend):**
   ```bash
   # vibe-code-framework (Vibe-Code) -> Frontend :4400, Backend :4002
   node scripts/run_dashboard.js --install

   # sdlc-framework (SDLC) -> Frontend :4200, Backend :4000
   node scripts/run_dashboard.js --install

   # adlc-framework (ADLC) -> Frontend :4300, Backend :4100
   node scripts/run_dashboard.js --install --topic "ADLC Multi-Agent"
   # Additional ADLC AI Security gate:
   python scripts/ai_security_check.py
   ```

### Lean Quick-Start Profiles (Fast-Track)

| Track | Framework | 4–5 Step Fast-Track Loop |
|---|---|---|
| **Vibe-Code Track** *(Frontend Sensory Demo / Prototypes)* | `vibe-code-framework/` | *(Optional)* `/activate-ca-agent` → `/plan-ca-agent` (`docs/features/` Flat Mode `PROTOTYPE`) → `/implement-ca-agent` → `/run-ca-agent` (`:3000` UI demo) → `/verify-ca-agent` |
| **SDLC Track** *(Web / SaaS / API)* | `sdlc-framework/` | `/activate-ca-agent` → `/plan-ca-agent` (`docs/features/` `PROTOTYPE`) → `/run-ca-agent` (`:3000` UI demo) → `/tdd-ca-agent` (`APPROVED` + Red-Green-Refactor) → `/verify-ca-agent` |
| **ADLC Track** *(Agents / RAG / LLM / FDE)* | `adlc-framework/` | `/activate-ca-agent` → `/team-ecosystem-ca-agent` or `/plan-ca-agent` (`docs/agents/` `AGENT-###` + autonomy/budgets) → `/run-ca-agent` (trajectory sandbox) → `/tdd-ca-agent` (`adlc-evals`) → `/security-audit-ca-agent` (`ai_security_check.py`) → `/verify-ca-agent` |

*(Scale up to `/dashboard-ca-agent`, `/change-request-ca-agent`, or `/handoff-ca-agent` whenever your project grows.)*

---

## 🛡️ The 20 Canonical Collision-Free Slash Commands (+ 15 ADLC Team Commands)

All custom commands carry the `-ca-agent` namespace to guarantee zero collisions with IDE-reserved tokens (`20` canonical SDLC commands in `sdlc-framework/.agents/commands/`; `35` total in `adlc-framework/.agents/commands/`: `20` canonical + `/team-ecosystem-ca-agent` + `14` direct `/team-1-ca-agent` .. `/team-14-ca-agent` commands):

| Category | Slash Commands Available | Operational Scope |
| :--- | :--- | :--- |
| **Workspace Activation** | `/activate-ca-agent` | Initializes active IDE adapters (`--ides auto`; `--ides all` for multi-IDE), verifies `logs/`, and checks docs & manifest |
| **Planning & Specs** | `/plan-ca-agent` · `/task-ca-agent` · `/spec-check-ca-agent` · `/change-request-ca-agent` | Discovery research, post-planning `docs/*.md` handoff, task harness initialization, spec validation, change impact assessment |
| **Execution & TDD** | `/testing-ca-agent` · `/tdd-ca-agent` · `/implement-ca-agent` · `/run-ca-agent` | Failing test execution, Red-Green-Refactor, bounded implementation, Phase 2 sensory demo & dev server startup |
| **Quality & Security** | `/review-ca-agent` · `/verify-ca-agent` · `/security-audit-ca-agent` · `/release-check-ca-agent` | Git diff review, criteria verification scorecard, SAST security scan, production release gate |
| **Diagnostics, Telemetry & Handoff** | `/errorlogs-ca-agent` · `/gitlogs-ca-agent` · `/dashboard-ca-agent` · `/handoff-ca-agent` | Stack trace root-cause triage, git commit audit trails, live Mission Control dashboard (`:4200`), engineering handoff dossiers |
| **Agentic Team Ecosystem** | `/team-ecosystem-ca-agent` · `/team-1-ca-agent` .. `/team-14-ca-agent` | **First-choice** 14-team orchestrator (`agentic-team-ecosystem`) plus 1:1 direct team triggers across SaaS, E-commerce, Brand, Software, App, Agents, LLM/Fine-Tuning/Feature Engineering, AI/ML, GenAI, AI Automations, CV & OS builds |

---

## 📖 Complete Documentation Catalog

### 1. Unified 1-in-2 Framework Master Guides
- **[sdlc-Activation-Guide.md](sdlc-framework/guides/sdlc-Activation-Guide.md)** — Complete guide to collision-free **`activate ca agents`** / `/activate-ca-agent`, terminal wrappers, `.py` scripts, and IDE adapter sync.
- **[adlc-Team-Based-Guide.md](adlc-framework/guides/adlc-Team-Based-Guide.md)** — Detailed **"When & What to Use"** playbook for all **4 Groups & 14 Teams** (`agentic-team-ecosystem`), domain maps, model tiers, and situation-based triggers.
- **[sdlc-External-Skills-Guide.md](sdlc-framework/guides/sdlc-External-Skills-Guide.md)** — Complete tabular external skills reference with **all parameters viewed** (`Rank #1` critical criteria, Trust Tier, Multiple-Times Use, Developer's Choice & Suggest-to-User mode, and Working Details).
- **[sdlc-Token-Optimization-Guide.md](sdlc-framework/guides/sdlc-Token-Optimization-Guide.md)** — Dual-Budget Token Strategy: burn 50–80% fewer tokens on routine work while unleashing Full-Potential models on planning, research, complex computations, and security.
- **[sdlc-Production-Guide-Universal.md](sdlc-framework/guides/sdlc-Production-Guide-Universal.md)** — Universal 1-in-2 production guide with variable mapping for any SaaS, web app, or enterprise platform.
- **[adlc-ADLC-vs-SDLC-and-FDE-Guide.md](adlc-framework/guides/adlc-ADLC-vs-SDLC-and-FDE-Guide.md)** — Dual-Track guide for **ADLC vs. SDLC vs. Hybrid** (Agent Behavioral Specs, Golden/Trajectory/Rubric Evals, AgentOps) and **Forward Deployed Engineering (FDE)** (Field-to-Core customer immersion, hardening & handoff).
- **[sdlc-Suggestion-Agent-and-Deployment-Guide.md](sdlc-framework/guides/sdlc-Suggestion-Agent-and-Deployment-Guide.md)** — First-to-Last **Suggestion & Deployment Guidance Agent** guide across Research, Pain-Point Solving, Design, Planning, Build, Testing, and Live Deployment.
- **[sdlc-Custom-Slash-Command-Universal.md](sdlc-framework/guides/sdlc-Custom-Slash-Command-Universal.md)** — Tabular operational reference for the 20 canonical SDLC commands (see [adlc-Custom-Slash-Command-Universal.md](adlc-framework/guides/adlc-Custom-Slash-Command-Universal.md) for all 35 ADLC + 14-team commands).

### 2. Concrete Reference Implementations (Hospital & School Management System Guides)
- **[sdlc-Custom-Slash-Command-SMS.md](sdlc-framework/guides/sdlc-Custom-Slash-Command-SMS.md)** — Complete, layman-friendly, step-by-step granular SDLC guide for building a **Role-Based Hospital Management System (CityCare HMS)** with `/-ca-agent` slash commands, GitHub/official skills & plugins, and `"In Case of Scenario..."` walkthroughs.
- **[sdlc-Production-Guide-SMS.md](sdlc-framework/guides/sdlc-Production-Guide-SMS.md)** — Step-by-step 1-in-2 production guide for building **EduSphere SMS** (Frontend Sensory Demo → PostgreSQL RLS, TDD & FERPA compliance).

---

## 📦 Complete Blueprint Collections

Every module in **Agentic-SDD-Vibe** is packaged as a self-contained, zero-lock-in collection so developers and AI agents can inspect, copy, or verify exact source files without hidden dependencies:

| Collection | Location | What Is Included | Runtime / Stack |
|---|---|---|---|
| **Core Vibe-Code Blueprint** | [`vibe-code-framework/`](vibe-code-framework/) | Stage A frontend-first sensory prototyping, strictly Flat Mode `docs/features/`, `12` optional commands, `23` Vibe skills, `:4400/:4002` dashboard | Python 3.9+ stdlib, Node.js ≥ 18 |
| **Core 1-in-2 SDLC Blueprint** | [`sdlc-framework/`](sdlc-framework/) | Deterministic SDLC governance docs, `docs/features/` (Flat/Modular), `20` commands, `27` skills, TDD + SAST, `:4200/:4000` dashboard | Python 3.9+ stdlib, Node.js ≥ 18 |
| **Core ADLC & Multi-Agent Blueprint** | [`adlc-framework/`](adlc-framework/) | Agent contracts (`docs/agents/`), `35` commands (`14`-Team Ecosystem), `31` skills, Golden/Trajectory/Red-Team evals, `ai_security_check.py`, `:4300/:4100` | Python 3.9+ stdlib, Node.js ≥ 18 |
| **20+ Collision-Free Slash Commands** | [`sdlc-framework/.agents/commands/`](sdlc-framework/.agents/commands/) | `*-ca-agent` workflow contracts synced across 8+ AI IDEs (35 commands in `adlc-framework/`) | Markdown + YAML frontmatter |
| **14-Team Agentic Ecosystem** | [`agentic-team-ecosystem`](adlc-framework/.agents/skills/agentic-team-ecosystem/SKILL.md) | 4 Groups, 14 specialized teams (Arch, UI, Dev, QA, Sec, Docs, SEO/AEO/GEO/AIO/SXO) | Agent Skills Standard |
| **Mission Control Dashboard** | [`sdlc-framework/project-dashboard/`](sdlc-framework/project-dashboard/) | Local Kanban, agent inbox, & token telemetry UI (`http://localhost:4200`) | React, TypeScript, Vite, Tailwind |
| **3D & Workflow SVG Pack** | [`docs/diagrams/gallery.html`](docs/diagrams/gallery.html) | 69 architecture & pipeline SVGs with interactive gallery preview | Pure SVG + HTML |
| **AEO & AI-Discoverability Kit** | [`sdlc-framework/.agents/templates/aeo/`](sdlc-framework/.agents/templates/aeo/) | Reusable `llms.txt`, `robots.txt`, `sitemap.xml`, JSON-LD templates & `check_aeo.py` | Markdown, XML, JSON-LD, Python |
| **Stage-D Deployment Pack** | [`sdlc-framework/.agents/templates/deploy/`](sdlc-framework/.agents/templates/deploy/) | Multi-stage `Dockerfile`, `docker-compose.yml`, and zero-dependency HTTP `smoke_check.py` | Docker, Compose, Python 3.9+ stdlib |

---

## ❓ Frequently Asked Questions (FAQ)

<details>
<summary><strong>What is Agentic-SDD-Vibe and how do its three frameworks work?</strong></summary>

**Agentic-SDD-Vibe** is a tri-framework suite organized by workflow rigor and production scope:
- **`vibe-code-framework/`**: Stage A frontend-first sensory prototyping (`:3000`), strictly **Flat Mode** `docs/features/NNN-kebab-name.md`, `12` optional `*-ca-agent` commands, `23` Vibe skills, and `:4400/:4002` dashboard.
- **`sdlc-framework/`**: Full **1-in-2 SDLC** combining Stage A sensory demos with locked `APPROVED` specs (`docs/features/`), Red-Green-Refactor TDD, SAST, `20` canonical commands, `27` skills, and `:4200/:4000` dashboard.
- **`adlc-framework/`**: Full **ADLC Orchestration** with `docs/agents/` (`AGENT-###`), `35` commands (`20` canonical + `/team-ecosystem-ca-agent` + `14` `/team-1..14-ca-agent`), `31` skills, Golden/Trajectory/Red-Team evals, FDE, OWASP LLM/Agentic Top-10 security, and `:4300/:4100` dashboard.
</details>

<details>
<summary><strong>Does Agentic-SDD-Vibe require external npm or pip dependencies?</strong></summary>

No. All three core frameworks (`vibe-code-framework/`, `sdlc-framework/`, and `adlc-framework/`) require **zero external `npm` or `pip` packages** (`devDependencies: {}` in `package.json`), using only Python 3.9+ standard library and Node.js ≥ 18.0.0.
</details>

<details>
<summary><strong>Does the live Mission Control Dashboard and diagram preview match the source code?</strong></summary>

Yes. The Mission Control Dashboard (`:4400/:4002` for Vibe-Code, `:4200/:4000` for SDLC, `:4300/:4100` for ADLC) and the `docs/diagrams/gallery.html` showcase are built directly from the open-source files in this repository with full source-to-preview parity.
</details>

<details>
<summary><strong>What license and usage rights apply?</strong></summary>

**Agentic-SDD-Vibe** is distributed under the [MIT License](LICENSE.md). Any project instantiated from `vibe-code-framework/`, `sdlc-framework/`, or `adlc-framework/` has complete sovereignty to choose its own license for unlimited personal or commercial applications.
</details>

---

## 🧪 Testing & CI Verification

The repository includes an automated CI pipeline ([`.github/workflows/frameworks-ci.yml`](.github/workflows/frameworks-ci.yml)) and local validation scripts across all three frameworks and `ca-skills-guide/`:

```bash
# Framework parity, docs, manifest & AEO checks
python .github/scripts/check_framework_parity.py
python sdlc-framework/scripts/check_docs.py
python sdlc-framework/scripts/manifest.py --check
python sdlc-framework/scripts/check_aeo.py

# Portable skill suite bundle & unit tests
python ca-skills-guide/scripts/build_bundle.py --check
python ca-skills-guide/scripts/doctor.py --self-only --strict
python -m unittest discover -s ca-skills-guide/tests -v

# Framework script test suite (run inside vibe-code-framework/, sdlc-framework/, or adlc-framework/)
node scripts/run-tests.js
```

---

## 🛡️ Security, Contributing & License

- **Security Policy:** See [`.github/SECURITY.md`](.github/SECURITY.md) for vulnerability reporting and secret-redaction rules. Never commit API keys, credentials, or unsanitized logs.
- **Contributing:** Keep shared scripts and dashboard files in sync across all three frameworks (`check_framework_parity.py`), update `MANIFEST.json` (`manifest.py`) and `ca-skills-guide/bundles/` (`build_bundle.py`) when modifying `.agents/` assets, and verify all CI checks pass before opening a PR.
- **Current Release:** **`v3.2.0`** — see [CHANGELOG.md](CHANGELOG.md) for full release history and versioned changes.
- **License:** This repository and all three frameworks are distributed under the [MIT License](LICENSE.md). All projects instantiated from `vibe-code-framework/`, `sdlc-framework/`, or `adlc-framework/` maintain complete sovereignty to choose their own application licenses and tech stacks.