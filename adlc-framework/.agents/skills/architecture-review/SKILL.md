---
name: architecture-review
description: "Review designs against docs/system-architecture.md and accepted ADRs; use when a task changes boundaries, components or dependencies."
---

# Skill: architecture-review

<!-- SDD-VIBE-3D-DIAGRAM -->
![5-Tier System Architecture & Clean Layers 3D](../../../docs/diagrams/3d-system-architecture.svg)

**Purpose:** Validate HLD/LLD designs and code changes against `docs/system-architecture.md` and `docs/adrs/` to preserve Clean Architecture boundaries, modularity, and scalability.

## Trigger

- **MUST** invoke during Phase 1 (`/plan-ca-agent`) and whenever a task introduces new modules, external dependencies, cross-layer imports, or infrastructure changes.

## Inputs

- **MUST** read `AGENTS.md`, `docs/system-architecture.md`, `docs/tech-stacks.md`, and relevant records in `docs/adrs/`.

## Workflow

1. **Clean Architecture & Dependency Direction Audit:**
   - Verify dependencies point inward (Presentation → Application → Domain; Infrastructure implements Domain/Application interfaces). Flag domain logic leaking into controllers or UI.
2. **ADR & Tech Stack Conformance:**
   - Confirm new libraries, datastores, or patterns align with `docs/tech-stacks.md` and accepted `ADR-####` records; require a new ADR for material architectural shifts.
3. **Coupling, Cohesion & DDD Boundary Audit (`domain-driven-design`):**
   - Identify god modules, circular dependencies, cross-context direct table joins, or cross-aggregate synchronous ACID transactions; enforce Bounded Context isolation and ACLs at external boundaries.
4. **17-Pillar Scalability & Resilience Check (`system-design-architect`):**
   - Verify statelessness, API Gateway/rate-limiting, CDN/Redis caching (explicit TTLs + stampede protection), L4/L7 LB + consistent hashing, replication/partitioning/sharding keys, MQ/EDA/Outbox/DLQ, circuit breakers + timeouts + jittered retries + idempotency keys.
5. **Minimum Necessary Complexity (MNC) & 3-Question Rule Check (`docs/minimum-necessary-complexity.md`):**
   - Reject microservices-by-default, multi-agent swarms for single-step tasks, premature caching, redundant abstraction layers, or speculative infrastructure unless justified by *(1) Necessity*, *(2) Justification*, and *(3) Complexity* (no simpler alternative).
6. **Verdict & ADR Action:**
   - Report boundary violations, trade-offs, and required `ADR-####` updates before implementation proceeds.

## Restrictions

- **MUST NOT** approve circular dependencies or direct database access from presentation/UI layers.
- **MUST NOT** introduce unapproved third-party dependencies without updating `docs/dependencies.md` and `docs/tech-stacks.md`.
- **MUST NOT** alter controlled guidelines without recorded approved revision.