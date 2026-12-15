# System Architecture & System Design Specification

> **Document class:** Living feature/specification  
> **Framework:** Vibe-Code  
> **Guideline baseline:** 2.0.0  
> **Status:** Template; project-specific instantiation requires review

<!-- SDD-VIBE-3D-DIAGRAM -->
![5-Tier System Architecture & Clean Layers 3D](diagrams/3d-system-architecture.svg)

## Purpose

High-level and low-level system designs, architectural patterns, boundary contracts, scalability, data consistency, reliability, and technical trade-offs.

## Agent read trigger

**MUST** read or consult this file: Prior to module creation, architectural modifications, database schema modeling, API contract definition, or cross-cutting infrastructure changes.

---

## 1. System Design Architecture (HLD & LLD)

### 1.1 High-Level Design (HLD)
The High-Level Design outlines the end-to-end topological boundaries, ingress traffic flows, microservices / modular monolith components, and peripheral infrastructure.

> **Visualization Standard (`/system-design-ca-agent` + `diagram-design`):** `diagrams/3d-system-architecture.svg` is the primary editorial SVG view (1st preference: self-contained SVG; 3D/isometric when required; Mermaid below is a strict non-overlapping text fallback).

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'padding': 16, 'nodeSpacing': 28, 'rankSpacing': 44}}}%%
flowchart TB
    classDef client fill:#0f172a,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc;
    classDef edge fill:#1e1b4b,stroke:#818cf8,stroke-width:1.5px,color:#e0e7ff;
    classDef gw fill:#1e293b,stroke:#94a3b8,stroke-width:1.5px,color:#f8fafc;
    classDef app fill:#082f49,stroke:#0284c7,stroke-width:1.5px,color:#f0f9ff;
    classDef data fill:#022c22,stroke:#10b981,stroke-width:1.5px,color:#d1fae5;
    classDef cache fill:#451a03,stroke:#fbbf24,stroke-width:1.5px,color:#fffbeb;

    subgraph IngressLayer ["🌐 INGRESS & EDGE SECURITY BOUNDARY"]
        direction LR
        subgraph Clients ["CLIENT VIEWPORTS"]
            Browser(["`**🖥️ Web Clients**
SPA & SSR Viewports`"]):::client
            MobileApp(["`**📱 Mobile Clients**
iOS / Android Shells`"]):::client
            ExternalAPI(["`**🏢 B2B Partners**
Third-Party Integrations`"]):::client
        end

        subgraph Edge ["EDGE SECURITY"]
            DNS["`**🌐 Anycast DNS**
Route 53 / Cloudflare`"]:::edge
            WAF["`**🛡️ WAF & Shield**
TLS Term & DDoS Guard`"]:::edge
            CDN["`**⚡ Static CDN**
Edge Compute & Cache`"]:::edge
        end

        subgraph Gateway ["ROUTING GATEWAY"]
            APIGateway["`**🔀 API Gateway**
Reverse Proxy Router`"]:::gw
            AuthFilter["`**🔑 Auth Filter**
JWT & Session Guard`"]:::gw
        end
    end

    subgraph CoreDataLayer ["⚙️ CORE APPLICATION & PERSISTENCE TIERS"]
        direction LR
        subgraph AppTier ["APPLICATION CORE"]
            CoreService["`**⚙️ Core Server**
Modular Monolith`"]:::app
            AsyncWorker["`**🏃 Worker Pool**
Background Jobs`"]:::app
            Telemetry["`**📊 Observability**
OTel & Winston Logs`"]:::app
        end

        subgraph DataTier ["PERSISTENCE & CACHE"]
            PrimaryDB[("`**🗄️ Primary DB**
PostgreSQL ACID`")]:::data
            ReadReplica[("`**📑 Read Nodes**
Query Offloading`")]:::data
            RedisCache[("`**⚡ Redis Store**
Session & Rate Limits`")]:::cache
            MsgQueue[("`**📨 Message Broker**
Kafka / Streams`")]:::cache
            BlobStore[("`**📦 Object Store**
S3 / GCS Buckets`")]:::data
        end
    end

    Clients -->|"DNS"| DNS
    DNS -->|"TLS Term"| WAF
    WAF -->|"Edge Cache"| CDN
    CDN -->|"API Requests"| APIGateway
    APIGateway -->|"Bearer Token"| AuthFilter
    AuthFilter ==>|"Session Scoped"| CoreService

    CoreService -->|"ACID Writes"| PrimaryDB
    PrimaryDB -.->|"Replication"| ReadReplica
    CoreService -->|"Read Queries"| ReadReplica
    CoreService -->|"Cache Check"| RedisCache
    CoreService -->|"Publish"| MsgQueue

    MsgQueue -->|"Process"| AsyncWorker
    AsyncWorker -->|"Batch Sync"| PrimaryDB
    AsyncWorker -->|"Assets"| BlobStore
    CoreService -->|"Uploads"| BlobStore

    CoreService -.->|"Traces"| Telemetry
    AsyncWorker -.->|"Metrics"| Telemetry

    style IngressLayer fill:#0b1120,stroke:#334155,stroke-width:1.5px,color:#e2e8f0
    style CoreDataLayer fill:#0b1120,stroke:#334155,stroke-width:1.5px,color:#e2e8f0
    style Clients fill:#0f172a,stroke:#1e293b,stroke-width:1px,color:#cbd5e1
    style Edge fill:#1e1b4b,stroke:#312e81,stroke-width:1px,color:#e0e7ff
    style Gateway fill:#0f172a,stroke:#1e293b,stroke-width:1px,color:#cbd5e1
    style AppTier fill:#082f49,stroke:#0369a1,stroke-width:1px,color:#e0f2fe
    style DataTier fill:#022c22,stroke:#065f46,stroke-width:1px,color:#d1fae5
```

### 1.2 Low-Level Design (LLD)
The Low-Level Design defines class and module boundaries, interface segregation, state machines, and design patterns:

- **Clean Architecture Layers:**
  1. **Domain Layer:** Pure business entities, value objects, and domain exceptions (zero framework dependencies).
  2. **Application / Use Case Layer:** Orchestration workflows, DTOs, and input boundary interfaces.
  3. **Infrastructure Layer:** Database repositories, external API clients, messaging adapters, and cache implementations.
  4. **Presentation / Interface Layer:** Controllers, API route handlers, GraphQL resolvers, and serializers.

- **Design Patterns Enforced:**
  - **Repository Pattern:** Abstracting storage engines behind deterministic interfaces.
  - **Dependency Injection (DI):** Inverting control to guarantee testability and mockability.
  - **Factory & Strategy Patterns:** Decoupling algorithm variants (e.g. multi-provider payment or auth handlers).
  - **Unit of Work:** Transactional coordination across multiple entity aggregates.

---

## 2. Service Topology: Monolith, Modular Monolith & Microservices

> **MNC Default Rule (`docs/minimum-necessary-complexity.md`):** Always start with a **Modular Monolith** unless independent deployment, heterogeneous scaling, or strict fault/compliance isolation passes the **3-Question Rule** (*Necessity, Justification, Complexity*).

| Topology | When to Use | Boundary & Data Contract | Key Risks & Mitigations |
|---|---|---|---|
| **Monolith (Layered)** | Early Stage A/B MVPs, small teams (1–3 devs), simple domain. | Single process, single DB, in-process calls. | **Risk:** Big ball of mud. **Mitigation:** Enforce inward Clean Architecture imports. |
| **Modular Monolith** *(Default)* | Growing SaaS/APIs, multiple bounded contexts, 1–5 squads. | Strict module-per-Bounded-Context folders; **no cross-module direct table joins**; internal module APIs + in-process/outbox events. | **Risk:** Hidden table coupling. **Mitigation:** Logical DB schemas per module + `domain-driven-design` boundary checks. |
| **Microservices** | Independent release cadence, extreme per-service scale, polyglot compute, strict blast-radius isolation. | Service-per-Bounded-Context; **database-per-service**; sync (gRPC/REST) or async (events); **Saga** (Choreography or Orchestration) for distributed workflows. | **Risk:** Distributed monolith, network latency, partial failures. **Mitigation:** Circuit breakers, idempotency, OTel `traceparent`, contract tests. |

---

## 3. API Gateway, Rate Limiting & Load Balancing

### 3.1 API Gateway
- **Responsibilities:** TLS termination, L7 path/header routing, AuthN/AuthZ (JWT/OAuth2/mTLS), centralized rate limiting, request/response transformation, **Backend-for-Frontend (BFF)** aggregation, canary traffic splitting, and edge circuit breaking.
- **Anti-Pattern Guard:** Never embed core business domain logic inside API Gateway scripts/plugins; keep the gateway thin and stateless.

### 3.2 Rate Limiting
- **Enforcement Scope:** Per client IP, authenticated `user_id`, `tenant_id`, and API key at the API Gateway (backed by distributed Redis atomic Lua scripts or local-cache + Redis sync).
- **Algorithm Selection:**
  - **Token Bucket:** Default for APIs allowing controlled short bursts while enforcing a steady average rate.
  - **Leaky Bucket / Queue:** Smoothing traffic spikes into downstream fixed-capacity workers.
  - **Sliding Window Counter / Log:** Strict quota accuracy without fixed-window boundary burst exploits.
- **Standard Response:** Return `429 Too Many Requests` with `Retry-After`, `X-RateLimit-Limit`, `X-RateLimit-Remaining`, and `X-RateLimit-Reset`.

### 3.3 Load Balancing & Consistent Hashing
- **L4 (Transport — TCP/UDP, IPVS/Maglev):** Ultra-low latency packet/connection forwarding, TLS passthrough, high throughput.
- **L7 (Application — HTTP/gRPC, Envoy/ALB/NGINX):** Content/path/header routing, gRPC HTTP/2 multiplexing, TLS termination, active/passive health checks, and graceful connection draining.
- **Routing Algorithms:** `Round-Robin` / `Weighted Round-Robin` (homogeneous stateless pools), `Least-Connections` / `EWMA` (variable request durations), and **Consistent Hashing** (sharded caches, stateful affinity).
- **Consistent Hashing:** Map nodes and keys onto a hash ring with **Virtual Nodes (vnodes)** (e.g., 100–200 vnodes/node) to guarantee uniform distribution and minimal key movement (`~K/N`) on node add/remove; use **bounded-load consistent hashing** to prevent hot-node overload.

---

## 4. Scaling Strategy: Vertical vs Horizontal

| Dimension | Vertical Scaling (Scale-Up) | Horizontal Scaling (Scale-Out) |
|---|---|---|
| **Mechanism** | Increase CPU, RAM, NVMe IOPS, or network bandwidth on a single node (e.g., VPA). | Add stateless app/worker replicas behind L7 Load Balancers. |
| **Best For** | Primary ACID RDBMS (before sharding), in-memory caches/graphs, early-stage workloads (MNC). | Stateless APIs, async worker pools, read replicas, distributed caches. |
| **Limits & Risks** | Hardware ceiling, NUMA bottlenecks, single point of failure without standby. | Requires **shared-nothing** statelessness, distributed sessions/locks (Redis/etcd), leader election (Raft/Lease) for singletons. |
| **Auto-Scaling Triggers** | Scheduled or VPA recommendations during maintenance windows. | CPU > 70%, Memory > 75%, P95 Latency > 250ms, or Queue Depth > threshold with cooldown windows. |

---

## 5. Edge CDN & Multi-Layer Caching Architecture

### 5.1 Content Delivery Network (CDN)
- **Topology:** Anycast DNS + Edge PoPs + **Origin Shield** (collapses regional cache misses before hitting origin).
- **Headers & Freshness:** `Cache-Control: public, s-maxage=..., stale-while-revalidate=..., stale-if-error=...`; immutable content-hashed static bundles; signed URLs/cookies for private assets.
- **Invalidation:** Versioned asset URLs (preferred) and **Surrogate-Key / Cache-Tag** selective purging.

### 5.2 Multi-Layer Application & Distributed Caching (Redis)
1. **Layer 1 — Browser / Client:** `Cache-Control` + `ETag` / `If-None-Match` conditional requests.
2. **Layer 2 — Edge CDN:** Static assets, public pages, ISR/SSR fragments.
3. **Layer 3 — In-Process L1 + Distributed Redis L2:**
   - **Patterns:** **Cache-Aside** (default: read cache -> DB -> populate), **Read-Through** (loader abstracts DB), **Write-Through** (sync cache + DB write for strong cache freshness), **Write-Behind/Back** (async batched DB flush for write-heavy telemetry — accept durability trade-off).
   - **Cache Stampede / Thundering Herd Prevention:** Use **singleflight** request coalescing, distributed mutex locks on miss, or **probabilistic early expiration (XFetch)** for hot keys.
   - **Hot-Key Mitigation:** Local in-memory L1 micro-cache (1–5s TTL) or key salting/replication across Redis shards.
   - **Hygiene:** Every key **MUST** declare an explicit TTL and eviction policy (`allkeys-lru` or `volatile-ttl`) with memory ceiling alarms.

---

## 6. Data Consistency, Replication, Partitioning & Database Sharding

### 6.1 Consistency & Idempotency
- **Relational Data (RDBMS):** Enforce **ACID** for critical state mutations (`READ COMMITTED` default; `SERIALIZABLE` or optimistic locking `version` column for ledgers/inventory).
- **Distributed State & Analytics (BASE):** Enforce **Eventual Consistency** for read projections, search indices, and activity feeds.
- **Idempotency Keys:** All mutating HTTP requests (`POST / PUT / PATCH`) accept a unique `Idempotency-Key` header stored in Redis with an atomic lock + auto-expiring TTL to prevent duplicate execution.

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant GW as API Gateway
    participant Core as Core Service
    participant Cache as Redis (Idempotency)
    participant DB as Primary DB
    participant MQ as Message Broker

    Client->>GW: POST /api/v1/orders (Idempotency-Key: X)
    GW->>Core: Forward request
    Core->>Cache: Check key "idemp:X"
    alt Key already exists & resolved
        Cache-->>Core: Cached response payload
        Core-->>Client: 200 OK (Idempotent response)
    else Key is new
        Core->>Cache: Acquire distributed lock "lock:X" (TTL: 10s)
        Core->>DB: Execute ACID transaction + Outbox row
        DB-->>Core: Commit successful
        Core->>MQ: Publish OrderCreatedEvent (via Outbox)
        Core->>Cache: Save final response & release lock
        Core-->>Client: 201 Created (Order confirmed)
    end
```

### 6.2 Replication
- **Primary-Replica (Single-Leader):** Writes go to Primary; reads scale across Read Replicas. Choose **synchronous/semi-sync** for zero-data-loss failover vs **async** for low write latency.
- **Replication Lag Mitigation:** Route **read-your-own-writes** (post-mutation user reads) to Primary or use monotonic-read session tokens/LSN watermarks.
- **Multi-Leader & Leaderless:** Use Multi-Leader only for multi-region active-active writes (define conflict resolution: CRDTs or Last-Write-Wins); use Leaderless (Dynamo-style quorum `W + R > N`) for high-availability key-value stores.

### 6.3 Partitioning vs Database Sharding
- **Intra-DB Partitioning (Single Cluster):** Split large tables logically by **Range** (`created_at`), **List** (`region`/`status`), **Hash**, or **Composite** for query partition pruning and instant `DROP PARTITION` archival/TTL.
- **Database Sharding (Horizontal Multi-Node):** Distribute data across independent DB nodes only when single-node write/storage limits are exceeded (MNC gate):
  - **Strategies:** **Hash / Consistent-Hash** (even write distribution, e.g., `hash(tenant_id)`), **Range** (efficient range scans, risk of hot tail), **Directory/Lookup** (flexible placement, lookup service is SPOF unless cached).
  - **Shard Key Rules:** High cardinality, aligned with dominant query predicate (`tenant_id` / `user_id`), avoids cross-shard joins and distributed 2PC transactions (use Saga + Outbox instead).

---

## 7. Asynchronous Processing: Message Queues & Event-Driven Architecture (EDA)

- **Message Queues (Point-to-Point & Pub/Sub):** Decouple slow/spiky work (emails, PDFs, webhooks, ETL) via Kafka, RabbitMQ, SQS, or Redis Streams.
  - **Delivery & Ordering:** Design for **at-least-once** delivery + **idempotent consumers** (Inbox deduplication table) to achieve effectively-once processing; preserve per-entity ordering via **partition keys** (e.g., `order_id`).
  - **Backpressure & DLQ:** Enforce consumer concurrency limits, visibility timeouts, and **Dead-Letter Queues (DLQ)** after bounded exponential retries (e.g., 3–5 attempts) for poison-pill inspection.
  - **Transactional Outbox Pattern:** Write domain events to an `outbox` table inside the same ACID DB transaction as state mutations, then relay reliably to the broker.
- **Event-Driven Architecture (EDA):**
  - Distinguish **Domain Events** (internal to a Bounded Context), **Integration Events** (cross-context contracts), and **Event-Carried State Transfer (ECST)** (reduces synchronous cross-service queries).
  - Use **CQRS** (separate write model from denormalized read projections) when read/write workloads diverge; enforce backward/forward schema compatibility via a **Schema Registry** (Avro/Protobuf/JSON Schema).

---

## 8. Resilience, Circuit Breakers & Fault Tolerance

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: Failures > Threshold (e.g., 50% errors or slow calls in 10s)
    Open --> HalfOpen: Sleep Window expires (e.g., 30s)
    HalfOpen --> Closed: Probe requests succeed (e.g., 3 consecutive)
    HalfOpen --> Open: Any probe request fails
```

- **Circuit Breakers:** Guard all outbound third-party and cross-service calls using sliding-window failure-rate and slow-call-rate thresholds, paired with **Bulkhead Isolation** (bounded thread/connection pools per dependency) and **Adaptive Concurrency Limits**.
- **Timeouts, Retries & Retry Budgets:** Every network call **MUST** have connect + read timeouts. Retry only transient/idempotent failures using **exponential backoff + full jitter** and a **retry budget** (e.g., max 10–20% extra traffic) to prevent retry storms.
- **Fault Tolerance & Graceful Degradation:**
  - **Redundancy:** Multi-AZ active-active compute and Multi-AZ DB failover with explicit **RTO** (Recovery Time Objective) and **RPO** (Recovery Point Objective) targets.
  - **Load Shedding & Fallbacks:** Shed non-critical traffic under saturation (priority queues) and degrade gracefully to stale-cached or default responses when peripheral dependencies fail.
  - **Zero-Trust Security:** Mutual TLS (mTLS) for inter-service calls, scoped JWT validation, strict CORS whitelist, and parameterized SQL queries exclusively.

---

## 9. Repository Structure & Boundary Contracts

```text
[project-root]/
├── docs/                     # Specifications, architecture, PRD, domains/ & guidelines
├── playbooks/                # Step-by-step operational workflows
├── logs/                     # Mandatory development logs (*.log)
├── .agents/                  # Autonomous commands, skills, and templates
│   ├── commands/             # Custom deterministic slash command contracts
│   └── skills/               # Core repository skills
├── [application-modules]/    # Segregated Bounded Context / Clean Architecture modules
└── tests/                    # Unit, integration, contract, and resilience test suites
```

---

## 10. Normative Enforcement Rules

- **MUST** complete domain knowledge synthesis and system design modeling before Step 5 (First Prompting); if not manually provided, consult the AI agent during planning to formulate system architecture and integrate it into Prompt 1.
- **MUST** follow staged web development (Frontend-First Verification): develop and verify frontend design and features during a demo run before backend persistence.
- **MUST** maintain all development logs inside `logs/` (`logs/*.log`) with credentials sanitized.
- **MUST** document any architectural change via an Architecture Decision Record (ADR) under `docs/adrs/`.
- **MUST** maintain up-to-date visual Mermaid diagrams matching deployed infrastructure.
- **MUST** stop and review if an implementation conflicts with approved boundary contracts or scalability constraints.

## Evidence and change control

- **MUST** record owner, revision/date, relevant approval reference, and traceable evidence in the applicable project instantiation.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision; route feature behavior through approved versioned specs and `docs/CHANGELOG.md`.
- **SHOULD** keep links to canonical artifacts instead of duplicating definitions.

## Vibe-Code enforcement

- **MUST** verify the latest approved feature spec version before changing implementation.
- **MUST** stop if this document conflicts with approved guidelines; pursue a guideline revision rather than an implicit exception.