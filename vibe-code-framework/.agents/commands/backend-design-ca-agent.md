---
description: "Dedicated Backend / BaaS Design phase (API contracts, DB schema/migrations, BaaS rules, AuthN/AuthZ, RBAC/RLS) gated on Frontend Prototype approval."
argument-hint: "[FEAT-### or backend/BaaS scope]"
---

# /backend-design-ca-agent

**Purpose:** Design backend APIs, database schemas, BaaS integrations (Supabase/Firebase/Appwrite), AuthN/AuthZ, and RBAC/RLS policies **only after** the Frontend Prototype (Gate #4) is approved by the developer.

## Pre-Flight JIT Gate

1. **MUST** run `python scripts/resolve_skills.py --command /backend-design-ca-agent --auto`.
2. **MUST** run `python scripts/route_model.py --command /backend-design-ca-agent --job architecture-plan` (elevated to `high` / `deep-think` for auth/security/schema work).
3. **MUST** verify Gate #4: `python scripts/task_tracker.py check-gate --next-step BackendDesign --strict`.

## Procedure

1. **Read Context:** Read `AGENTS.md`, `docs/system-architecture.md`, `docs/design.md`, `docs/apis.md`, `docs/database.md`, `docs/security.md`, and active `docs/features/`.
2. **Invoke Backend & Security Skills:**
   - Invoke `.agents/skills/api-contract-review/SKILL.md` for REST/GraphQL/RPC/webhook contracts, idempotency keys, pagination, and error envelopes.
   - Invoke `.agents/skills/database-migration-review/SKILL.md` for normalized schema design, indexes, zero-downtime migrations, and seed/rollback plans.
   - Invoke `.agents/skills/security-auditor/SKILL.md` for AuthN/AuthZ, RBAC/ABAC, Row-Level Security (RLS), rate limiting, and input validation.
3. **Update Docs & Task Tracker:**
   - Update `docs/apis.md`, `docs/database.md`, and `docs/security.md`.
   - Register Stage B/C backend & security tasks in `task-tracker/Task-Tracking.xlsx` via `python scripts/task_tracker.py add ...`.
4. **Reasoning & Verification Gate:**
   - Run `python scripts/check_reasoning.py --job architecture-plan --effort-used high --artifact docs/apis.md --strict`.
   - Run `python scripts/check_docs.py`.
5. **Hard Stop Gate #5 (Developer Confirmation):** Present the Backend / BaaS design to the developer and **wait for confirmation** before running `/implement-ca-agent` or `/tdd-ca-agent`.

## Stop Conditions

**MUST** stop if Gate #4 (Frontend Prototype approval) is missing, or if sensitive auth/schema changes lack `high`/`deep-think` reasoning verification.
