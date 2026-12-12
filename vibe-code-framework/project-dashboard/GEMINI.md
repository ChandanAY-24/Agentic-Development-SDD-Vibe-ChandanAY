# GEMINI.md — Project Memory & Agent Governance (`project-dashboard`)

> **Scope:** Strictly scoped to `vibe-code-framework/project-dashboard/`. Do not modify parent framework files from this sub-project.

<!-- SDD-VIBE-3D-DIAGRAM -->
![In-IDE Project-Manager-Dashboard Architecture](../docs/diagrams/flow-mission-control-dashboard.svg)

## 1. Domain Concept
`project-dashboard` is a local-first **Universal Developer Project & Token Telemetry Dashboard** designed for developers and AI agent workflows. It tracks:
1. **Universal Project Updates:** Local repositories, active branches, commit/update feeds, spec lifecycle (`PROTOTYPE` → `DRAFT` → `IN REVIEW` → `APPROVED`), Kanban tasks, dev syncs, and release milestones.
2. **Dual-Budget Token Telemetry:** Tracks `input_tokens`, `output_tokens`, `cached_tokens`, and USD cost across three model tiers:
   - **Lean-Burn (`lean`)**: Lite/Fast models for discovery, formatting, log tailing, and routine checks.
   - **Standard (`standard`)**: Balanced models for UI shell & component implementation.
   - **Full-Potential (`full`)**: Pro/High-Reasoning models for `/plan-ca-agent`, HLD/LLD, TDD core logic, and security audits.

## 2. Architecture & Stack
- **`frontend/`**: React 18 + Vite + TypeScript + Tailwind CSS (Frosted Glass + Lime Accent `#A3E635` design system, default port `:4400`).
- **`backend/`**: Node.js + Fastify + TypeScript with a pluggable `DbAdapter` supporting **SQLite** (zero-config local default via `node:sqlite`, default port `:4002`) and **PostgreSQL** (`DB_PROVIDER=postgres` + `DATABASE_URL`).
- **Vibe-Code Integration**: Pure read-only tracker (`Universal Project -> project-dashboard` only) scanning `9 *-ca-agent` commands, flat `docs/features/*.md`, `docs/spec.md`, `scripts/resolve_skills.py`, `scripts/check_docs.py`, and `scripts/manifest.py --check`.
- **`docs/architecture/`**: HLD, LLD, DFD, Use Cases, Workflow, UML, Control Flow, and Coupling & Cohesion.
- **`logs/`**: Sanitized runtime logs (`dev.log`, `server.log`, `test.log`, `error.log`). Never commit `*.log` files; keep `logs/.gitkeep`.

## 3. Operational Rules
1. Maintain strict separation between `frontend/` and `backend/` via typed REST contracts (`/api/v1/*`).
2. Never hardcode secrets or PII in code, seed data, or `logs/*.log`.
3. Every new feature or endpoint must include automated tests (`backend/tests/`) and pass `frontend` TypeScript + Vite production build.