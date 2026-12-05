# Project Dashboard — Pure Read-Only Live Project & Token Telemetry Tracker

<!-- SDD-VIBE-3D-DIAGRAM -->
![In-IDE Project-Manager-Dashboard Architecture](../docs/diagrams/flow-mission-control-dashboard.svg)

A local-first, full-stack **Pure Read-Only Live Project Tracker & Dual-Budget Token Telemetry Dashboard** (`Universal Project -> project-dashboard` only, never vice versa) shared across `SDD-Vibe-Framework/project-dashboard` and `Agentic-Development-Framework/project-dashboard`.

## Features

- **6-Route Pure Read-Only Tracker Architecture** (Frosted Glass + Lime Accent, Solo Developer Mode):
  - `/home` — **Command Center**: Live sync banner, **Day at a glance** progress ring, **4 Task Status KPI cards** (`To Do`, `In-Progress`, `Review`, `Complete`), specs/commands readiness, weekly hours, Dual-Budget Token Telemetry pulse, active project progress, and today's agenda.
  - `/projects` — **Board · Projects**: Read-only Kanban Board, Tasks List, Timeline, and **ADLC / SDD Specs & Gate** view with auto-run **Read-Only Quality Gate** (`check_docs.py`, `manifest.py --check`, plus `check_aeo.py` & `ai_security_check.py` in ADLC), **Auto-Detected Slash Commands & Skill Resolver**, read-only **Tracked Workspace Inbox**, ADRs, approvals, and error/risk trackers.
  - `/team` — **Agent Team (ADLC) / Dev Team (SDLC)**: Read-only Solo Mode AI Agent & squad tracker with workload schedule and activity history.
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
├── frontend/          # React + Vite + TypeScript + Tailwind CSS (default :4200)
├── backend/           # Node.js + Fastify + Pluggable DB (SQLite | PostgreSQL, default :4000)
├── docs/
│   ├── architecture/  # HLD, LLD, DFD, Use Cases, Workflow, UML, Control Flow, Coupling & Cohesion
│   └── features/      # Living SDD feature specifications
├── logs/              # Sanitized runtime dev/server/test/error logs
├── GEMINI.md          # Project memory & operational governance
├── LICENSE            # MIT License
└── README.md
```

## Quick Start (Local Machine)

Both `SDD-Vibe-Framework` and `Agentic-Development-Framework` use the same default ports (`:4200` frontend / `:4000` backend) since one framework is run at a time, keeping `:3000` free for your application demo. See **[RUN_GUIDE.md](RUN_GUIDE.md)** for full details.

### 1. One-Command Launch (Recommended)
```bash
# From SDD-Vibe-Framework/ or Agentic-Development-Framework/
node scripts/run_dashboard.js --install
```

### 2. Manual Backend (`http://localhost:4000`) & Frontend (`http://localhost:4200`)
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
