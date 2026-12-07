# Project Dashboard — Pure Read-Only Live Project & Token Telemetry Tracker

<!-- SDD-VIBE-3D-DIAGRAM -->
![In-IDE Project-Manager-Dashboard Architecture](../docs/diagrams/flow-mission-control-dashboard.svg)

A local-first, full-stack **Pure Read-Only Live Project Tracker & Dual-Budget Token Telemetry Dashboard** (`Universal Project -> project-dashboard` only, never vice versa) shared across `vibe-code-framework/project-dashboard`, `sdlc-framework/project-dashboard`, and `adlc-framework/project-dashboard` with automatic framework track detection (`Vibe-Code`, `SDLC`, `ADLC`).

## Features

- **6-Route Pure Read-Only Tracker Architecture** (Frosted Glass + Lime Accent):
  - `/home` — **Command Center**: Live sync banner, **Day at a glance** progress ring, **4 Task Status KPI cards** (`To Do`, `In-Progress`, `Review`, `Complete`), specs/commands readiness, weekly hours, Dual-Budget Token Telemetry pulse, active project progress, and today's agenda.
  - `/projects` — **Board · Projects**: Read-only Kanban Board, Tasks List, Timeline, and **ADLC / SDD Specs & Gate** view with auto-run **Read-Only Quality Gate** (`check_docs.py`, `manifest.py --check`, plus `check_aeo.py` & `ai_security_check.py` in ADLC), **Auto-Detected Slash Commands & Skill Resolver**, read-only **Tracked Workspace Inbox**, ADRs, approvals, and error/risk trackers.
  - `/team` — **Agent Team (ADLC) / Dev Team (SDLC)**: Read-only AI Agent & squad tracker with workload schedule and activity history.
  - `/analytics` — **Team Analytics**: Project-scoped KPIs, **Productivity** score + rolling baseline chart, **Activity velocity**, and Dual-Budget Token Telemetry Hub (`Lean-Burn`, `Standard`, `Full-Potential` model tiers, input/output/cached tokens, per-command breakdown, CSV export).
  - `/calendar` — **Calendar**: Read-only task & deadline schedule with daily token burn heatmap.
  - `/settings` — **Settings**: Theme, 5 colour palettes, custom accent, typography, glass/solid surface, density, calmer motion, and notification preferences.
- **Topbar Project Chat (Hideable & Expandable Studio Drawer)**:
  - **Universal Project Q&A & Deep History**: Ask natural-language or `/history` / `/search` questions across registered local repositories (`repoPath`), including git commit/pickaxe history, `CHANGELOG.md`, and `docs/decision-log.md`.
  - **Accuracy & Hyperlinks**: Verifies `[VERIFIED: path#Lline]` citations on disk with clickable links (in-app File Preview Modal, remote commit URLs, and dashboard routes) and `@agent` / `@team-1..14` routing.
- **Workspace Scanner & Design/Resource Awareness**:
  - Automatically scans `docs/agents/`, `docs/features/`, `docs/adrs/`, `docs/changes/`, `docs/approvals/`, `docs/design.md`, `docs/design-patterns.md`, `docs/developer-resources.md`, and `.agents/skills/skill-triggers.json`.

## Directory Structure

```text
project-dashboard/
├── frontend/          # React + Vite + TypeScript + Tailwind CSS (Vibe :4400, SDLC :4200, ADLC :4300)
├── backend/           # Node.js + Fastify + Pluggable DB (SQLite | PostgreSQL; Vibe :4002, SDLC :4000, ADLC :4100)
├── docs/
│   ├── architecture/  # HLD, LLD, DFD, Use Cases, Workflow, UML, Control Flow, Coupling & Cohesion
│   └── features/      # Living SDD feature specifications
├── logs/              # Sanitized runtime dev/server/test/error logs
├── GEMINI.md          # Project memory & operational governance
├── LICENSE            # MIT License
└── README.md
```

## Quick Start (Local Machine)

`vibe-code-framework` runs on `:4400` (frontend) / `:4002` (backend), `sdlc-framework` runs on `:4200` (frontend) / `:4000` (backend), and `adlc-framework` runs on `:4300` (frontend) / `:4100` (backend), so all three can run side-by-side without colliding with `:3000`. See **[RUN_GUIDE.md](RUN_GUIDE.md)** for full details.

### 1. One-Command Launch (Recommended)
```bash
# From vibe-code-framework/, sdlc-framework/, or adlc-framework/
node scripts/run_dashboard.js --install
```

### 2. Manual Backend (`:4002` Vibe / `:4000` SDLC / `:4100` ADLC) & Frontend (`:4400` Vibe / `:4200` SDLC / `:4300` ADLC)
```bash
cd backend
cp .env.example .env   # Optional: set DB_PROVIDER=sqlite (default) or postgres + DATABASE_URL
npm install
npm run dev
```

```bash
cd frontend
npm install
npm run dev
```

### 3. Run Tests & Build
```bash
cd backend && npm test
cd ../frontend && npm run build
```

## License

MIT License — see [LICENSE](LICENSE).
