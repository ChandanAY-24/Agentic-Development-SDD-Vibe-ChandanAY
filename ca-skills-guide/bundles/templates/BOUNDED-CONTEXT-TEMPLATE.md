# Bounded Context: `<Context Name>`

> **Subdomain Classification:** `<Core | Supporting | Generic>`  
> **Deployment Boundary:** `<Modular Monolith Module | Microservice>`  
> **Owner:** `<Team / Owner>`

## 1. Ubiquitous Language Glossary
| Canonical Term | Definition | Code / Spec / API Symbol |
|---|---|---|
| `<Term>` | `<Exact domain meaning>` | `<Aggregate / VO / Table / Endpoint>` |

## 2. Event Storming Flow
- **Commands:** `<e.g., PlaceOrder>`
- **Aggregates (Invariant Owners):** `<e.g., Order>`
- **Domain Events (Past Tense):** `<e.g., OrderPlaced, OrderCancelled>`
- **Policies (Reactive Rules):** `<e.g., When OrderPlaced -> ReserveInventory>`
- **Read Models (Projections):** `<e.g., OrderSummaryView>`

## 3. Context Map & Integration Contracts
| Related Context | Direction | Pattern (`ACL / OHS+PL / Customer-Supplier / Conformist / Shared Kernel`) | Transport / Schema |
|---|---|---|---|
| `<Upstream/Downstream>` | `<Upstream -> This | This -> Downstream>` | `<Pattern>` | `<Sync REST/gRPC | Async Event>` |

## 4. Tactical DDD Model
- **Aggregate Roots & Invariants:** `<List roots, consistency rules, 1-aggregate-per-tx enforcement>`
- **Entities:** `<Identity-driven entities>`
- **Value Objects:** `<Immutable, self-validating VOs>`
- **Domain Services & Specifications:** `<Stateless domain logic & composable predicates>`
- **Repositories & Outbox:** `<Repository interfaces in Domain layer + Outbox event table>`
