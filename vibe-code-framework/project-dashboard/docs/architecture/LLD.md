# Low-Level Design (LLD) — `project-dashboard`

<!-- SDD-VIBE-3D-DIAGRAM -->
![In-IDE Project-Manager-Dashboard Architecture](../../../docs/diagrams/flow-mission-control-dashboard.svg)

## 1. Entity-Relationship Diagram (ERD)

![Project Dashboard ER Schema (LLD)](../../../docs/diagrams/dash-lld-er.svg)

## 2. REST API Contracts (`/api/v1`)

| Method & Path | Purpose | Response |
| :--- | :--- | :--- |
| `GET /api/v1/health` | Service & active DB adapter health check | `{ ok, dbProvider, timestamp }` |
| `GET /api/v1/projects` | List all projects with latest update & token totals | `Project[]` |
| `POST /api/v1/projects` | Create a new tracked project | `201 Project` |
| `PATCH /api/v1/projects/:id` | Update project status (`active`, `paused`, `completed`), progress, or branch | `200 Project` |
| `POST /api/v1/projects/:id/updates` | Append a developer project update (commit/spec/release) | `201 ProjectUpdate` |
| `GET /api/v1/tasks` | List tasks (filterable by `projectId`, `status`) | `Task[]` |
| `POST /api/v1/tasks` | Create a task | `201 Task` |
| `PATCH /api/v1/tasks/:id` | Update task status (Kanban move), dueDate (Schedule drag), priority, or assignee | `200 Task` |
| `GET /api/v1/meetings` | List meetings (`upcoming` / `past`) | `Meeting[]` |
| `POST /api/v1/meetings` | Schedule a sync or agent review | `201 Meeting` |
| `PATCH /api/v1/meetings/:id` | Toggle meeting action items or update notes | `200 Meeting` |
| `GET /api/v1/team` | List human developers & AI agents with token attribution | `MemberSummary[]` |
| `GET /api/v1/boards` / `POST /api/v1/boards` | List or create team boards (`Core Team`, `Launch Crew`, etc.) | `TeamBoard[]` |
| `GET /api/v1/chat` / `POST /api/v1/chat` | List or append studio chat messages | `ChatMessage[]` |
| `GET /api/v1/telemetry/summary` | Dual-Budget totals (`lean`, `standard`, `full`), model & command breakdown, daily trend | `TelemetrySummary` |
| `POST /api/v1/telemetry/events` | Ingest a token event and compute USD cost from `model_pricing` | `201 TokenEvent` |
| `GET /api/v1/settings` / `PUT /api/v1/settings` | Read/update profile, appearance, budgets, model pricing, and DB preferences | `WorkspaceSettings` |
| `POST /api/v1/settings/test-db` | Verify active SQLite or PostgreSQL connection | `{ ok, provider, latencyMs }` |
| `POST /api/v1/workspace/reset` | Restore default seeded workspace data | `{ ok: true }` |