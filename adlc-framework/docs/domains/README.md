# Domain-Specific Engineering Extensions
### Industry Standards, Bounded Contexts & Regulatory Extensions for SDD-TDD

<!-- SDD-VIBE-3D-DIAGRAM -->
![ADLC 1-in-2 Single Workflow 3D Stack](../diagrams/3d-sdd-vibe-pipeline.svg)

<div align="center">

[![Domain Extensions](https://img.shields.io/badge/Architecture-Bounded_Contexts-blue?style=for-the-badge&logo=codewars)](.)
[![Compliance](https://img.shields.io/badge/Compliance-Regulatory_Standards-indigo?style=for-the-badge)](.)
[![Governance](https://img.shields.io/badge/Governance-Audited_Adoption-teal?style=for-the-badge)](.)

[🌟 Overview](#-overview) • [🏛️ Domain Topology](#️-domain-extension-topology) • [📋 Governance Rules](#-governance-rules) • [📄 Template](#-extension-template)

</div>

---

## 🌟 Overview

The core framework provides universal software engineering rules. The `docs/domains/` directory serves two tightly integrated purposes:
1. **Granular Domain-Driven Development (DDD):** Define **Subdomains** (Core, Supporting, Generic), **Ubiquitous Language**, **Bounded Contexts**, **Context Maps**, **Event Storming** flows, and **Tactical DDD** building blocks (Aggregates, Entities, Value Objects, Domain Events, Repositories, ACLs).
2. **Industry & Compliance Extensions:** Layer on industry-specific or platform-specific rules—such as Web Frontends, High-Throughput Distributed Systems, FinTech (PCI-DSS), Healthcare (HIPAA/FERPA), or AI/ML pipelines—without polluting foundational guidelines.

---

## 🧭 Granular Domain-Driven Development (DDD) Playbook

### 1. Strategic DDD (Discovery & Boundaries)
- **Subdomain Classification:**
  - **Core Domain:** Competitive differentiator—invest highest engineering rigor, rich domain models, and comprehensive TDD coverage.
  - **Supporting Domain:** Custom business logic required by Core, without competitive differentiation—keep clean and simple (MNC).
  - **Generic Domain:** Commodity capability (auth, billing, email, logging)—prefer proven libraries/SaaS over custom builds.
- **Event Storming (Pre-Spec Discovery):** Map `Domain Event (past tense)` → `Command (intent)` → `Aggregate (invariant owner)` → `Policy (reactive rule)` → `Read Model (projection)` before scaffolding `FEAT-###` / `AGENT-###` specs.
- **Ubiquitous Language:** Maintain a shared glossary per Bounded Context in `docs/domains/<context>.md` (or `docs/domains/ubiquitous-language.md`). Exact terms **MUST** match across PRD, `FEAT-###` / `AGENT-###` specs, API payloads, DB tables, and test names.
- **Bounded Contexts & Context Mapping:**
  - Every Bounded Context owns its **Ubiquitous Language**, **Aggregate invariants**, and **data model** (no shared mutable tables across contexts).
  - Explicitly document upstream/downstream integration patterns in the Context Map:
    - **Anti-Corruption Layer (ACL):** Translate external/legacy/upstream models into local domain types at the boundary.
    - **Open Host Service (OHS) + Published Language (PL):** Versioned public API/event schemas (OpenAPI/AsyncAPI/Protobuf).
    - **Customer-Supplier / Conformist / Shared Kernel / Separate Ways:** Record explicit trade-offs and ownership.

### 2. Tactical DDD (Code-Level Modeling)
| Building Block | Contract & Granular Rules |
|---|---|
| **Entity** | Identity-driven (`id` equality), mutable lifecycle through explicit domain methods (avoid public setters). |
| **Value Object (VO)** | Immutable, structural equality, self-validating in constructor (e.g., `Money`, `Email`, `DateRange`). Prefer VOs over primitive obsession. |
| **Aggregate & Root** | **Transactional consistency boundary.** External callers reference only the **Aggregate Root** by ID. Enforce **1 Aggregate per ACID transaction**; update other Aggregates asynchronously via **Domain Events + Outbox**. |
| **Domain Event** | Immutable past-tense fact (`OrderPlaced`, `PaymentSettled`) carrying minimal IDs/payload; triggers cross-context integration via Outbox. |
| **Domain Service** | Stateless domain logic spanning multiple Entities/VOs that does not naturally belong to one Aggregate. |
| **Application Service** | Thin use-case orchestrator (auth, transaction/Unit-of-Work, DTO mapping, event dispatch)—zero core business invariants. |
| **Repository & Factory** | Collection-like persistence interfaces defined in **Domain** layer, implemented in **Infrastructure**; Factories encapsulate complex Aggregate creation. |
| **Specification** | Composable, testable business predicates (`IsEligibleForRefund`) reusable across queries and domain checks. |

### 3. DDD-to-Architecture Alignment (MNC-Gated)
- **Modular Monolith (Default):** Each Bounded Context maps to an isolated module directory (`src/modules/<context>/`) with logical DB schema isolation and internal module APIs.
- **Microservices / Sharding (When Justified):** Promote a Bounded Context to an independent service or shard boundary (`tenant_id` / context key) without rewriting domain logic.

---

## 🏛️ Domain Extension Topology

```mermaid
%%{init: {'themeVariables': {'fontSize': '13px'}, 'flowchart': {'curve': 'basis', 'useMaxWidth': true, 'diagramPadding': 12, 'padding': 12, 'nodeSpacing': 22, 'rankSpacing': 34}}}%%
flowchart LR
    classDef core fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc;
    classDef ext fill:#1e293b,stroke:#818cf8,stroke-width:1.5px,color:#f8fafc;
    classDef code fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ecfdf5;

    Core[("`**🏛️ Core Framework Baseline**
docs/rules.md • constitution.md`")]:::core

    Ext1["`**🌐 Web & Frontend Domain**
docs/domains/web.md • SSR, A11y`"]:::ext
    Ext2["`**💳 FinTech / Regulated**
docs/domains/fintech.md • PCI-DSS, Audit`"]:::ext
    Ext3["`**🏥 HealthTech / FERPA / HIPAA**
docs/domains/health.md • Privacy`"]:::ext
    Ext4["`**🤖 AI & Machine Learning**
docs/domains/aiml.md • Drift, Lineage`"]:::ext

    ProjectCode(["`**💻 Production Application Code**
High-Assurance Verified Modules`"]):::code

    Core -->|"Extends Rules"| Ext1
    Core -->|"Extends Rules"| Ext2
    Core -->|"Extends Rules"| Ext3
    Core -->|"Extends Rules"| Ext4

    Ext1 ==>|"Governs Code"| ProjectCode
    Ext2 ==>|"Governs Code"| ProjectCode
    Ext3 ==>|"Governs Code"| ProjectCode
    Ext4 ==>|"Governs Code"| ProjectCode
```

---

## 📋 Governance Rules

1. **Explicit Justification:** Domain extensions are added as `docs/domains/<domain>.md` only when base documentation is insufficient for specialized compliance or architectural requirements.
2. **Audit & Changelog Entry:** When introducing binding rules, record applicability, approval rationale, and a version entry in `docs/guideline-CHANGELOG.md`.
3. **AI/ML Requirements:** Any AI/ML domain extension **MUST** declare dataset lineage, evaluation thresholds, and drift detection criteria.
4. **Precedence Hierarchy:** Base governance rules (`docs/rules.md`) always take precedence unless an approved domain extension explicitly documents an authorized variance.

---

## 📄 Extension Template

```markdown
# Domain: <name>

> **Document class:** Controlled process guideline  
> **Framework:** SDD-TDD  
> **Guideline baseline:** 2.0.0  
> **Status:** Proposed / Adopted  

## Purpose
<Describe the specialized domain context and why standard guidelines require extension.>

## Applicability
<Define which projects, modules, or services must comply with this extension.>

## Agent Read Trigger
**MUST** read or consult this file: <specify exact operational conditions>.

## Normative Sections and Rules
### 1. <Topic>
- **MUST** — <specific domain rule>

## Evidence and Change Control
- **MUST** record adoption approval and link the guideline-CHANGELOG entry.
```