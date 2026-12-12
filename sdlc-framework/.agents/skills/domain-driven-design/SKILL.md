---
name: domain-driven-design
description: "Apply granular Strategic & Tactical Domain-Driven Development (DDD): Subdomains, Event Storming, Ubiquitous Language, Bounded Contexts, Context Maps (ACL/OHS/PL), Entities, Value Objects, Aggregates, Domain Events, Repositories, and Modular Monolith / Microservice boundary alignment."
---

# Skill: `domain-driven-design`

**Purpose:** Ensure domain models, specs, module boundaries, and persistence layers reflect real business invariants using granular Strategic and Tactical DDD—without unnecessary boilerplate.

## Trigger

- **MUST** invoke during `/plan-ca-agent` (and ADLC `/team-2-ca-agent`) before decomposing `docs/features/` or `src/modules/`.
- **SHOULD** invoke during `/implement-ca-agent`, `/review-ca-agent`, and `/spec-check-ca-agent` when creating or modifying domain entities, aggregates, value objects, domain events, or cross-context integrations.

## Inputs

- `AGENTS.md`, `docs/domains/README.md`, `docs/product.md`, `docs/system-architecture.md`, and `docs/minimum-necessary-complexity.md`.

## Workflow

1. **Strategic DDD (Discovery & Boundaries):**
   - **Classify Subdomains:** Separate **Core** (high rigor, rich domain model, deep TDD) from **Supporting** (clean/simple) and **Generic** (reuse libraries/SaaS).
   - **Lightweight Event Storming:** Trace `Domain Event (past tense)` -> `Command (intent)` -> `Aggregate (invariant owner)` -> `Policy (reactive rule)` -> `Read Model (projection)`.
   - **Ubiquitous Language:** Lock canonical business terms in `docs/domains/<context>.md` (from `.agents/templates/BOUNDED-CONTEXT-TEMPLATE.md`) so PRD, specs, APIs, DB schemas, and tests use identical terminology.
   - **Bounded Contexts & Context Map:** Define explicit context boundaries (zero shared mutable DB tables) and integration contracts (**ACL**, **OHS + Published Language**, **Customer-Supplier**, **Conformist**, **Shared Kernel**, or **Separate Ways**).
2. **Tactical DDD (Code-Level Modeling — MNC-Gated):**
   - **Value Objects:** Model domain primitives (`Money`, `Email`, `DateRange`) as immutable, self-validating types with structural equality.
   - **Entities & Aggregate Roots:** Enforce invariants inside Aggregate Roots; reference other Aggregates **by ID only**; enforce **1 Aggregate per ACID transaction** and propagate cross-aggregate effects via **Domain Events + Outbox**.
   - **Services, Repositories & Specifications:** Keep Application Services thin (orchestration, transactions, auth, DTOs); place multi-entity stateless logic in Domain Services; define Repository interfaces in Domain and implement in Infrastructure; use Specifications for reusable business predicates.
   - **Anti-Corruption Layer (ACL):** Translate external/upstream payloads at the boundary so external schemas never leak into Core Domain types.
3. **Architecture Alignment:**
   - Map each Bounded Context 1-to-1 to a Modular Monolith module (`src/modules/<context>/`) or, when justified by MNC, an independent Microservice / DB shard boundary.

## Restrictions

- **MUST NOT** allow cross-context direct database joins or shared mutable tables.
- **MUST NOT** modify multiple Aggregates in a single synchronous ACID transaction unless an explicit ADR documents the trade-off.
- **MUST NOT** force heavy Tactical DDD boilerplate onto simple CRUD/Generic subdomains (apply MNC).
