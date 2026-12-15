# Feature Specifications (`docs/features/`)
### Canonical Living Contracts & Acceptance Criteria Architecture

<!-- SDD-VIBE-3D-DIAGRAM -->
![Feature Spec Lifecycle & Change Control](../diagrams/flow-feature-lifecycle.svg)

<div align="center">

[![Specifications](https://img.shields.io/badge/Contracts-Living_Feature_Specs-blue?style=for-the-badge&logo=gitbook)](.)
[![Formats](https://img.shields.io/badge/Formats-Flat_|_Modular-indigo?style=for-the-badge)](.)
[![Lifecycle](https://img.shields.io/badge/Lifecycle-Formal_Quality_Gates-teal?style=for-the-badge)](.)
[![Traceability](https://img.shields.io/badge/Traceability-CAP_|_REQ_|_AC_|_TEST-green?style=for-the-badge)](../requirements-traceability.md)

[🌟 Purpose](#-purpose) • [🏛️ Format Decision Tree](#️-flat-vs-modular-decision-tree) • [📊 Complexity Tiers](#-feature-complexity-breakdown-tiers) • [🔄 Lifecycle State Machine](#-specification-lifecycle-state-machine) • [📋 Traceability](#-identifier-traceability-scheme)

</div>

---

## 🌟 Purpose

`docs/features/` is the **only** canonical location for versioned feature contracts within the repository. A root-level `specs/` directory is not permitted. `docs/spec.md` indexes the current approved version of every feature; it never overrides an individual feature file.

### Traceability Hierarchy:
`docs/product.md` (Capabilities `CAP-###`) → `docs/prd.md` (Requirements `REQ-###`) → `docs/features/` (Contracts `FEAT-###`) → Automated Tests (`TEST-*`) → Production Code.

---

## 🏛️ Flat vs. Modular Decision Tree

![Feature Spec Format & Tier Selection](../diagrams/features-format-selection.svg)

### Supported `docs/features/` Layouts (Universal Per-Feature Basis)

Different features in the **same project** can use different spec formats (Flat, Modular Single-Feature, or Modular Multi-Feature) while maintaining **globally unique `NNN` (`FEAT-###`) numbers** across `docs/features/`:

1. **Flat Mode** (`docs/features/NNN-feature-example.md`) — one self-contained markdown file per feature:
   ```text
   docs/features/
   ├── 001-feature-example1.md
   └── 002-feature-example2.md
   ```
2. **Modular Mode** (`{acceptance.md, feature.md, test-plan.md}` per feature) — two supported folder layouts:
   - **2.1 Single-Feature Module Folder** (one folder = one feature directly under `docs/features/`):
     ```text
     docs/features/
     ├── 001-example-feature1/
     │   ├── acceptance.md
     │   ├── feature.md
     │   └── test-plan.md
     └── 002-example-feature2/
         ├── acceptance.md
         ├── feature.md
         └── test-plan.md
     ```
   - **2.2 Multi-Feature Module Folder** (one module folder = multiple features grouped under `docs/features/<module-name>/`):
     ```text
     docs/features/
     ├── example1/
     │   ├── 001-feature-example1/{acceptance.md, feature.md, test-plan.md}
     │   └── 002-feature-example2/{acceptance.md, feature.md, test-plan.md}
     └── example2/
         ├── 003-feature-example1/{acceptance.md, feature.md, test-plan.md}
         └── 004-feature-example2/{acceptance.md, feature.md, test-plan.md}
     ```

---

## 📊 Feature Complexity Breakdown Tiers

Every feature must be categorized into one of three complexity tiers to drive sizing, test strategies, and implementation pacing:

| Tier | Complexity Category | Characteristics & Scope | Verification Strategy |
|---|---|---|---|
| **Tier 1** | **Easy (Low Complexity)** | Self-contained, static or simple CRUD, single table/model, minimal dependencies, read-only views, health check endpoints (1–2 files). | Unit tests only; rapid Red-Green cycle. |
| **Tier 2** | **Intermediate (Medium Complexity)** | Multi-table relational logic, form validation, role-based auth guards, API endpoints, state management, UI component interactions (3–6 files). | Unit + API integration tests; component state testing. |
| **Tier 3** | **Hard / Complex (High Complexity)** | Multi-tenant row-level security (RLS), distributed transactions, WebSocket live streams, external payment webhooks, background worker queues, forecasting/ML pipelines (7+ files). | Unit + Integration + Contract tests + E2E failure recovery scenarios. |

---

## 🔄 Step-by-Step Spec Development Protocol

![Spec-Driven TDD Red-Green-Refactor Loop](../diagrams/features-tdd-loop.svg)

> [!CRITICAL]
> **MUST NOT** begin work on a subsequent feature until the current feature's acceptance criteria are fully met, verified green by automated tests, and all relevant documentation files are updated.

---

## 🔄 Specification Lifecycle State Machine

![Feature Spec Status Lifecycle](../diagrams/features-spec-states.svg)

| Status | Meaning | Implementation Permitted? |
| :--- | :--- | :--- |
| **`PROTOTYPE`** | Frontend-first sensory UI discovery & mock-state demo. | **UI / Mock State Only** (no production DB/auth) |
| **`DRAFT`** | Initial specification draft being written. | **UI Polish Only** |
| **`IN REVIEW`** | Submitted for developer/lead review. | **No** (tests may be drafted) |
| **`APPROVED`** | Formally signed off; record exists in `docs/approvals/`. | **YES** — strictly this approved version |
| **`SUPERSEDED`** | Replaced by a newer approved version. | **No** (new work forbidden) |
| **`DEPRECATED`** | Capability retired or decommissioned. | Removal work only |

---

## 📋 Identifier Traceability Scheme

Defined canonically in `docs/requirements-traceability.md`:

| Artifact | Pattern | Concrete Example |
| :--- | :--- | :--- |
| **Feature Contract** | `FEAT-###` | `FEAT-002` |
| **Functional Requirement** | `FR-FEAT###-##` | `FR-FEAT002-01` |
| **Non-Functional Requirement** | `NFR-FEAT###-##` | `NFR-FEAT002-01` |
| **Acceptance Criterion** | `AC-FEAT###-##` | `AC-FEAT002-03` |
| **Test Case Identifier** | `TEST-FEAT###-##` | `TEST-FEAT002-03` |

- **MUST** reference the AC ID (`AC-FEAT###-##`) in the title and description of every unit/integration test.
- **MUST** trace each feature to at least one `CAP-###` in `docs/product.md` and one `REQ-###` in `docs/prd.md`.