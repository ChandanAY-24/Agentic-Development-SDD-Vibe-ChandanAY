# Agent Capabilities — Universal DeepMind-Grade Reasoning, Multimodal, Domain & Business Matrix

> **Document class:** Controlled process guideline  
> **Framework:** ADLC  
> **Guideline baseline:** 1.0.0  
> **Status:** Active reference; update when new model capabilities or runners are validated

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](diagrams/3d-cross-ide-portability.svg)

## Purpose

Defines brain-agnostic **DeepMind-grade agentic, cognitive, multimodal (`NLP`/`LLM`/`VLM`/`MLLM`/`VVLM`), domain-research, and business-oriented capabilities** across all frontier closed-weight and open-weight models, plus Antigravity/ADK orchestration and eval contracts.

## Agent read trigger

**MUST** read or consult this file: At Step 0 (Intake & Model Selection), when authoring `AGENT-###` specs, when routing thinking budgets or multimodal inputs, or when running domain/business research.

---

## Normative sections and rules

### 1. Universal Reasoning, Multimodal & Caching Matrix (Any Brain)

All `ADLC` agents **MUST** map `thinking_budget` (`low` | `medium` | `high` | `deep-think`), `modalities`, `context_caching`, and `grounding` cleanly across the active provider:

| Provider / Family | Modalities | Thinking / Deep-Think Knob | Prompt / Context Caching | Grounding & Tools |
|---|---|---|---|---|
| **Google Gemini** (`2.5 Flash/Pro`, `3.x`) | `NLP` / `LLM` / `VLM` / `MLLM` / `VVLM` | `thinking_budget` / Deep Think (`low`/`medium`/`high`/`deep-think`) | Explicit Context Caching (`cached_content` + TTL) | Google Search Grounding, Code Execution, Function Calling |
| **Anthropic Claude** (`3.7` / `Sonnet 4` / `Opus 4+`) | `NLP` / `LLM` / `VLM` / `MLLM` | Extended Thinking (`budget_tokens`) | `cache_control: {"type": "ephemeral"}` prefix caching | Strict JSON Tool Use, Computer Use, Citations |
| **OpenAI** (`GPT-4o/4.1/5+`, `o3`/`o4-mini`) | `NLP` / `LLM` / `VLM` / `MLLM` / `VVLM` | `reasoning_effort` (`low` / `medium` / `high`) | Automatic Prompt Caching (`>= 1024` tokens) | Web Search, Code Interpreter, Structured Outputs |
| **xAI Grok** (`Grok 3` / `Grok 4+`) | `NLP` / `LLM` / `VLM` / `MLLM` | Reasoning / Think mode (`Grok 3 Mini` / `Grok 4`) | Prefix / KV-cache via API | Live Search Grounding, Function Calling |
| **Amazon Nova** (`Lite`, `Pro`, `Premier`, `Sonic`) | `NLP` / `LLM` / `VLM` / `MLLM` / `VVLM` | Extended Reasoning (`Premier` / `Pro`) | Bedrock Prompt Caching | Tool Use, Video/Document (`MLLM`), Speech (`Sonic`) |
| **Cohere** (`Command A`, `Command R+`, `Aya Vision`, `Embed v4`) | `NLP` / `LLM` / `VLM` | Reasoning / Enterprise CoT (`Command A`) | Prefix / KV-Cache | Native RAG Citations & Grounding, Multilingual |
| **DeepSeek** (`V3`, `R1`, `VL2`) | `NLP` / `LLM` / `VLM` | `<think>...</think>` CoT (`DeepSeek-R1`) | Automatic Disk KV-Cache (API) / vLLM Prefix Cache | JSON Mode, Function Calling (`V3`), Vision (`VL2`) |
| **Alibaba Qwen** (`Qwen3`, `QwQ-32B`, `Qwen2.5-VL/Omni`) | `NLP` / `LLM` / `VLM` / `MLLM` / `VVLM` | `/think` vs `/no_think` (`Qwen3`), `<think>` (`QwQ`) | vLLM / SGLang RadixAttention KV-Cache | Hermes/Qwen Tool Calling, Omni Audio/Video (`MLLM`/`VVLM`) |
| **Moonshot Kimi** (`k1.5`, `K2`, `Kimi-VL`) | `NLP` / `LLM` / `VLM` / `MLLM` | Long-CoT (`k1.5` / `K2`) | Context Caching API / Prefix Cache | Tool Use, Long-Context Document & Vision (`Kimi-VL`) |
| **Mistral AI** (`Codestral`, `Devstral`, `Large 2`, `Pixtral`) | `NLP` / `LLM` / `VLM` | Stepwise reasoning / Magistral | vLLM / TGI Prefix Cache | Strict Function Calling, Vision (`Pixtral 12B/Large`) |
| **Meta Llama** (`3.3 70B`, `Llama 4 Scout/Maverick`) | `NLP` / `LLM` / `VLM` / `MLLM` | CoT / Verifier prompt + `>= 70B` or MoE | vLLM / SGLang Prefix Cache | Native Multimodal (`Llama 4`), Tool Calling |
| **Google Gemma** (`Gemma 3 12B/27B`) | `NLP` / `LLM` / `VLM` | CoT / Critic pass (human spec review for `<= 27B`) | Local KV-Cache (`Ollama` / `vLLM`) | Native Vision (`12B/27B`), `>= 128K` context |
| **Zhipu GLM** (`GLM-4.5`, `GLM-4V`) | `NLP` / `LLM` / `VLM` | Thinking mode (`GLM-4.5`) | Prefix Cache | Function Calling, Vision (`GLM-4V`) |
| **NVIDIA Nemotron** (`Nemotron-Nano`, `Ultra-253B`) | `NLP` / `LLM` / `VLM` | On/Off Reasoning Toggle (`detailed thinking`) | TensorRT-LLM / vLLM Prefix Cache | Tool Use, Enterprise Guardrails |
| **Microsoft Phi** (`Phi-4 14B`, `Phi-4-reasoning`, `Phi-4-multimodal`) | `NLP` / `LLM` / `VLM` / `MLLM` | `<think>` Reasoning (`Phi-4-reasoning`) | Local KV-Cache (`Ollama` / `ONNX`) | Lean `14B` Text + Vision + Audio (`MLLM`) |

### 2. Local, Open-Weight Runners & Custom Thresholds

- **Supported Runners:** **Ollama**, **vLLM**, **SGLang**, **LM Studio**, **TensorRT-LLM**, **ONNX Runtime**, **OpenCode / Cline / Roo Code**, and **OpenRouter** (`OPENAI_BASE_URL` compatible).
- **Quantization Threshold:** `>= Q4_K_M`, `FP8`, `AWQ`, or `GPTQ` (4-bit minimum). Block `Q2`/`Q3` quantizations for autonomous SDD-TDD or `AGENT-###` edits (`SDD_MIN_QUANT` overrideable in project config).
- **Context Threshold:** `>= 32K` tokens minimum (`128K+` recommended for multi-agent orchestration, `AGENT-###` + `FEAT-###` + diff context; `SDD_MIN_CONTEXT_K`).
- **Modality Fallback:** When running a text-only `LLM`/`NLP` model without `VLM`/`MLLM`/`VVLM` support, route Stage A UI checks to Playwright/DOM accessibility trees and structured diffs.

### 3. Orchestration & Protocol Standards

- **Antigravity & Subagent Delegation:** Use `invoke_subagent` / `define_subagent` for isolated research or bounded tasks, `run_workflow` for fan-out/pipeline orchestration, and `swarm` only when explicitly requested by the developer.
- **Google ADK & Loop Primitives:** Map `AGENT-###` contracts to composable agent topologies (`LlmAgent`, `SequentialAgent`, `ParallelAgent`, `LoopAgent`) with explicit max-turn and token/cost caps.
- **MCP & Tool Boundaries:** Enforce least-privilege read/write permissions and Human-in-the-Loop (`HITL`) gates for external/destructive writes (`docs/connectors.md`, `docs/ai-security.md`).

### 4. DeepMind-Style Cognitive, Domain-Research & Business Patterns

- **Keyword & Intent Extraction (Step 0):** Deterministically extract domain entities, regulatory constraints, business KPIs, and `skill-triggers.json` matches before planning.
- **Domain-Research & Evidence Grounding:** Persist verified domain rules, industry taxonomy, and competitive/regulatory findings in `docs/domains/<domain>.md`, tagging every claim `[VERIFIED: <source>]` or `[ASSUMPTION — NEEDS CONFIRMATION]`. Zero fabricated citations or file paths.
- **Business-Oriented Agent Capabilities:** Align agent tasks with `docs/prd.md`, `docs/product.md`, unit economics (token/cost-per-outcome caps), stakeholder/FDE discovery (`docs/forward-deployed-engineering.md`), and risk framing (`docs/risk-register.md`).
- **Deliberate Search / Tree-of-Thought:** During `/plan-ca-agent`, branch `>= 2` architectural or business hypotheses, score against spec/cost/security constraints, and prune before writing code.
- **Actor-Critic Self-Verification:** Separate generation from verification; require real command, test, and eval output (`logs/test.log`) before claiming completion.
- **Scoped Episodic Memory:** Read/write `Related-Agent Memory Lanes` in `docs/memory.md` with `Do-Not-Repeat` lessons, `source:` links, and `DD-MM-YYYY` dates.

### 5. Granular JIT Auto-Switching & Reasoning Verification (`route_model.py` + `check_reasoning.py`)

- **Quality-First Token Optimization Invariant:** Run `python scripts/route_model.py --command <cmd> --job <job> [--files ...] [--diff-lines N] [--budget-mode lean|balanced|max-quality]` to save tokens on mechanical/low-risk jobs (`intake`, `dashboard`, `git-summary`, `docs-sync` -> `low` / `lean`) while **never** downgrading critical ADLC/SDLC jobs (`architecture-plan`, `domain-research`, `tdd-red-green`, `code-review`, `security-audit`, `adlc-redteam-eval`, `release-gate`) below their hard quality floor.
- **Objective Reasoning Verification:** Run `python scripts/check_reasoning.py --job <job> --effort-used <effort> --adlc-multi-agent [--artifact <path>] [--strict]` to enforce `>= 128K` ADLC multi-agent context, `>= Q4_K_M`/`FP8` quantization, and job-specific reasoning evidence (`PASS` | `WARN_UNDER_REASONED` | `BLOCK_ESCALATE`), logged to `logs/reasoning-audit.jsonl`.

## Evidence and change control

- **MUST** record owner, revision/date, and traceable evidence when updating provider mappings, thresholds, or cognitive rules.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision.
- **SHOULD** keep links to canonical artifacts (`docs/model-compatibility.md`, `docs/agents.md`, `docs/memory.md`) instead of duplicating definitions.

## ADLC enforcement

- **MUST** validate `AGENT-###` capability profiles and golden/trajectory/red-team evals via `python scripts/run_agent_evals.py` before promoting an agent from `DRAFT` to `APPROVED`.
- **MUST** log thinking/reasoning token usage via `python scripts/log_telemetry.py` (`--provider`, `--thinking-tokens`, `--deep-think`) with PII/secrets redacted.
