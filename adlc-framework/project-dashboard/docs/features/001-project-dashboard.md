# Feature 001 — Universal Project & Dual-Budget Token Telemetry Dashboard

> **Feature ID:** FEAT-001  
> **Version:** 1.1.0  
> **Status:** APPROVED  
> **Owner:** Project Dashboard Team

<!-- SDD-VIBE-3D-DIAGRAM -->
![In-IDE Project-Manager-Dashboard Architecture](../../../docs/diagrams/flow-mission-control-dashboard.svg)

## Summary
Local-first, full-stack ADLC pure read-only developer command center (`:4300` frontend / `:4100` backend) with live workspace synchronization (`SSE` + file watcher), Kanban/Timeline project management, Agent Team (`14-Team Ecosystem`) scoping, Dual-Budget Token Telemetry (`lean`, `standard`, `full`), ADLC Governance & Spec Viewer (`docs/spec.md`, `docs/agents/`, `docs/adrs/`, `docs/changes/`, `docs/approvals/`, `docs/error-tracker.md`, `docs/risk-register.md`), Skill Resolver (`scripts/resolve_skills.py` across `32 *-ca-agent` commands), and pluggable SQLite/PostgreSQL persistence.

## Acceptance Criteria
1. **Live Workspace Sync**: Automatically scans `docs/`, `docs/agents/`, `docs/features/`, `docs/adrs/`, `docs/changes/`, `docs/approvals/`, `.agents/commands/`, `logs/`, and `.git/`.
2. **Pure Read-Only Tracker & Board Scoping**: Reflects workspace state (`Universal Project -> project-dashboard` only) and supports read-only Team Board scoping, Quality Gate readiness (`check_docs.py`, `manifest.py --check`, `check_aeo.py`, `ai_security_check.py`), and Skill Resolver inspection.
3. **Spec Governance & Safe Doc Viewer**: Allows viewing `docs/` and `logs/` safely via `/api/v1/workspace/doc` (with path-traversal protection).
4. **Dual-Budget Token Telemetry**: Tracks `input`, `output`, `cached` tokens and USD cost per command/model/tier via CLI, HTTP API, or UI.