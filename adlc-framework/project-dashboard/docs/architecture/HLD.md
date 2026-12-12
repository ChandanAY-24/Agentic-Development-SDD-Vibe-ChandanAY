# High-Level Design (HLD) — `project-dashboard`

<!-- SDD-VIBE-3D-DIAGRAM -->
![In-IDE Project-Manager-Dashboard Architecture](../../../docs/diagrams/flow-mission-control-dashboard.svg)

## 1. System Overview

`project-dashboard` is a local-first, single-developer and hybrid-team **Pure Read-Only Universal Project & Token Telemetry Workspace**. It unifies software and agentic project update tracking (repositories, branches, spec lifecycle, Kanban tasks, dev syncs, milestones) with **ADLC / SDD-Vibe Dual-Budget Token Telemetry** (`Lean-Burn`, `Standard`, and `Full-Potential` model tiers).

## 2. System Context & Container Architecture

```mermaid
flowchart TB
    Dev["Developer / AI Coding Agent"] -->|"HTTP :4300 (Browser)"| FE["Frontend SPA (React + Vite + Tailwind)"]
    Dev -->|"POST /api/v1/telemetry/events"| BE["Backend API (Node.js + Fastify :4100)"]
    FE -->|"REST JSON /api/v1/*"| BE

    subgraph Persistence["Pluggable Persistence Layer (DbAdapter)"]
        SQLite[("SQLite (Default Local File)")]
        Postgres[("PostgreSQL (Optional via DATABASE_URL)")]
    end

    BE -->|"DB_PROVIDER=sqlite"| SQLite
    BE -->|"DB_PROVIDER=postgres"| Postgres
    BE -->|"Sanitized Structured Logs"| Logs["logs/*.log"]
```

## 3. Architectural Layers

| Layer | Responsibility | Technology |
| :--- | :--- | :--- |
| **Presentation** | 6-route (+ `/signin`) Frosted Glass + Lime Accent SPA (Light/Dark + 5 Palettes), `Cmd+K` Finder, Topbar Studio Chat, Kanban + Gantt Timeline, Undo Toast | React 18, TypeScript, Vite, Tailwind CSS |
| **Appearance & Theme** | Live CSS variable engine (Light/Dark, 5 palettes, custom colours, glass/solid, roundness, density, calmer motion) | TypeScript + CSS Custom Properties (`tokens.css`) |
| **API Gateway / Transport** | Schema validation, CORS, route handlers (`/api/v1/*`), request logging | Fastify (Node.js >= 18) |
| **Domain Services** | Token cost calculation (`input`, `output`, `cached`), Dual-Budget tier classification, project update aggregation | TypeScript pure service modules |
| **Persistence Adapter** | Unified `DbAdapter` interface abstracting SQL dialects, transactions, and migrations | `node:sqlite` (default) or `pg` |

## 4. Non-Functional Requirements

- **Local-First Zero-Config:** Runs out-of-the-box with SQLite without external cloud dependencies.
- **Database Portability:** Developers can switch to PostgreSQL by setting `DB_PROVIDER=postgres` and `DATABASE_URL`.
- **Observability:** All server, dev, error, and test events write sanitized logs to `project-dashboard/logs/`.