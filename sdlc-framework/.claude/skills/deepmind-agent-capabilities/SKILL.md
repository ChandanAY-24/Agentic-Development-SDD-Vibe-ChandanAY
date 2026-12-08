---
name: deepmind-agent-capabilities
description: "Brain-agnostic DeepMind-grade agent capabilities across Gemini, Claude, GPT/o-series, Grok, Nova, Cohere, and open-weight LLMs/VLMs/MLLMs/VVLMs: thinking budgets, multimodal routing, domain/business research, Tree-of-Thought, and Actor-Critic verification."
---

# Skill: deepmind-agent-capabilities

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](../../../docs/diagrams/3d-cross-ide-portability.svg)

**Purpose:** Equip `SDLC` agents across all closed-weight and open-weight providers with consistent thinking budgets, `VLM`/`MLLM` UI verification, domain-research grounding, business/PRD traceability, and Actor-Critic verification.

## Trigger

- **MUST** invoke during `/plan-ca-agent`, `/tdd-ca-agent`, `/verify-ca-agent`, or when updating `docs/domains/*.md` or `docs/agent-capabilities.md`.

## Inputs

- **MUST** read `docs/agent-capabilities.md`, `docs/memory.md`, and the active `docs/features/FEAT-###.md`.

## Workflow

1. **Keyword & Intent Extraction:** Extract domain entities, `REQ-###`/`CAP-###` targets, and `skill-triggers.json` matches.
2. **Thinking-Budget & Modality Routing (JIT):** Run `python scripts/route_model.py --command <cmd> --job <job> [--files ...] [--diff-lines N]` to optimize tokens on mechanical/low-risk jobs while enforcing hard quality floors on architecture, TDD, security, review, and RCA (`low`/`medium`/`high`/`deep-think`). Use `VLM`/`MLLM` for `:3000` UI checks or Playwright/DOM fallback.
3. **Domain-Research & Business Traceability:** Persist domain rules to `docs/domains/<domain>.md` (`[VERIFIED: <source>]` vs `[ASSUMPTION — NEEDS CONFIRMATION]`) and map `AC-FEAT###-##` criteria to `docs/prd.md` and `docs/product.md`.
4. **Tree-of-Thought, Actor-Critic & Reasoning Gate:** Evaluate `>= 2` options in `/plan-ca-agent`, verify with real `RED` -> `GREEN` test output (`logs/test.log`), and run `python scripts/check_reasoning.py --job <job> --effort-used <effort> [--artifact <path>] --strict` before claiming completion.

## Restrictions

- **MUST NOT** bypass `APPROVED` spec lock or TDD gates.
- **MUST NOT** fabricate citations, file paths, or test results.
