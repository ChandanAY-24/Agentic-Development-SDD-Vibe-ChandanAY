---
description: "Dedicated System Design & Architecture phase (HLD/LLD, DDD, 17-Pillar topology, SVG/3D/non-overlapping Mermaid diagrams) before Frontend Design."
argument-hint: "[project or FEAT-### scope]"
---

# /system-design-ca-agent

**Purpose:** Design and visualize the complete System Architecture (HLD/LLD, Bounded Contexts, 17-Pillar topology, data flow, and scaling/resilience boundaries) **after** `/plan-ca-agent` Manual Verification Gate #1 and **before** `/frontend-design-ca-agent`.

## Pre-Flight JIT Gate

1. **MUST** run `python scripts/resolve_skills.py --command /system-design-ca-agent --auto` (or `--phase phase-1-plan`).
2. **MUST** run `python scripts/route_model.py --command /system-design-ca-agent --job architecture-plan` and use `high` / `deep-think` reasoning effort.
3. **MUST** verify Manual Verification Gate #1: `python scripts/task_tracker.py check-gate --next-step SystemDesign --strict`.
4. **MUST** check diagramming skill availability: `python scripts/external_skills.py check --surface architecture,diagram`. If `diagram-design` (`cathrynlavery/diagram-design`) is missing, ask developer permission via `python scripts/external_skills.py request-install --skill diagram-design` before installing.

## Procedure

1. **Read Context:** Read `AGENTS.md`, `docs/plan.md`, `docs/product.md`, `docs/system-architecture.md`, `docs/minimum-necessary-complexity.md`, and active `docs/features/`.
2. **Invoke Architecture Team & Skills:**
   - Invoke `.agents/skills/domain-driven-design/SKILL.md` for Strategic/Tactical DDD (`docs/domains/`).
   - Invoke `.agents/skills/system-design-architect/SKILL.md` (and ADLC `team-2-ca-agent` if in ADLC mode) for 17-Pillar MNC-gated architecture design.
   - Invoke `.agents/skills/architecture-review/SKILL.md` and `.agents/skills/mnc-guardrail/SKILL.md`.
3. **Create Visualizations (`docs/system-architecture.md` + `docs/diagrams/`):**
   - **1st Preference — Self-Contained SVG Architecture Diagrams:** Use `diagram-design` (`cathrynlavery/diagram-design`) to generate clean, editorial HTML+SVG diagrams (`docs/diagrams/*.svg`) with zero shadows and zero overlapping labels.
   - **When Required — 3D / Isometric Diagrams:** Use 3D / axonometric architectural diagrams (`docs/diagrams/3d-*.svg`) for multi-layer cloud, network, or distributed infrastructure views.
   - **Mermaid Diagrams (Strict Non-Overlapping Rules):** When Mermaid is used, enforce bounded `subgraph` blocks, consistent direction (`TB` or `LR`), concise labels, and clean edge routing to prevent overlapping.
4. **Document & Record ADRs:** Update `docs/system-architecture.md` and create `docs/adrs/ADR-####.md` for key architectural decisions.
5. **Reasoning & Verification Gate:**
   - Run `python scripts/check_reasoning.py --job architecture-plan --effort-used high --artifact docs/system-architecture.md --strict`.
   - Run `python scripts/check_docs.py`.
6. **Hard Stop Gate #2 (Developer Confirmation):** Present the System Design summary and diagrams to the developer and **wait for explicit confirmation** before proceeding to `/frontend-design-ca-agent`.

## Stop Conditions

**MUST** stop if Gate #1 is not `APPROVED`, if MNC 3-Question Rule is violated, or if developer confirmation on System Design is pending.
