# Agent Capabilities — Multi-Provider Reasoning, Multimodal, Domain & Business Guide

> **Document class:** Controlled process guideline  
> **Framework:** SDLC  
> **Guideline baseline:** 1.0.0  
> **Status:** Active reference; update when new model capabilities or runners are validated

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](diagrams/3d-cross-ide-portability.svg)

## Purpose

Equips `SDLC` agents (across **Gemini**, **Claude**, **OpenAI GPT/o-series**, **xAI Grok**, **Amazon Nova**, **Cohere**, and **open-weight LLM/VLM/MLLM/VVLM** models such as **DeepSeek**, **Qwen**, **Kimi**, **Mistral**, **Llama**, **Gemma**, **GLM**, **NVIDIA Nemotron**, and **Microsoft Phi**) with consistent reasoning budgets, multimodal verification, domain-research grounding, and business traceability.

## Agent read trigger

**MUST** read or consult this file: At Step 0 (Intake), during `/plan-ca-agent` domain/architecture discovery, during Stage A Sensory Demos, and before `/verify-ca-agent`.

---

## Normative sections and rules

### 1. Cross-Provider Thinking & Modality Routing

- **Thinking Budgets (`low` / `medium` / `high` / `deep-think`):**
  - `low`: `/activate-ca-agent`, `/dashboard-ca-agent`, `/gitlogs-ca-agent`, `/spec-check-ca-agent`.
  - `medium`: Phase 2 UI/feature coding (`/implement-ca-agent`, `/run-ca-agent`).
  - `high` / `deep-think`: Phase 1 architecture & domain discovery (`/plan-ca-agent`), Phase 3 Red-Green-Refactor (`/tdd-ca-agent`), and Phase 4 audits (`/security-audit-ca-agent`, `/verify-ca-agent`).
  - Map to provider controls: Gemini `thinking_budget` / Deep Think, Claude Extended Thinking, OpenAI `reasoning_effort`, DeepSeek-R1/QwQ/Phi-4-reasoning `<think>`, Qwen3 `/think`, or Nemotron detailed thinking.
- **Modality Routing (`NLP` / `LLM` / `VLM` / `MLLM` / `VVLM`):**
  - Use `VLM`/`MLLM`/`VVLM` for Phase 2 `:3000` visual/layout/diagram inspection when available; fall back to Playwright/DOM accessibility trees for text-only `LLM`s.
- **Open-Weight & Local Runner Floors:**
  - Enforce `>= 32B` dense (or `>= 30B+` MoE with `>= 14B+` active) for multi-file SDD-TDD, `>= 32K` context (`128K+` recommended), and `>= Q4_K_M` / `FP8` / `AWQ` / `GPTQ` quantization on Ollama, vLLM, SGLang, LM Studio, TensorRT-LLM, or OpenRouter.

### 2. Domain-Research & Business-Oriented Capabilities

- **Domain-Research Grounding:** Before Phase 3 spec lock, run `/plan-ca-agent` (`requirements-analysis`) to research domain rules, regulatory constraints, and industry vocabulary. Persist findings to `docs/domains/<domain>.md` and tag every claim `[VERIFIED: <source>]` or `[ASSUMPTION — NEEDS CONFIRMATION]`.
- **Business & PRD Traceability:** Link every feature spec (`FEAT-###`) to `CAP-###` in `docs/product.md`, `REQ-###` in `docs/prd.md`, and `AC-FEAT###-##` acceptance criteria in `docs/features/` (`/spec-check-ca-agent`).
- **Unit Economics & Risk Framing:** Track token/cost budgets (`scripts/log_telemetry.py`) and business/delivery risks (`docs/risk-register.md`).

### 3. Cognitive Verification & Orchestration

- **Keyword & Intent Extraction:** Extract domain entities and `skill-triggers.json` matches at intake.
- **Tree-of-Thought & Actor-Critic:** Evaluate `>= 2` architectural options in `/plan-ca-agent`, and verify every implementation with real failing-then-passing test output (`logs/test.log`) before claiming completion.
- **Subagent Isolation:** Pass exact `FEAT-###` spec version, allowed files, and stop conditions when delegating (`invoke_subagent` / `run_workflow`).

### 4. Granular JIT Auto-Switching & Reasoning Verification (`route_model.py` + `check_reasoning.py`)

- **Quality-First Token Optimization Invariant:** Use `python scripts/route_model.py --command <cmd> --job <job> [--files ...] [--diff-lines N] [--budget-mode lean|balanced|max-quality]` to optimize token usage on mechanical/low-risk jobs (`intake`, `dashboard`, `git-summary`, `docs-sync`, `single-file-format` -> `low` / `lean`) while **never** downgrading critical jobs (`architecture-plan`, `domain-research`, `tdd-red-green`, `code-review`, `error-rca`, `security-audit`, `release-gate`) below their hard quality floor (`high` or `deep-think`).
- **Dynamic Escalation:** Automatically escalates effort/model class when `--diff-lines > 150`, `--files > 3`, sensitive paths (`auth`, `security`, `migration`, `.sql`, `firestore.rules`) are touched, or `--retry-count >= 1`.
- **Objective Reasoning Verification:** Run `python scripts/check_reasoning.py --job <job> --effort-used <effort> [--artifact <path>] [--strict]` to verify effort-to-job alignment, context/quantization floors (`>= 32K`, `>= Q4_K_M`), and evidence artifacts (`>= 2` Tree-of-Thought options + `[VERIFIED:]` tags for planning; `logs/test.log` + `AC-*` for TDD). Logs every audit to `logs/reasoning-audit.jsonl` and emits `PASS`, `WARN_UNDER_REASONED`, or `BLOCK_ESCALATE`.

## Evidence and change control

- **MUST** record owner, revision/date, and traceable evidence when updating model/runner thresholds or capability rules.
- **MUST** route process updates through `docs/guideline-CHANGELOG.md`.

## SDLC enforcement

- **MUST** verify `python scripts/check_docs.py` and `python scripts/manifest.py --check` report 0 errors after updating capability or domain docs.
- **MUST** prohibit unverified claims or `PROTOTYPE` UI code from bypassing `APPROVED` spec lock and TDD gates.
