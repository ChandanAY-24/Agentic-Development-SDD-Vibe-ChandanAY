# System Design Blueprint

> **Project / Feature:** `<FEAT-### or System Name>`  
> **Owner:** `<name>`  
> **MNC Gate Verdict:** `<Approved / ADR-####>`

## 1. Workload Profile & SLOs
- **Target RPS (Avg / Peak):** `<e.g., 200 / 2,000 RPS>`
- **Read : Write Ratio:** `<e.g., 90:10>`
- **Latency Budget (P95 / P99):** `<e.g., 150ms / 400ms>`
- **Consistency Model:** `<ACID / BASE / Read-Your-Own-Writes>`
- **Availability & Recovery (RTO / RPO):** `<e.g., 99.95% · RTO < 15m · RPO < 1m>`

## 2. Service Topology & MNC Justification
- **Chosen Topology:** `<Monolith | Modular Monolith (Default) | Microservices>`
- **MNC 3-Question Justification:**
  1. *Necessity:* `<requirement driving choice>`
  2. *Justification:* `<measurable bottleneck or isolation need>`
  3. *Simpler Alternative Rejected:* `<why simpler option is insufficient>`
- **Saga / Distributed Workflow (if Microservices):** `<Choreography | Orchestration | N/A>`

## 3. Edge, API Gateway, Load Balancing & Rate Limiting
- **CDN:** `<Anycast / Origin Shield / Cache-Control / Surrogate-Key purge>`
- **API Gateway:** `<TLS, AuthN/AuthZ, BFF, Canary, Edge Circuit Breaker>`
- **Load Balancer:** `<L4 vs L7 · Algorithm: Round-Robin / Least-Conn / EWMA / Consistent Hashing>`
- **Rate Limiting:** `<Algorithm: Token Bucket / Leaky Bucket / Sliding Window · Scope: IP / User / Tenant · 429 headers>`

## 4. Scaling & Caching
- **Vertical Scaling:** `<RDBMS / Cache vertical bounds>`
- **Horizontal Scaling:** `<Stateless replicas, auto-scale triggers, distributed locks/leases>`
- **Caching Layers:** `<L1 In-Process + L2 Redis: Cache-Aside / Read-Through / Write-Through / Write-Behind>`
- **Stampede & Hot-Key Guard:** `<singleflight / XFetch / L1 micro-cache / explicit TTLs>`
- **Consistent Hashing (if sharded cache/pool):** `<vnodes count + bounded load>`

## 5. Persistence: Replication, Partitioning & Sharding
- **Replication:** `<Primary-Replica (sync/semi-sync/async) | Multi-Leader | Leaderless W+R>N>`
- **Replication Lag Mitigation:** `<read-your-own-writes / LSN watermark>`
- **Intra-DB Partitioning:** `<Range / List / Hash / Composite + retention TTL>`
- **Cross-Node Sharding (if justified):** `<Hash / Consistent-Hash / Range / Directory · Shard Key>`

## 6. Messaging, Event-Driven Architecture & Resilience
- **Message Queue & EDA:** `<Kafka/RabbitMQ/SQS/Redis Streams · At-least-once + Inbox · Outbox · DLQ · Schema Registry>`
- **Circuit Breakers & Bulkheads:** `<Closed/Open/Half-Open thresholds, bulkhead pools, adaptive concurrency>`
- **Fault Tolerance:** `<Timeouts, jittered exponential backoff + retry budget, Idempotency-Key, load shedding, Multi-AZ>`
