# Agent Capabilities — Multimodal Vibe, Domain & Business Discovery Guide

> **Document class:** Controlled process guideline  
> **Framework:** Vibe-Code  
> **Guideline baseline:** 1.0.0  
> **Status:** Active reference (prototype-only scope)

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Sensory Prototyping Pipeline](diagrams/3d-sdd-vibe-pipeline.svg)

## Purpose

Enables rapid, brain-agnostic **VLM/MLLM/VVLM/LLM** prototyping across **Gemini**, **Claude**, **OpenAI GPT/o-series**, **xAI Grok**, **Amazon Nova**, **Cohere**, and **open-weight models** (**DeepSeek**, **Qwen**, **Kimi**, **Mistral**, **Llama**, **Gemma**, **GLM**, **NVIDIA Nemotron**, **Microsoft Phi**), paired with fast domain-research and business-value discovery.

## Agent read trigger

**MUST** read or consult this file: When starting a `:3000` sensory prototype, switching models/local runners, or framing product/domain requirements in `docs/product.md` and `docs/domains/`.

---

## Normative sections and rules

### 1. Fast Multimodal & Multi-Provider Vibe Routing

- **VLM / MLLM / VVLM UI Verification:** Use vision/multimodal models (`Gemini`, `Claude`, `GPT-4o/4.1/5`, `Qwen2.5-VL/Omni`, `Gemma 3`, `Llama 4`, `Pixtral`, `Phi-4-multimodal`) to inspect `:3000` layouts, screenshots, and responsive states; fall back to DOM/Playwright checks on text-only LLMs.
- **Lean-to-Standard Thinking Budgets:** Use `low`/`medium` thinking for fast UI iteration (`>= 14B` dense or Flash/Haiku/Mini) and `high` thinking for architecture or bug diagnosis (`/plan-ca-agent`, `/errorlogs-ca-agent`).
- **Local Runners:** Supports Ollama, vLLM, LM Studio, SGLang, and OpenRouter (`>= Q4_K_M`/`FP8`/`AWQ`/`GPTQ` and `>= 32K` context recommended).

### 2. Rapid Domain-Research & Business-Value Alignment

- **Domain & Audience Discovery:** Capture key domain vocabulary, user personas, and business goals in `docs/product.md`, `docs/prd.md`, and optional `docs/domains/<domain>.md` (`[VERIFIED: <source>]` vs `[ASSUMPTION — NEEDS CONFIRMATION]`).
- **Customer-Facing Sensory Demo (`:3000`):** Validate business workflows, copy, and interactive flows visually in Flat Mode (`docs/features/NNN-kebab-name.md`, `PROTOTYPE` → `DRAFT`) before investing in backend persistence.

### 3. Production Graduation Path

- When a prototype needs `APPROVED` spec locks, Red-Green-Refactor TDD, auth/DB hardening, or `AGENT-###` probabilistic evals (`run_agent_evals.py`), graduate to `sdlc-framework/` or `adlc-framework/`.

### 4. Granular JIT Auto-Switching & Reasoning Verification (`route_model.py` + `check_reasoning.py`)

- **Quality-First Token Optimization:** Use `python scripts/route_model.py --command <cmd> --job <job> [--modality vision]` to save tokens on mechanical/intake tasks (`low` / `lean`) while enforcing hard quality floors on `architecture-plan`, `error-rca`, and `security-audit`, and routing UI visual QA to `VLM`/`MLLM` (or Playwright DOM fallback).
- **Reasoning Adequacy Check:** Run `python scripts/check_reasoning.py --job <job> --effort-used <effort>` to verify reasoning depth and log audits to `logs/reasoning-audit.jsonl`.

## Evidence and change control

- **MUST** keep `docs/features/` strictly in Flat Mode (`NNN-kebab-name.md`) and register any new `docs/*.md` in `docs/INDEX.md`.

## Vibe-Code enforcement

- **MUST** pass `python scripts/check_docs.py` and `python scripts/manifest.py --check` with 0 errors.
- **MUST** keep prototype secrets/PII redacted in `logs/*.log`.
