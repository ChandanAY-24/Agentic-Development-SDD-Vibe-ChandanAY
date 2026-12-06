# `ca-skills-guide` — Unified Tri-Framework Skill Suite

**One portable folder. Three complete engineering modes (`Vibe` · `SDLC` · `ADLC`). Zero external dependencies. Works in any repository.**

Copy-paste or download `ca-skills-guide/` into any codebase (Node, Python, Go, Rust, Java, Flutter, monorepo, or empty folder) and activate it in under 60 seconds with **0 errors**.

---

## Step-by-Step Run & Activation Guide

### Step 1 — Copy-Paste or Download `ca-skills-guide/`

Place the `ca-skills-guide/` folder into your target repository. Choose whichever location fits your workflow:

| Placement | Best For | Path in Your Repo |
| :--- | :--- | :--- |
| **Universal (Recommended)** | Antigravity, multi-IDE teams, cross-tool portability | `<your-repo>/.agents/skills/ca-skills-guide/` |
| **Claude Code** | Claude Code-first repositories | `<your-repo>/.claude/skills/ca-skills-guide/` |
| **Repo Root** | Quick standalone drop-in before syncing | `<your-repo>/ca-skills-guide/` |

> **Prerequisite:** Python `3.9+` (`python` or `python3` or `py -3` on Windows). Zero `pip` or `npm` packages required.

---

### Step 2 — Choose Your Framework Scope (`vibe` | `sdlc` | `adlc` | `auto`)

| Mode | Target Developer & Project | Workflow Scope | `*-ca-agent` Commands | Production Ready? |
| :--- | :--- | :--- | :--- | :--- |
| **`vibe`** | Non-coders, rapid prototypes, UI demos | Stage A Frontend-First Sensory Demo (`PROTOTYPE` → `DRAFT`, `:3000`) | `9` optional | ⚠️ **No** (demos & learning only) |
| **`sdlc`** | Junior–Senior devs, Web/SaaS/APIs/DBs | 1-in-2 Workflow: Architecture → UI Demo → `APPROVED` Spec Lock → Red-Green-Refactor TDD → SAST & Release | `17` mandatory | ✅ **Yes** (great for production) |
| **`adlc`** | Senior/Advanced devs, AI Agents, RAG, MCP, ML/CV, Enterprise | 4-Phase ADLC + 14-Team Ecosystem + Golden/Trajectory/Red-Team Evals + FDE + AI Security | `32` mandatory (`17` + `15` team) | 🏆 **Best** (enterprise & AI-native) |
| **`auto`** | Any repo — let `activate.py` inspect signals | Detects AI/ML/agent signals → `adlc`; backend/tests → `sdlc`; UI-only → `vibe` (defaults to `sdlc`) | Auto-matched | Matches detected scope |

See [references/tri-framework-matrix.md](references/tri-framework-matrix.md) for the full comparison.

---

### Step 3 — Run One-Command Activation (`activate.py`)

Open a terminal at your **repository root** and run:

**Windows (PowerShell):**
```powershell
# Auto-detect the best framework mode and wire detected IDEs
python .agents/skills/ca-skills-guide/scripts/activate.py --mode auto

# Or choose an explicit mode and sync all IDEs
python .agents/skills/ca-skills-guide/scripts/activate.py --mode sdlc --ides all
```

**macOS / Linux (bash/zsh):**
```bash
python3 .agents/skills/ca-skills-guide/scripts/activate.py --mode auto
```

**Preview without writing anything (`--dry-run`):**
```bash
python .agents/skills/ca-skills-guide/scripts/activate.py --mode sdlc --dry-run
```

**What `activate.py` safely creates (never overwrites existing user files unless `--force`):**
- `.sdd-vibe.json` — lightweight state file recording active `mode` (`vibe` / `sdlc` / `adlc`), command count, and skill count
- `logs/.gitkeep` + appends `logs/*.log` to `.gitignore`
- `AGENTS.md` — mode-specific governance rules (if missing)
- `docs/plan.md` — living project plan (if missing)
- `docs/spec.md` & `docs/features/FEAT-001-example.md` — created for `sdlc` and `adlc` modes (if missing)
- `.agents/templates/` & `.agents/hooks.json` — full framework templates (`DEVELOPER-INTENT-BRIEF.md`, `AGENT-SPEC-TEMPLATE.md`, `JIT-PROMPT-BUILDER.md`, etc.) & hook configuration
- Full mode-matched `*-ca-agent.md` commands (`9` / `17` / `32`) & real skills (`13` / `20` / `24`) synced to selected IDEs via `sync_ide.py`

---

### Step 4 — Sync IDE Slash Commands (`sync_ide.py`)

`activate.py` runs `sync_ide.py` automatically, or you can run it standalone anytime:

```bash
# Sync all supported IDEs
python .agents/skills/ca-skills-guide/scripts/sync_ide.py --ides all

# Sync specific IDEs only
python .agents/skills/ca-skills-guide/scripts/sync_ide.py --ides antigravity,claude,cursor
```

Supported IDE targets:
- **Antigravity:** `.agents/skills/ca-skills-guide/` + `.agents/workflows/*-ca-agent.md`
- **Claude Code:** `.claude/skills/ca-skills-guide/` + `.claude/commands/*-ca-agent.md`
- **Cursor:** `.cursor/commands/*-ca-agent.md`
- **Windsurf:** `.windsurf/workflows/*-ca-agent.md`
- **Codex:** `.codex/skills/ca-skills-guide/`
- **GitHub Copilot:** `.github/prompts/*-ca-agent.prompt.md`

---

### Step 5 — Verify Zero-Error Setup (`doctor.py`)

Run the health check to confirm **0 errors**:

```bash
python .agents/skills/ca-skills-guide/scripts/doctor.py
```

Expected output:
```text
[PASS] SKILL.md frontmatter valid (ca-skills-guide)
[PASS] Internal markdown links resolved (0 broken)
[PASS] No control characters or secret patterns in skill files
[PASS] .sdd-vibe.json valid (mode: sdlc)
[PASS] AGENTS.md present
[PASS] logs/ directory & .gitignore hygiene OK
Result: 0 failures, 0 warnings. Ready!
```

To validate only the skill folder itself before copying or in CI:
```bash
python ca-skills-guide/scripts/doctor.py --self-only
```

---

### Step 6 — Run Your First Workflow Command

Open your AI coding IDE chat and type `/` (or ask the agent to follow `ca-skills-guide`):

- **In `vibe` mode:**
  1. `/plan-ca-agent` — align on UI layout, aesthetic direction, and interactive demo scope.
  2. `/run-ca-agent` — launch Stage A Frontend-First Sensory Demo (`:3000`).
  3. `/review-ca-agent` → `/verify-ca-agent` — sanity-check your prototype.
- **In `sdlc` mode:**
  1. `/plan-ca-agent` — synthesize domain knowledge, HLD/LLD, and `docs/plan.md`.
  2. `/run-ca-agent` — verify Stage A UI demo before backend coding.
  3. `/spec-check-ca-agent` — lock `APPROVED` feature specs in `docs/features/`.
  4. `/tdd-ca-agent` → `/implement-ca-agent` → `/testing-ca-agent` — Red-Green-Refactor TDD.
  5. `/review-ca-agent` → `/security-audit-ca-agent` → `/release-check-ca-agent` — ship gate.
- **In `adlc` mode:**
  1. `/plan-ca-agent` — lock PRD, `AGENT-###` specs, and eval criteria.
  2. `/team-ecosystem-ca-agent` (or `/team-1-ca-agent` .. `/team-14-ca-agent`) — orchestrate specialized teams.
  3. `/tdd-ca-agent` + `/security-audit-ca-agent` + `/release-check-ca-agent` — Golden/Trajectory/Red-Team evals & production release.

---

### Step 7 — Upgrade Path (`Vibe → SDLC → ADLC`) & Troubleshooting

- **Upgrade anytime without losing your code:**
  ```bash
  python .agents/skills/ca-skills-guide/scripts/activate.py --mode sdlc --ides all
  # or upgrade to full ADLC orchestration:
  python .agents/skills/ca-skills-guide/scripts/activate.py --mode adlc --ides all
  ```
- **Windows `python` not found:** Use `py -3 .agents/skills/ca-skills-guide/scripts/activate.py --mode auto`.
- **Placed `ca-skills-guide/` outside `.agents/skills/`:** Pass `--target .` from your repo root so files scaffold at the right root.
- **Existing `AGENTS.md` or `docs/`:** `activate.py` preserves existing files by default. Pass `--force` only if you want to overwrite starter templates.

---

## Reference Library

- [references/tri-framework-matrix.md](references/tri-framework-matrix.md) — Mode comparison, 4 directives, Stage A–D, upgrade path
- [references/vibe-scope.md](references/vibe-scope.md) — Vibe-Coding workflow & guardrails
- [references/sdlc-scope.md](references/sdlc-scope.md) — Full SDLC 1-in-2 workflow & TDD gates
- [references/adlc-scope.md](references/adlc-scope.md) — Full ADLC, 14-Team Ecosystem, Evals & FDE
- [references/commands-and-skills-catalog.md](references/commands-and-skills-catalog.md) — Complete `9` / `17` / `32` command & skill catalog
- [references/universal-project-setup.md](references/universal-project-setup.md) — Applying the suite to Web, API, CLI, Mobile, ML/AI, and Monorepos
