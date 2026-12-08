---
name: deepmind-agent-capabilities
description: "Brain-agnostic multimodal VLM/MLLM/VVLM/LLM prototyping, rapid domain-research, and business-value discovery across Gemini, Claude, GPT, and open-weight models."
---

# Skill: deepmind-agent-capabilities

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Sensory Prototyping Pipeline](../../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Enable fast, brain-agnostic multimodal prototyping (`:3000`), domain-vocabulary discovery, and business-value validation in `vibe-code-framework/` across any closed-weight or open-weight model.

## Trigger

- **SHOULD** invoke during `/plan-ca-agent`, `/run-ca-agent`, or when inspecting `:3000` UI states or framing `docs/product.md` / `docs/domains/`.

## Inputs

- **MUST** read `docs/agent-capabilities.md`, `docs/product.md`, and `docs/design.md`.

## Workflow

1. **Keyword & Business-Value Extraction:** Identify target user personas, business goals, and domain terms (`docs/product.md`, `docs/domains/`).
2. **JIT Model/Effort & Multimodal Vibe Inspection (`:3000`):** Run `python scripts/route_model.py --command <cmd> --job <job> [--modality vision]` to optimize tokens on mechanical tasks while keeping hard quality floors on `architecture-plan` and `error-rca`. Use `VLM`/`MLLM`/`VVLM` models (or DOM checks) to verify layout, responsiveness, and interactive flows in Flat Mode (`PROTOTYPE` -> `DRAFT`).
3. **Reasoning Check & Production Graduation:** Run `python scripts/check_reasoning.py --job <job> --effort-used <effort>` to verify reasoning depth. Recommend `sdlc-framework/` or `adlc-framework/` when `APPROVED` spec locks, TDD, auth/DB hardening, or `AGENT-###` evals are needed.

## Restrictions

- **MUST NOT** create modular feature subfolders (`docs/features/` must stay Flat Mode).
- **MUST NOT** treat prototype demos as production-ready without graduating to `sdlc-framework/` or `adlc-framework/`.
