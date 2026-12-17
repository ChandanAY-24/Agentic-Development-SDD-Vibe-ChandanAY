# GEMINI.md — Agentic-SDD-Vibe Master Agent Configuration
### Tri-Framework Governance: `vibe-code-framework/` (Vibe) · `sdlc-framework/` (Full SDLC) · `adlc-framework/` (Full Orchestration)

> **Canonical System Instruction:** This document defines the primary behavioral contract for Google Antigravity, Gemini CLI, and autonomous coding agents operating within **`Agentic-SDD-Vibe`**.

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine](docs/diagrams/3d-cross-ide-portability.svg)

---

## 1. Tri-Framework Architecture (`Agentic-SDD-Vibe`)

This repository provides **3 standalone engineering frameworks** tailored by developer skill level, workflow mode, custom-command discipline, and production readiness:

```text
=============================================================================================
                  AGENTIC-SDD-VIBE TRI-FRAMEWORK REPOSITORY
---------------------------------------------------------------------------------------------
1. vibe-code-framework/             Vibe-Coding Only (Frontend-First Sensory Demo :3000)
   * Audience: Non-Coder / Basic Coding Knowledge
   * Commands: Optional (13 default *-ca-agent commands)
   * Status:   WARNING - Not good for production (prototypes, demos & learning only)

2. sdlc-framework/                  Full SDLC (Vibe UI + Formal Spec Lock + TDD + SAST)
   * Audience: Junior, Intermediate, Senior & Advanced Developers
   * Commands: Mandatory (21 canonical *-ca-agent commands)
   * Status:   Great approach for production (web apps, SaaS, APIs, DBs & auth)

3. adlc-framework/                  Full Orchestration (ADLC + 14-Team Ecosystem + Evals + FDE)
   * Audience: Senior & Advanced Developers
   * Commands: Mandatory (36 *-ca-agent commands: 21 canonical + 15 team commands)
   * Status:   Best approach for production (AI agents, RAG, MCP, ML/CV & enterprise)
=============================================================================================
```

When an agent session begins, defer to the canonical framework instructions:
- Non-coder / Vibe prototyping (non-production): `vibe-code-framework/GEMINI.md` and `vibe-code-framework/AGENTS.md`
- Deterministic Full SDLC projects: `sdlc-framework/GEMINI.md` and `sdlc-framework/AGENTS.md`
- Full Orchestration / ADLC / 14-Team projects: `adlc-framework/GEMINI.md` and `adlc-framework/AGENTS.md`

---

## 2. Core Operational Directives for Gemini Agents

### Directive 1: Never Code Speculatively
- **Do not start coding immediately.**
- Always execute the 5-step cyclic loop:
  1. **Reading Prompt:** Ingest requirements, scope, and constraints.
  2. **Analysis Prompt & Plan:** Deconstruct architectural impact, dependencies, and risk.
  3. **Check/Recheck `docs/` and `playbooks/`:** Review system architecture and rules.
  4. **Review `*.md` Guidelines:** Identify documents requiring project-specific updates.
  5. **Overwrite Full Guidelines:** Update living documentation before writing implementation code.
  6. **Spec-by-Spec Pacing:** Develop strictly one specification at a time.

### Directive 2: Mandatory Step 0 Slash Command Activation
Before creating any application code or directories:
- **Chat Dropdown:** Verify that all `13` optional Vibe commands (`vibe-code-framework/`), `21` canonical SDLC `*-ca-agent` commands (`sdlc-framework/`), or `36` ADLC+Team commands (`adlc-framework/`: `21` canonical + `/team-ecosystem-ca-agent` + `14` direct `/team-1-ca-agent` .. `/team-14-ca-agent`) appear in the autocomplete palette when typing `/`.
- **Terminal CLI:** Verify command contracts exist via `ls sdlc-framework/.agents/commands/*-ca-agent.md` (or `ls .agents/commands/*-ca-agent.md` inside an instantiated project).

### Directive 3: Canonical Agent Authority & JIT External Resource Gate
- `.agents/` is the sole cross-IDE source of truth for custom slash commands and skills.
- IDEs dynamically configure their own settings during deployment.
- **Just-In-Time (JIT) External Resource Management (`docs/skills.md`):** Never pre-load all external resources at project start. External GitHub skills, repositories, MCP servers, libraries, frameworks, and CLI tools are **developer choice**, gated by `PHASE 0`–`PHASE 4`, vetted as untrusted input before execution, and disclosed via the 9-field resource disclosure (`Mode 1`/`2`/`3`).

### Directive 4: Single Canonical License
- The master license is `LICENSE.md` in the repository root (MIT License).

### Directive 5: Strict Terminology Privacy
- **Never disclose, use, or write the term "Antigravity" paired with "Engineering" anywhere** across documentation, codebase, commits, responses, artifacts, or metadata.

### Directive 6: Mandatory Development Logging (`logs/` Folder)
- **Always maintain proper log (`*.log`) files during development** inside a separate, dedicated `logs/` folder at the project root (`logs/dev.log`, `logs/test.log`, `logs/server.log`, `logs/error.log`).
- Never dump unorganized log files or test outputs in the root directory or source folders.
- Ensure all sensitive credentials, API keys, and personal data (PII) are strictly sanitized/redacted prior to writing to `logs/*.log`.
- Keep the `logs/` directory tracked in git via `logs/.gitkeep` while ignoring individual `logs/*.log` files in `.gitignore`.

### Directive 7: Pre-Prompting Domain Knowledge & System Design Synthesis (Before Step 5 / First Prompting)
- **Before executing Step 5 (First Prompting in SDD-TDD)** or the initial planning prompt in Vibe-Coding, ensure deep domain knowledge (industry vocabulary, business rules, regulatory standards) and comprehensive system design (HLD/LLD, data flow, entity relationships) are established.
- **AI Agent Consultation Protocol:** If domain knowledge or system design blueprints are not available manually, the developer **MUST ask the AI agent** to explain and formulate the overall system design, component boundaries, and domain taxonomy during the pre-planning phase.
- **First Prompt Integration:** The synthesized domain knowledge and system design must be explicitly integrated into Prompt 1 so the agent models architecture before any code or specifications are scaffolded.

### Directive 8: Staged Web App Development (Frontend-First Verification & Progressive Hardening)
- **For website and web application development, do NOT try to build all features at once.**
- Development must strictly proceed through progressive stages:
  1. **Stage A — Frontend-First Development & Sensory/Interactive Demo:** Develop the frontend first (UI components, styling, responsive layouts, mock/client-side state, and interactive controls). Run a live demo (`/run-ca-agent`) and ensure design, layout, functionalities, and features are completely verified and approved on screen.
  2. **Stage B — Backend Integration & Persistence:** Only after the frontend demo run is verified and working properly, implement backend API endpoints, persistent database models, migrations, and transactional business logic.
  3. **Stage C — Authentication, Security & Permissions:** Implement authentication guards, RBAC/ABAC authorization, Row-Level Security (RLS), input validation, and CSRF/rate-limiting protections.
  4. **Stage D — Testing, Production Readiness & Maintenance:** Execute full automated test suites (unit, integration, contract, E2E), performance optimization, CI/CD verification gates, error tracking, and maintenance runbooks.

### Directive 9: Proactive Next-Move & Developer Choice (Chat & All Teams)
- Whenever giving suggestions or finishing a step in chat (including across `Teams 1–14`), proactively offer **either** the **Best Next Move (Recommended)** for the project (exact command, file, or action), **Developer's Choice** options, **or both** together so the developer can accept the optimal next step or choose their own path.
- **Just-In-Time (JIT) Prompt Suggestions:** Immediately after activating any of the 3 frameworks or `ca-skills-guide` (`/activate-ca-agent` / `activate.py`), and during universal project scope prompting, `/plan-ca-agent`, `/plan`, or whenever a developer writes a short/ambiguous prompt, pastes a long/unstructured prompt, or invokes any `/*-ca-agent` command: **understand the project topic first**, process any developer-provided references (links, images, files, documents, web search references), check/install `grill-me` if missing (`npx skills add mattpocock/skills --skill grill-me`) and trigger `grill-me` during planning, and use `.agents/skills/prompt-builder/SKILL.md` + `docs/prompts.md` to offer scope-matched prompt suggestions (ChatGPT, Claude XML, Prompt Builder patterns) with step justifications while always letting the developer use their own prompt.

### Directive 10: Universal DeepMind-Grade Agentic Capabilities (Any Brain)
- **Brain-Agnostic Reasoning & Thinking Budgets:** Route reasoning effort (`low` -> intake/dashboard, `medium` -> UI/feature coding, `high` / `deep-think` -> `/plan-ca-agent`, `/tdd-ca-agent`, `/security-audit-ca-agent`, `/verify-ca-agent`) across **Google Gemini** (Thinking / Deep Think), **Anthropic Claude** (Extended Thinking), **OpenAI GPT/o-series** (`reasoning_effort`), **xAI Grok**, **Amazon Nova**, **Cohere**, and **open-weight models** (**DeepSeek**, **Qwen**, **Kimi**, **Mistral**, **Llama**, **Gemma**, **GLM**, **NVIDIA Nemotron**, **Microsoft Phi**) via Ollama, vLLM, SGLang, LM Studio, TensorRT-LLM, or OpenRouter.
- **Multi-Modality (`NLP` / `LLM` / `VLM` / `MLLM` / `VVLM`):** Route screenshot, diagram, audio, and video inspection to `VLM`/`MLLM`/`VVLM` models when available, with Playwright/DOM accessibility-tree fallback for text-only LLMs.
- **Context/Prompt Caching, Grounding & Code Execution:** Reuse prefix/context caching for `AGENTS.md` and `docs/features/`, enforce `[VERIFIED: <source>]` grounding for domain/business research, and sandbox code execution.
- **Cognitive Loops, Domain/Business Research & Orchestration:** Apply Keyword/Intent Extraction, Tree-of-Thought planning, Actor-Critic verification, Scoped Episodic Memory (`docs/memory.md`), domain/business alignment (`docs/domains/*.md`, `docs/prd.md`), and Antigravity/ADK subagent/workflow delegation (`invoke_subagent`, `define_subagent`, `run_workflow`, `swarm` when requested, MCP).

### Directive 11: Minimum Necessary Complexity (Prevent Overengineering)
- **MNC Philosophy & Decision Hierarchy:** Follow `YAGNI`, `KISS`, pragmatic `DRY`, and pragmatic `SOLID` (`docs/minimum-necessary-complexity.md`). Prioritize strictly: `Correctness > Simplicity > Maintainability > Performance > Scalability > Extensibility`.
- **Mandatory 3-Question Rule:** Before proposing any new component, library, agent, abstraction layer, or service, verify: *(1) Necessity* (which requirement demands it?), *(2) Justification* (what measurable problem does it solve?), and *(3) Complexity* (is there a simpler alternative?). Reject unjustified complexity.
- **8-Point Overengineering Audit:** Before completing `/review-ca-agent` or `/verify-ca-agent`, pass the `0/8` -> `8/8` Overengineering Audit without compromising correctness, security, or required tests.
- **Frontend Design Exception (Developer Choice):** In the **Frontend Design phase** (`/frontend-design-ca-agent` / UI/UX design—where visual richness, 3D spatial depth, interaction, motion, and atmosphere naturally introduce complexity), MNC is **not mandatory**. Before applying MNC in Frontend Design, ask the developer—briefly informing them (strictly according to design scope, nothing else) **how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design**—or apply only when the developer explicitly instructs.

### Directive 12: Anti-AI-Slop & Engineering Quality
- **Substance Over Presentation (`docs/rules.md` §17, `andrej-karpathy-skill`):** Never produce generic AI intros/conclusions, filler, buzzwords, or fabricated benchmarks/APIs/references. Challenge weak requirements and questionable assumptions directly.
- **Practical Trade-Offs:** Distinguish MVP, production, and future scale; justify every recommended tool, library, or pattern with concrete trade-offs, failure modes, and operational costs.
- **6-Question Final Quality Gate:** Before delivering any response or implementation, verify: *(1)* it answers the actual problem, *(2)* every recommendation is justified, *(3)* nothing is generic/repetitive/exaggerated, *(4)* no complexity lacks measurable benefit, *(5)* an experienced engineer can use it directly, and *(6)* uncertainties, limitations, and trade-offs are explicit.

---

## 3. Collision-Free Slash Commands (13 Vibe · 21 SDLC · 36 ADLC+Team)

All custom slash commands carry the `-ca-agent` namespace to guarantee zero collisions with IDE-reserved tokens:

| Slash Command | File Location | Operational Scope |
|---|---|---|
| `/activate-ca-agent` | `.agents/commands/activate-ca-agent.md` | Activates and syncs all `13` Vibe, `21` SDLC, or `36` ADLC+Team commands, skills, runtime configs, and JIT hooks for the current IDE. |
| `/plan-ca-agent` | `.agents/commands/plan-ca-agent.md` | Deep web research, domain-scope pruning, feature selection, and Task-Tracker Gate #1. |
| `/reverse-engineering-ca-agent` | `.agents/commands/reverse-engineering-ca-agent.md` | Clean-room Reverse Engineering Architect (REA) workflow (`Observe → Analyze → Deconstruct → Reconstruct → Validate`) with `clean-room-bla` gates, adversarial BLA analysis, and `docs/provenance.md`. |
| `/system-design-ca-agent` | `.agents/commands/system-design-ca-agent.md` | Dedicated System Design & Architecture (DDD, 17-Pillar, editorial 2D SVG via `diagram-design`) → Gate #2. |
| `/frontend-design-ca-agent` | `.agents/commands/frontend-design-ca-agent.md` | Dedicated Frontend Research Team (Golden Rules, 2–3 concepts, Landing/Home/Login/Dashboard, seed prototype) → Gates #3/#4. |
| `/backend-design-ca-agent` | `.agents/commands/backend-design-ca-agent.md` | Dedicated Backend / BaaS Design (API contracts, DB schema, AuthN/AuthZ, RLS) → Gate #5. |
| `/run-ca-agent` | `.agents/commands/run-ca-agent.md` | Documented local startup and runtime verification; reports observed URLs. |
| `/tdd-ca-agent` | `.agents/commands/tdd-ca-agent.md` | Red-Green-Refactor test-driven implementation cycle; requires approved spec version and failing tests. |
| `/testing-ca-agent` | `.agents/commands/testing-ca-agent.md` | Targeted test suite execution and failure reporting without altering application code. |
| `/implement-ca-agent` | `.agents/commands/implement-ca-agent.md` | Scope-restricted feature implementation adhering strictly to approved specifications. |
| `/review-ca-agent` | `.agents/commands/review-ca-agent.md` | Pre-commit diff, lint, and security review to prevent unauthorized changes and secret leaks. |
| `/verify-ca-agent` | `.agents/commands/verify-ca-agent.md` | Objective quality gate verification against specifications and acceptance criteria. |
| `/spec-check-ca-agent` | `.agents/commands/spec-check-ca-agent.md` | Feature spec traceability and criteria check across `docs/features/` (Flat or Modular). |
| `/task-ca-agent` | `.agents/commands/task-ca-agent.md` | Atomic task execution and contract enforcement for isolated units of work. |
| `/security-audit-ca-agent` | `.agents/commands/security-audit-ca-agent.md` | SAST, secret leak, and dependency audit across the repository. |
| `/release-check-ca-agent` | `.agents/commands/release-check-ca-agent.md` | Final production gate and evidence-based ship/no-ship decision. |
| `/change-request-ca-agent` | `.agents/commands/change-request-ca-agent.md` | Formal change impact assessment and spec revision before modifying approved code. |
| `/handoff-ca-agent` | `.agents/commands/handoff-ca-agent.md` | Verifiable engineering handoff report generation for team transfers. |
| `/dashboard-ca-agent` | `.agents/commands/dashboard-ca-agent.md` | Launches and verifies the live In-IDE Project-Manager-Dashboard (`:4400` / `:4002` for Vibe-Code; `:4200` / `:4000` for SDLC; `:4300` / `:4100` for ADLC). |
| `/errorlogs-ca-agent` | `.agents/commands/errorlogs-ca-agent.md` | Structured runtime error and diagnostic log analysis. |
| `/gitlogs-ca-agent` | `.agents/commands/gitlogs-ca-agent.md` | Commit history and git traceability validation against authorized task IDs. |
| `/team-ecosystem-ca-agent` | `.agents/commands/team-ecosystem-ca-agent.md` | *(ADLC / `adlc-framework/` only)* Orchestrates the optional 14-team `agentic-team-ecosystem` skill step by step across SaaS, E-commerce, Brand, Software, App, ML/DL/DS, CV, and OS builds. |
