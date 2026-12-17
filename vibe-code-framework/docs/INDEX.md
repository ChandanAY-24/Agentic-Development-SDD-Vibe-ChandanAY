# Documentation Index — Vibe-Code Framework

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Sensory Prototyping Pipeline](diagrams/3d-sdd-vibe-pipeline.svg)

**MUST** start here before prototyping. Baseline: `1.0.0` (2026-12-06).

> ⚠️ **Prototype-Only Scope:** `vibe-code-framework/` is for **Non-Coder / Basic Coding Knowledge** rapid UI prototyping and demos (**not for production**). For production software, use `sdlc-framework/` or `adlc-framework/`.

## Authority

1. `docs/constitution.md`, `docs/rules.md`: baseline process rules.
2. `docs/product.md`, `docs/plan.md`, `docs/prompts.md`, `docs/design.md`, and `docs/features/` (`PROTOTYPE` / `DRAFT`): discovery & UI demo scope.
3. `docs/task.md`: active work; `docs/memory.md`: context only.

## File registry

- [`constitution.md`](constitution.md) — Core principles and authority hierarchy.
- [`rules.md`](rules.md) — AI-agent process baseline.
- [`product.md`](product.md) — Product vision, users, and boundaries.
- [`plan.md`](plan.md) — Short-cycle discovery and frontend sensory prototype plan.
- [`prompts.md`](prompts.md) — Versioned AI prompts for rapid iteration.
- [`prd.md`](prd.md) — Lightweight product requirements.
- [`acceptance-criteria.md`](acceptance-criteria.md) — Basic acceptance checks for prototype demos.
- [`system-architecture.md`](system-architecture.md) — Lightweight component overview.
- [`minimum-necessary-complexity.md`](minimum-necessary-complexity.md) — Minimum Necessary Complexity (MNC) philosophy, 3-Question Rule, and 8-Point Overengineering Audit.
- [`tech-stacks.md`](tech-stacks.md) — Chosen frontend/prototype stack.
- [`design.md`](design.md) — UI, interaction and visual design contract.
- [`design-patterns.md`](design-patterns.md) — Intentional 4-layer design pattern taxonomy and anti-AI-slop guardrails.
- [`developer-resources.md`](developer-resources.md) — Curated UI/UX and developer references.
- [`error-tracker.md`](error-tracker.md) — Prototype bug and failure log.
- [`memory.md`](memory.md) — Verified project-state recap.
- [`agent-capabilities.md`](agent-capabilities.md) — Multi-provider `VLM`/`MLLM`/`VVLM`/`LLM` prototyping, domain-research, and business-value discovery guide.
- [`skills.md`](skills.md) — Registry of portable reusable agent skills.
- [`hooks.md`](hooks.md) — Event-driven agent automation controls.
- [`plugins.md`](plugins.md) — Governance for code-agent plugins.
- [`connectors.md`](connectors.md) — MCP server and external-tool connector notes.
- [`accessibility.md`](accessibility.md) — Accessibility targets for UI prototypes.
- [`environments.md`](environments.md) — Local environment configuration register.
- [`dependencies.md`](dependencies.md) — Third-party package notes.
- [`decision-log.md`](decision-log.md) — Product and design decisions.
- [`task.md`](task.md) — Scoped prototype tasks.
- [`dashboard-inbox.md`](dashboard-inbox.md) — Live queue of Project Dashboard requests (`:4400` / `:4002`).
- [`phases.md`](phases.md) — Prototype milestones.
- [`granular-feature-workflow.md`](granular-feature-workflow.md) — Feature iteration loop (`PROTOTYPE` → `DRAFT`).
- [`readme-guide.md`](readme-guide.md) — Universal production-grade `README.md` authoring and audit standard.
- [`PROVENANCE-TEMPLATE.md`](PROVENANCE-TEMPLATE.md) — Clean-room reverse-engineering provenance & evidence register template (`docs/provenance.md`).
- [`CHANGELOG.md`](CHANGELOG.md) — Prototype changelog.
- [`guideline-CHANGELOG.md`](guideline-CHANGELOG.md) — Guideline revisions.

## Additional directories

- `docs/features/`: strictly Flat Mode prototype feature notes (`NNN-kebab-name.md`, `PROTOTYPE` → `DRAFT`, `FEATURE-TEMPLATE.md`, `features/README.md`).
- `docs/adrs/`: lightweight architecture notes (`ADR-TEMPLATE.md`).
- `docs/domains/`: optional domain notes.
- `.agents/`: `13` Vibe-focused skills (including `andrej-karpathy-skill`) and `9` default optional `*-ca-agent` commands.
- `scripts/`: `check_docs.py` and `manifest.py`.
