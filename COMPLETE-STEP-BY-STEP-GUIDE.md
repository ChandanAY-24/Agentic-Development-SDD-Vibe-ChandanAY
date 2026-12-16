<div align="center">

# Complete Step-by-Step Guide — `Agentic-SDD-Vibe`
### From First-Time Layman to Advanced Developer: All 3 Frameworks (`Vibe` · `SDLC` · `ADLC`) & `ca-skills-guide`

**Zero External Dependencies · Zero Project Conflicts · Terminal + AI Chat Ready**  
**Author:** [Chandan Adhikary](https://github.com/ChandanAY-24) · **GitHub:** [`ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY)

[1. Plain-English Orientation](#1-plain-english-orientation-for-laymen--first-timers) •
[2. Zero-Error Pre-Flight](#2-zero-error-pre-flight-checklist) •
[3. Zero-Conflict Guarantee](#3-why-this-never-conflicts-with-your-universal-projects) •
[4. Vibe-Code](#4-track-1--vibe-code-framework-layman--non-coder--rapid-ui-demo) •
[5. Full SDLC](#5-track-2--sdlc-framework-juniorsenior-dev--production-apps) •
[6. Full ADLC](#6-track-3--adlc-framework-senioradvanced--ai-agents--enterprise) •
[7. `ca-skills-guide`](#7-track-4--ca-skills-guide-drop-in-for-any-existing-or-new-project) •
[8. Terminal vs. Chat](#8-side-by-side-cheat-sheet-terminal-vs-ai-chat) •
[9. Troubleshooting](#9-zero-error-troubleshooting--prevention-playbook)

</div>

---

## 1. Plain-English Orientation (For Laymen & First-Timers)

If you have never used an AI coding framework before, think of **`Agentic-SDD-Vibe`** as a **safety harness + step-by-step recipe book** for your AI coding assistant (Cursor, Windsurf, Claude Code, Antigravity, Codex, VS Code Copilot, or Trae).

Instead of letting an AI guess what you want and break your project, this repository gives you **3 ready-to-use project blueprints** plus **1 portable drop-in folder (`ca-skills-guide/`)**:

![Agentic-SDD-Vibe Executive Workflow](docs/diagrams/workflow-executive-overview.svg)

### At-a-Glance Comparison

| Option | Best For | Commands (`*-ca-agent`) | Skills | Dashboard Ports | Production Ready? |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **[`vibe-code-framework/`](vibe-code-framework/README.md)** | Non-coders, founders, quick UI mockups | `12` *(optional)* | `22` | `:4400` / `:4002` | ⚠️ **Prototypes & learning only** |
| **[`sdlc-framework/`](sdlc-framework/README.md)** | Junior–Senior devs, Web/SaaS, APIs, DBs, Mobile | `20` *(mandatory)* | `26` | `:4200` / `:4000` | ✅ **Yes (recommended for production)** |
| **[`adlc-framework/`](adlc-framework/README.md)** | Senior/Advanced devs, AI Agents, RAG, MCP, ML/CV | `35` *(20 + 15 team)* | `30` | `:4300` / `:4100` | 🏆 **Best for AI-native & enterprise** |
| **[`ca-skills-guide/`](ca-skills-guide/README.md)** | **Any existing or new repo** (all 3 modes in 1 folder) | `12` / `20` / `35` *(auto)* | `22` / `26` / `30` | Matches mode | ✅ **Matches active mode** |

### Staged Workflow & Gates (Universal Across SaaS, Web, App & Software)

1. **Rename / Activate (`/activate-ca-agent`):** Writes `.adlc-sdlc-vibe.json`, activates JIT hooks & model/effort routing, and generates runtime configs (IDE adapters, `.prettierrc`, etc.) only when required.
2. **Research & Plan (`/plan-ca-agent`):** Deep web research, `grill-me`, working JIT `prompt-builder`, domain-scope categorization/pruning (`prune_domain_scope.py`), feature selection, and `task-tracker/Task-Tracking.xlsx` → **Manual Verification Gate #1**.
3. **System Design (`/system-design-ca-agent`):** HLD/LLD, DDD, 17-Pillar topology, and `diagram-design` editorial 2D SVG visualizations → **Developer Confirmation Gate #2**.
4. **Frontend Design & Seed Prototype (`/frontend-design-ca-agent` + `/run-ca-agent`):** Golden Rules of Design (Rule of Thirds, Golden Ratio `1.618`, 60-30-10), 2–3 explored directions, MotionSites.ai / Mobbin / Pinterest / Awwwards references, permission-gated `external_skills.py` install, Public Landing / Home / Login / Dashboard blueprints → **Gate #3** → Seed-data Prototype → **Gate #4**.
5. **Backend / BaaS Design (`/backend-design-ca-agent`):** API contracts, DB schema, BaaS rules, AuthN/AuthZ, RBAC/RLS (gated on Gate #4) → **Gate #5**.
6. **Implement, TDD, Verify & Release (`/implement-ca-agent`, `/tdd-ca-agent`, `/verify-ca-agent`, `/release-check-ca-agent`):** Mid-flight feature add/modify via `/change-request-ca-agent`; Git/GitHub actions remain strictly opt-in.

> **Good News for Beginners:** You can start in **`vibe`** to see your app on screen in minutes, and later **upgrade** the exact same project to **`sdlc`** or **`adlc`** without throwing away any code!
>
> **Download Only What You Need (or Full Repo):** Grab a standalone 1-click ZIP from [GitHub Releases](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest) — [`vibe-code-framework.zip`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/vibe-code-framework.zip), [`sdlc-framework.zip`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/sdlc-framework.zip), [`adlc-framework.zip`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/adlc-framework.zip), or [`ca-skills-guide.zip`](https://github.com/ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/releases/latest/download/ca-skills-guide.zip) — or use `npx degit ChandanAY-24/Agentic-Development-SDD-Vibe-ChandanAY/<folder> my-app`, `git sparse-checkout`, or **Code → Download ZIP** for the full repository.

---

## 2. Zero-Error Pre-Flight Checklist

Before running any command, check these **3 things** once on your computer. All scripts use **zero external `pip` or `npm` packages**—only built-in Python and Node.js.

| Requirement | Minimum Version | Why You Need It |
| :--- | :--- | :--- |
| **Python** *(Required)* | **3.9+** | Runs activation, IDE sync, doc checks, and `doctor.py` (uses Python standard library only). |
| **Node.js** *(Required for Dashboard/Tests)* | **18.0.0+** | Runs `scripts/run_dashboard.js` and `scripts/run-tests.js` (`devDependencies: {}`). |
| **AI Coding IDE / CLI** *(Required for Chat)* | Any 1+ | Antigravity, Claude Code, Cursor, Windsurf, Codex, GitHub Copilot, Trae, or VS Code. |
| **Git** *(Optional)* | 2.x+ | Not required to start—you can download the ZIP and work 100% locally. |

### Run This 5-Second Check in Your Terminal

**Windows (PowerShell or CMD):**
```powershell
python --version
# If Windows says "python is not recognized", try:
py -3 --version

node --version
```

**macOS / Linux (`bash` or `zsh`):**
```bash
python3 --version
node --version
```

> **Expected result:** Python `3.9` or higher, and Node `v18.0.0` or higher. Once both print a version number, you are ready for zero-error execution.

---

## 3. Why This Never Conflicts With Your Universal Projects

Developers often worry that adding an AI framework will break their existing project setup. `Agentic-SDD-Vibe` is engineered with **5 strict isolation guarantees**:

1. **Collision-Free Command Names (`*-ca-agent` & `activate-ca-agents`):**
   - Never uses bare `/plan`, `/run`, `/review`, `activate`, or `start`.
   - Every slash command ends in **`-ca-agent`** (e.g., `/plan-ca-agent`, `/run-ca-agent`), so it never clashes with IDE built-in slash commands.
   - Terminal scripts are named **`activate-ca-agents`** (not `activate`), so they never clash with Python `venv\Scripts\activate` or PowerShell `Start-Process`.
2. **Zero Port Collisions:**
   - Your application runs on its normal port (e.g., **`:3000`**, `:5173`, `:8000`).
   - The Mission Control Dashboards use completely separate ports:
     - `vibe-code-framework`: **`:4400`** (UI) / **`:4002`** (API)
     - `sdlc-framework`: **`:4200`** (UI) / **`:4000`** (API)
     - `adlc-framework`: **`:4300`** (UI) / **`:4100`** (API)
3. **Zero Dependency Pollution:**
   - Never touches or installs packages into your `package.json`, `requirements.txt`, `pyproject.toml`, `go.mod`, `Cargo.toml`, or `pubspec.yaml`.
4. **Brownfield Protection (Never Overwrites Your Files):**
   - `ca-skills-guide/scripts/activate.py` **never overwrites** existing `AGENTS.md`, `docs/plan.md`, `docs/spec.md`, or `README.md` unless you explicitly pass `--force`.
   - You can preview every change first with **`--dry-run`** (zero files modified).
5. **Clean `logs/` Hygiene:**
   - All runtime, test, and error logs go inside `logs/` (tracked via `logs/.gitkeep`, with `logs/*.log` added to `.gitignore`), keeping your project root spotless and preventing secret leaks.

---

## 4. Track 1 — `vibe-code-framework/` (Layman / Non-Coder / Rapid UI Demo)

**Best for:** Beginners, founders, designers, or anyone who wants to describe an idea in plain English and see a working frontend prototype on screen (`:3000`).

### Step 1 — Copy & Open Your Project
1. Copy the **`vibe-code-framework/`** folder to your workspace and rename it to your app name (e.g., `my-first-app/`).
2. Open **`my-first-app/`** as the root folder in your AI IDE.

### Step 2 — Activate in Terminal
Open the terminal inside `my-first-app/` and run:

- **Windows (PowerShell):**
  ```powershell
  .\activate-ca-agents.bat
  ```
- **macOS / Linux:**
  ```bash
  chmod +x activate-ca-agents
  ./activate-ca-agents
  ```
- **Universal Python Fallback (Any OS):**
  ```bash
  python scripts/init_project.py --ides all
  python scripts/check_docs.py
  python scripts/manifest.py --check
  ```

### Step 3 — Activate & Run in AI Chat
1. Open your AI IDE chat and type:
   ```text
   activate ca agents
   ```
   *(Or type `/activate-ca-agent`.)*
2. Type `/` in the chat box to verify the **`12` Vibe commands** appear:
   `/activate-ca-agent`, `/plan-ca-agent`, `/system-design-ca-agent`, `/frontend-design-ca-agent`, `/backend-design-ca-agent`, `/implement-ca-agent`, `/run-ca-agent`, `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/dashboard-ca-agent`, `/errorlogs-ca-agent`.
3. **Build Your Prototype (Plain English or Slash Commands):**
   - Type `/plan-ca-agent` (or just describe your app idea in plain English) to align on the UI layout.
   - Type `/implement-ca-agent` to build the Stage A frontend UI with mock data.
   - Type `/run-ca-agent` to launch your live app preview on **`http://localhost:3000`**.
4. **Optional Mission Control Dashboard (`:4400` / `:4002`):**
   - In chat: `/dashboard-ca-agent`
   - In terminal: `node scripts/run_dashboard.js --install`

> [!WARNING]
> `vibe-code-framework/` is designed for **prototypes, demos, and learning**. When you are ready for real databases, user login, and production traffic, switch to **`sdlc-framework/`** or upgrade via **`ca-skills-guide`**.

---

## 5. Track 2 — `sdlc-framework/` (Junior–Senior Dev / Production Apps)

**Best for:** Production web apps, SaaS, REST/GraphQL APIs, databases, authentication, CLI tools, and mobile apps using the **1-in-2 Single Workflow** (UI Demo first → Locked Spec → Red-Green-Refactor TDD → SAST & Release).

### Step 1 — Copy & Open Your Project
1. Copy **`sdlc-framework/`** to your workspace and rename it (e.g., `my-saas-app/`).
2. Open **`my-saas-app/`** at the root in your AI IDE.

### Step 2 — Activate & Verify in Terminal
- **Windows (PowerShell):** `.\activate-ca-agents.bat`
- **macOS / Linux:** `./activate-ca-agents`
- **Verify tests & docs:**
  ```bash
  python scripts/check_docs.py
  python scripts/manifest.py --check
  node scripts/run-tests.js
  ```

### Step 3 — Run the Full 4-Phase Workflow in AI Chat
Type `/` in your AI chat and confirm all **`20` canonical `*-ca-agent` commands** are visible. Run them in order:

1. **Phase 1 — Architecture & Domain Synthesis:**
   - Run `/plan-ca-agent` — establishes domain vocabulary, HLD/LLD, and updates `docs/plan.md`.
2. **Phase 2 — Stage A Frontend-First Sensory Demo:**
   - Run `/implement-ca-agent` (UI shell + mock state) → `/run-ca-agent` to inspect on **`:3000`** and get visual sign-off before writing backend/DB code.
3. **Phase 3 — Formal Spec Lock & Red-Green-Refactor TDD:**
   - Run `/spec-check-ca-agent` — locks feature specs to `APPROVED` in `docs/features/` with `AC-*` acceptance criteria.
   - Run `/testing-ca-agent` (Red: confirm failing tests) → `/tdd-ca-agent` (Green + Refactor: `AC-*` → `TEST-*`).
4. **Phase 4 — Quality, Security & Release Gate:**
   - Run `/review-ca-agent` → `/verify-ca-agent` → `/security-audit-ca-agent` → `/release-check-ca-agent`.
5. **Mission Control Dashboard (`:4200` / `:4000`):**
   - In chat: `/dashboard-ca-agent`
   - In terminal: `node scripts/run_dashboard.js --install`

---

## 6. Track 3 — `adlc-framework/` (Senior/Advanced / AI Agents & Enterprise)

**Best for:** AI agents, RAG pipelines, MCP servers, LLM fine-tuning, ML/CV systems, Forward Deployed Engineering (FDE), and multi-team enterprise orchestration.

### Step 1 — Copy & Open Your Project
1. Copy **`adlc-framework/`** to your workspace and rename it (e.g., `my-agentic-platform/`).
2. Open **`my-agentic-platform/`** at the root in your AI IDE.

### Step 2 — Activate & Run AI Gates in Terminal
- **Windows (PowerShell):** `.\activate-ca-agents.bat`
- **macOS / Linux:** `./activate-ca-agents`
- **ADLC-Specific Security & Eval Checks:**
  ```bash
  python scripts/check_docs.py
  python scripts/manifest.py --check
  python scripts/ai_security_check.py
  python scripts/run_agent_evals.py
  ```

### Step 3 — Orchestrate All 35 Commands in AI Chat
Type `/` in chat and verify all **`35` commands** appear (`20` canonical + `/team-ecosystem-ca-agent` + `/team-1-ca-agent` through `/team-14-ca-agent`):

1. **Plan & Agent Contracts:** `/plan-ca-agent` — defines `docs/agents/AGENT-###` contracts, tool boundaries, and token/autonomy budgets.
2. **14-Team Orchestration:**
   - Run `/team-ecosystem-ca-agent` for full multi-team orchestration, **or** invoke a specific team directly (`/team-1-ca-agent` .. `/team-14-ca-agent`).
3. **Evals & Red-Team TDD:**
   - Run `/run-ca-agent` (trajectory sandbox) → `/tdd-ca-agent` (Golden, Trajectory, and Rubric evals).
4. **AI Security & Release:**
   - Run `/security-audit-ca-agent` (OWASP LLM/Agentic Top-10 via `ai_security_check.py`) → `/release-check-ca-agent` → `/handoff-ca-agent`.
5. **Mission Control Dashboard (`:4300` / `:4100`):**
   - In chat: `/dashboard-ca-agent`
   - In terminal: `node scripts/run_dashboard.js --install --topic "ADLC Multi-Agent"`

---

## 7. Track 4 — `ca-skills-guide/` (Drop-In for Any Existing or New Project)

**Best for:** Adding `Agentic-SDD-Vibe` to **any existing repository** (Next.js, FastAPI, Django, Go, Rust, Flutter, Monorepo, etc.) without changing your existing folder structure or overwriting your docs.

### Step 1 — Copy One Folder Into Your Repo
Copy **`ca-skills-guide/`** into your target repository at the universal path:
```text
<your-repo>/.agents/skills/ca-skills-guide/
```
*(Alternatively, you can place it in `.claude/skills/ca-skills-guide/`, `.codex/skills/ca-skills-guide/`, or `<your-repo>/ca-skills-guide/`.)*

### Step 2 — Preview Safely With `--dry-run` (Zero Files Touched)
Open a terminal at **`<your-repo>` root** and run:
```powershell
# Windows (use py -3 if python is not on PATH)
python .agents/skills/ca-skills-guide/scripts/activate.py --mode auto --dry-run
```
```bash
# macOS / Linux
python3 .agents/skills/ca-skills-guide/scripts/activate.py --mode auto --dry-run
```

### Step 3 — Activate (Auto-Detect or Explicit Mode)
```powershell
# Option A: Auto-detect mode (inspects package.json, pyproject.toml, go.mod, etc.)
python .agents/skills/ca-skills-guide/scripts/activate.py --mode auto

# Option B: Force a specific mode and sync all 6 supported IDEs
python .agents/skills/ca-skills-guide/scripts/activate.py --mode sdlc --ides all
```
- Valid `--mode` values: `auto`, `vibe`, `sdlc`, `adlc`.
- Valid `--ides` values: `auto`, `all`, `none`, or comma-separated (`antigravity,claude,cursor,windsurf,codex,copilot`).

**What `activate.py` creates safely:**
- `.sdd-vibe.json` (records active mode, command count, and skill count).
- `logs/.gitkeep` + appends `logs/*.log` to `.gitignore`.
- `AGENTS.md`, `docs/plan.md`, and (for `sdlc`/`adlc`) `docs/spec.md` + `docs/features/FEAT-001-example.md` — **only if they don't already exist** (pass `--force` only if you want to overwrite).
- Mode-matched `*-ca-agent` commands and skills synced into your IDE folders.

### Step 4 — Verify Zero-Error Health (`doctor.py` + Unit Tests)
```bash
# Check workspace & skill integrity (strict mode exits 1 on any warning)
python .agents/skills/ca-skills-guide/scripts/doctor.py --strict

# Run self-contained unit tests (uses isolated temp dir; touches nothing in your repo)
python -m unittest discover -s .agents/skills/ca-skills-guide/tests -v
```

### Step 5 — Upgrade Smoothly Anytime (`Vibe → SDLC → ADLC`)
When a prototype grows into a production app, upgrade in place without losing code or docs:
```bash
python .agents/skills/ca-skills-guide/scripts/activate.py --mode sdlc --ides all
# Later, if adding AI agents / RAG / MCP:
python .agents/skills/ca-skills-guide/scripts/activate.py --mode adlc --ides all
```

### Step 6 — Re-Sync IDEs Anytime Without Touching Docs
If a teammate opens your repo in a different AI IDE:
```bash
python .agents/skills/ca-skills-guide/scripts/sync_ide.py --ides all
```

---

## 8. Side-by-Side Cheat Sheet: Terminal vs. AI Chat

| What You Want to Do | Run in **Terminal** | Run in **AI IDE Chat** |
| :--- | :--- | :--- |
| **Activate Framework** | `.\activate-ca-agents.bat` *(Win)* / `./activate-ca-agents` *(Mac/Linux)* | `activate ca agents` or `/activate-ca-agent` |
| **Activate `ca-skills-guide`** | `python .agents/skills/ca-skills-guide/scripts/activate.py --mode auto` | Ask agent to run `ca-skills-guide` activation |
| **Health & Link Check** | `python .agents/skills/ca-skills-guide/scripts/doctor.py --strict` | `/spec-check-ca-agent` |
| **Doc & Manifest Check** | `python scripts/check_docs.py` & `python scripts/manifest.py --check` | `/verify-ca-agent` |
| **Plan Architecture** | *(Done in Chat)* | `/plan-ca-agent` |
| **Run App / Stage A Demo** | Your stack command (e.g. `npm run dev`) | `/run-ca-agent` |
| **Run TDD & Tests** | `node scripts/run-tests.js` *(or `pytest`, `npm test`)* | `/testing-ca-agent` → `/tdd-ca-agent` |
| **Start Dashboard** | `node scripts/run_dashboard.js --install` | `/dashboard-ca-agent` |
| **AI Security & Evals (ADLC)** | `python scripts/ai_security_check.py` & `python scripts/run_agent_evals.py` | `/security-audit-ca-agent` |
| **View Error / Git Logs** | Check `logs/error.log` or `git log` | `/errorlogs-ca-agent` · `/gitlogs-ca-agent` |

---

## 9. Zero-Error Troubleshooting & Prevention Playbook

| Symptom / Issue | Exact Cause | Zero-Error Fix |
| :--- | :--- | :--- |
| **`python` is not recognized** *(Windows)* | Python is installed via the Windows Launcher (`py`), not on `PATH` as `python`. | Use `py -3` instead of `python` (e.g., `py -3 .agents/skills/ca-skills-guide/scripts/activate.py --mode auto`). |
| **`activate-ca-agents.bat` fails in PowerShell** | Missing `.\` prefix in PowerShell. | Always run `.\activate-ca-agents.bat` (with dot-backslash) in PowerShell. |
| **Permission denied on `./activate-ca-agents`** *(macOS/Linux)* | Execute bit not set after ZIP download. | Run `chmod +x activate-ca-agents` once, then `./activate-ca-agents`. |
| **Slash commands (`/*-ca-agent`) don't appear in IDE chat** | IDE adapters weren't synced for your specific IDE, or IDE needs a reload. | Run `python scripts/init_project.py --ides all` (or `sync_ide.py --ides all`), then reload/reopen the IDE window. |
| **Existing `AGENTS.md` or `docs/` wasn't updated** | Intentional brownfield protection—never overwrites your files. | Expected behavior! Review `templates/` manually, or pass `--force` only if you want to overwrite starter files. |
| **Port `:4200` / `:4300` / `:4400` already in use** | Another dashboard instance is already running. | Stop the previous terminal process (`Ctrl+C`) before launching a different framework's dashboard. |
| **Unsure which mode is active in `ca-skills-guide`** | Need to inspect current state. | Open `.sdd-vibe.json` in your repo root or run `python .agents/skills/ca-skills-guide/scripts/doctor.py`. |

---

> **Need Deeper Reference?**
> - Portable Skill Suite Docs: [`ca-skills-guide/README.md`](ca-skills-guide/README.md) · [`ca-skills-guide/references/universal-project-setup.md`](ca-skills-guide/references/universal-project-setup.md)
> - Framework READMEs: [`vibe-code-framework/README.md`](vibe-code-framework/README.md) · [`sdlc-framework/README.md`](sdlc-framework/README.md) · [`adlc-framework/README.md`](adlc-framework/README.md)
> - Mission Control Dashboard: [`sdlc-framework/guides/`](sdlc-framework/guides/) · [`adlc-framework/guides/`](adlc-framework/guides/)
