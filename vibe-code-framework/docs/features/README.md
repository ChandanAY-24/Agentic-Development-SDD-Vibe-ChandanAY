# Feature Specifications (`docs/features/`) — Flat Mode Only
### Lightweight Living Feature Notes for Vibe-Code Prototyping

<!-- SDD-VIBE-3D-DIAGRAM -->
![Feature Spec Lifecycle & Change Control](../diagrams/flow-feature-lifecycle.svg)

<div align="center">

[![Specifications](https://img.shields.io/badge/Contracts-Flat_Feature_Specs-purple?style=for-the-badge&logo=gitbook)](.)
[![Format](https://img.shields.io/badge/Format-Flat_Mode_Only-indigo?style=for-the-badge)](.)
[![Lifecycle](https://img.shields.io/badge/Lifecycle-PROTOTYPE_to_DRAFT-teal?style=for-the-badge)](.)

</div>

---

## 🌟 Purpose

`docs/features/` is the **only** canonical location for feature notes in `vibe-code-framework/`. A root-level `specs/` directory is not permitted.

---

## 📄 Strictly Flat Mode (`docs/features/NNN-kebab-name.md`)

**`vibe-code-framework/` uses strictly Flat Mode** — one self-contained markdown file per feature directly inside `docs/features/`:

```text
docs/features/
├── FEATURE-TEMPLATE.md
├── README.md
├── 001-example-feature.md
└── 002-student-enrollment.md
```

> [!IMPORTANT]
> **Flat Mode Not Applicable Here:** Flat Mode subfolders (`NNN-name/{feature.md, acceptance.md, test-plan.md}`) and Flat Mode module folders (`<module>/NNN-name/...`) are **not used** in `vibe-code-framework/` and are rejected by `scripts/check_docs.py`. If your project grows to require Flat Mode, formal `APPROVED` spec locks, and Frontend-First Sensory Demo TDD, graduate to `sdlc-framework/` or `adlc-framework/`.

---

## 🔄 Vibe-Code Feature Lifecycle

| Status | Meaning | Implementation Permitted? |
| :--- | :--- | :--- |
| **`PROTOTYPE`** | Frontend-first sensory UI discovery & mock-state demo (`:3000`). | **YES** — UI, layout, styling & mock/client-side state |
| **`DRAFT`** | Refined feature note ready for interactive review or graduation. | **YES** — UI polish & prototype iteration |
| **`IN REVIEW`** | Optional pre-graduation review before moving to SDLC/ADLC. | **Review / Polish** |
| **`DEPRECATED`** | Prototype idea retired. | Removal work only |

---

## 📋 Identifier Scheme

| Artifact | Pattern | Concrete Example |
| :--- | :--- | :--- |
| **Feature Note** | `FEAT-###` | `FEAT-001` |
| **Functional Requirement** | `FR-FEAT###-##` | `FR-FEAT001-01` |
| **Non-Functional Requirement** | `NFR-FEAT###-##` | `NFR-FEAT001-01` |
| **Acceptance Criterion** | `AC-FEAT###-##` | `AC-FEAT001-01` |
| **Verification Check** | `TEST-FEAT###-##` | `TEST-FEAT001-01` |
