---
name: system-design-architect
description: "Design and audit distributed systems across all 17 architecture & resilience pillars (caching, load balancing, scaling, CDN, rate limiting, API gateway, monolith/microservices, message queues, EDA, replication, sharding, partitioning, consistent hashing, circuit breakers, fault tolerance) gated by Minimum Necessary Complexity (MNC)."
---

# Skill: `system-design-architect`

**Purpose:** Provide a deterministic, MNC-gated workflow for designing, implementing, and auditing scalable, fault-tolerant architectures across `docs/system-architecture.md` and application modules.

## Trigger

- **MUST** invoke during `/system-design-ca-agent` (and ADLC `/team-2-ca-agent`, `/team-9-ca-agent`) when designing system topology, data persistence, caching, traffic management, async messaging, or resilience boundaries.
- **Pre-Flight Diagram Skill Check:** Run `python scripts/external_skills.py check --surface architecture,diagram` to verify `diagram-design` (`cathrynlavery/diagram-design`) is available; ask developer permission before installing if missing.
- **SHOULD** invoke during `/implement-ca-agent` and `/review-ca-agent` when modifying API gateways, rate limiters, caches, queues, DB sharding/partitioning, replication, or circuit breakers.

## Inputs

- `AGENTS.md`, `docs/system-architecture.md`, `docs/minimum-necessary-complexity.md`, `docs/tech-stacks.md`, and `docs/adrs/`.

## Workflow (17-Pillar MNC-Gated Design)

1. **Workload & SLO Profiling:**
   - Capture target RPS (average & peak), read:write ratio, P95/P99 latency budget, data growth/retention, and CAP/consistency requirements (ACID vs BASE).
2. **MNC 3-Question Gate (`docs/minimum-necessary-complexity.md`):**
   - Before introducing Microservices, Sharding, Multi-Leader Replication, or Event Sourcing, verify: *(1) Necessity*, *(2) Justification*, *(3) Complexity* (no simpler alternative). Default to **Modular Monolith + Single Primary DB + Vertical Scaling** when sufficient.
3. **Select & Specify Across the 17 Pillars:**
   - **Service Topology (Monolith vs Modular Monolith vs Microservices):** Enforce Bounded Context module isolation; use database-per-service + Saga (Choreography/Orchestration) only for Microservices.
   - **API Gateway & Rate Limiting:** Thin L7 gateway (TLS, AuthN/AuthZ, BFF, canary); distributed Redis Lua Token Bucket / Sliding Window rate limiting returning `429` + `Retry-After` + `X-RateLimit-*`.
   - **Load Balancing & Consistent Hashing:** L4 (IPVS/Maglev) vs L7 (Envoy/ALB) with health checks & connection draining; Round-Robin / Least-Connections / EWMA; **Consistent Hashing** with Virtual Nodes (vnodes) + bounded-load protection for sharded caches/stateful pools.
   - **Vertical vs Horizontal Scaling:** Vertical (VPA, NUMA/IOPS) for single-node ACID RDBMS; Horizontal (stateless replicas, auto-scaling on CPU/P95/queue depth, distributed locks/leader election) for compute & workers.
   - **CDN & Multi-Layer Caching:** Anycast Edge CDN + Origin Shield + `stale-while-revalidate` + Surrogate-Key purge; Redis L2 (`Cache-Aside`, `Read-Through`, `Write-Through`, `Write-Behind`) with explicit TTLs, eviction policy, **singleflight / XFetch stampede protection**, and L1 micro-caching for hot keys.
   - **Replication, Partitioning & Database Sharding:** Primary-Replica (sync/semi-sync/async + read-your-own-writes), Multi-Leader (CRDT/LWW), or Leaderless quorum (`W+R>N`); **Intra-DB Partitioning** (Range/List/Hash) before **Cross-Node Sharding** (Hash/Consistent-Hash/Range/Directory with high-cardinality shard key).
   - **Message Queues & Event-Driven Architecture (EDA):** At-least-once + idempotent Inbox consumers, partition-key ordering, backpressure, **DLQ**, **Transactional Outbox**, Domain vs Integration Events vs ECST, CQRS projections, and Schema Registry.
   - **Circuit Breakers & Fault Tolerance:** `Closed -> Open -> Half-Open` state machine, bulkheads, adaptive concurrency, connect+read timeouts, **jittered exponential backoff + retry budgets**, **Idempotency-Key**, Multi-AZ/region redundancy (RTO/RPO), load shedding, and graceful degradation.
4. **Record Blueprint, Diagrams & ADRs:**
   - **Visualization Priority (`docs/system-architecture.md` + `docs/diagrams/`):**
     - **1st Preference — Self-Contained SVG Diagrams:** Use `diagram-design` (`cathrynlavery/diagram-design`) to produce clean, editorial HTML+SVG diagrams (`docs/diagrams/*.svg`) with zero shadows and zero overlapping labels.
     - **When Required — 3D / Isometric Diagrams:** Use 3D / axonometric diagrams (`docs/diagrams/3d-*.svg`) for multi-layer cloud, network, or distributed infrastructure views.
     - **Mermaid Diagrams (Strict Non-Overlapping Rules):** When Mermaid is used, enforce bounded `subgraph` blocks, consistent direction (`TB` or `LR`), concise node labels, and clean edge grouping to prevent overlapping.
   - Document decisions using `.agents/templates/SYSTEM-DESIGN-BLUEPRINT.md`, update `docs/system-architecture.md`, and create `ADR-####` in `docs/adrs/` for material shifts.

## Restrictions

- **MUST NOT** recommend Microservices, Sharding, or Multi-Region Active-Active without documented SLO/scale justification passing the MNC 3-Question Rule.
- **MUST NOT** approve network calls without explicit timeouts, or mutating endpoints without idempotency handling.
