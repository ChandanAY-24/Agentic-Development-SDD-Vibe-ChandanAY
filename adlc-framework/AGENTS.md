# AGENTS.md

> **Canonical specification:** this file, `docs/constitution.md` and `docs/rules.md` govern every AI coding agent session across Claude Code, Cursor, Windsurf, Antigravity, OpenCode, Codex, Trae, and VS Code.

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](docs/diagrams/3d-cross-ide-portability.svg)

- Autonomous, non-interactive agents (e.g. CI, batch runs) **MUST NOT** make speculative changes without human approval.
- An interactive agent working on a task **MUST** stop and ask when an edit touches protected policy (`docs/constitution.md`, `docs/rules.md`, `AGENTS.md`) or when an ambiguity affects architecture, security or data isolation.

**ADLC Contract Rule:** Prompt/tool-loop discovery may iterate in `PROTOTYPE` / `DRAFT` (`docs/plan.md`, `docs/prompts.md`, trajectory sandbox), but production agent behavior, MCP/tool write permissions, and model/prompt pins **MUST** be governed by an `APPROVED` agent contract (`AGENT-###` in `docs/agents/`, indexed in `docs/spec.md`, approval in `docs/approvals/`) and verified via Golden, Trajectory, Rubric, and Red-Team eval gates (`EVAL-AGENT###-##`).

Canonical `.agents/` contracts (`.agents/commands/`, `.agents/skills/`) serve as the universal cross-IDE source of truth; IDEs dynamically configure their own settings at runtime.

## Sovereign Agent Configuration & Commands

- **MUST** treat **`activate`** (one-word chat prompt), **`activate ca agents`**, or **`/activate-ca-agent`** as the immediate zero-touch workspace activation command: run `python scripts/init_project.py --ides auto`, `python scripts/check_docs.py`, and `python scripts/manifest.py --check`, verify `logs/`, self-resolve any activation/doc/sync errors automatically, and once green, announce **"Your codebase is ready! Now you can develop like this:"** with next steps (`/plan-ca-agent`, `/team-ecosystem-ca-agent`, `/dashboard-ca-agent`) and a 1-line optional `--clean-samples` note.
- **MUST** verify custom slash commands (`.agents/commands/*-ca-agent.md`) in the chat dropdown and terminal CLI before creating or altering application code.
- **MUST** maintain proper development log files (`*.log`) during all development, test runs, and debugging inside a separate `logs/` directory.
- **MUST** establish complete domain knowledge and system design before Step 5 (First Prompting); if not manually prepared, ask the agent to formulate system design during planning and integrate it into Prompt 1.
- **MUST** enforce staged web development (Frontend-First): build frontend first, verify design and features completely via interactive demo run (`/run-ca-agent`), then lock formal specs and proceed to TDD backend persistence, security, and maintenance.
- **MUST** check `docs/dashboard-inbox.md` (and `GET http://localhost:4100/api/v1/agent/pending` if running) for `PENDING` dashboard updates/requests before starting work or when running `/implement-ca-agent` or `/task-ca-agent`, develop them per ADLC rules, and mark them `DONE`.
- **MUST** preserve canonical project guidelines, approved specifications, and repository standards.
- **MUST** rely on canonical `AGENTS.md` and `.agents/` as the single source of truth across all coding platforms.
- **MUST** enforce **Minimum Necessary Complexity (MNC)** (`docs/minimum-necessary-complexity.md`): apply the 3-Question Rule before adding new agents, layers, or dependencies and pass the 8-Point Overengineering Audit (`8/8`) before completion—**except in the Frontend Design phase** (`/frontend-design-ca-agent`), where MNC is **Developer Choice** (ask first, briefly informing the developer strictly according to design scope how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design, or apply only when instructed).
- **MUST NOT** assume external tools or uninstalled third-party skills exist.
- **MUST** request approval before modifying process guidelines or enabling external integrations.
- **SHOULD** maintain portability across Claude Code, Cursor, Windsurf, Antigravity, OpenCode, Trae, Codex, and terminal agents.
- **SHOULD** remain **brain-agnostic** across closed-weight and open-weight **NLP, LLM, VLM, and VVLM** frontier models (Gemini, Claude, OpenAI, DeepSeek, Qwen, Kimi, Mistral, Llama, Gemma, GLM) meeting the minimum version, parameter (`>= 14B` Lean / `>= 32B` Standard / `>= 70B` or frontier MoE Full), context (`>= 32K`), and quantization (`>= Q4_K_M` / `FP8`) floors in `docs/model-compatibility.md` (using Playwright/DOM accessibility trees as fallback when running text-only LLMs).
- **SHOULD** **auto-adjust model effort & budget tier** when the Developer has not explicitly set one (`low/lean` for discovery, `dashboard`, `gitlogs`, `activate`, `run`; `medium/standard` for UI/feature implementation; `high/full` for `/plan-ca-agent`, `/tdd-ca-agent`, `/security-audit-ca-agent`, `/verify-ca-agent`, `/errorlogs-ca-agent`), and optimize token telemetry via `scripts/log_telemetry.py` (skipping empty zero-token events and recording `effort` + `cachedTokens`).

## Agent–Developer Transparency Contract

- **MUST** tag every domain/technical claim as `[VERIFIED: <source/file>]` or `[ASSUMPTION — NEEDS CONFIRMATION]`; never present guesses as verified facts.
- **MUST** enforce **Anti-AI-Slop & Engineering Quality** (`docs/rules.md` §17, `andrej-karpathy-skill`): no buzzwords/filler/fabrication, challenge weak requirements, distinguish MVP vs. production trade-offs, and pass the 6-Question Final Quality Gate.
- **MUST** complete **Pre-Start Pin-Point Grilling & Domain Research** (`requirements-analysis` / `/plan-ca-agent`) until `0` `CRITICAL` ambiguities remain before generating PRDs, architecture, or feature specs.
- **MUST** follow the **JIT External Engineering Resource Policy** (`docs/skills.md` §1, §3, §4 + `07-curated-external-skills-registry.md`): never pre-load external skills, repos, MCPs, libraries, or CLIs; treat external content as untrusted until reviewed; emit the 9-field disclosure and wait for developer `"yes"` on Mode 2/3 resources.
- **MUST** surface blockers, failed checks, and architectural trade-offs immediately (no silent workarounds) and log decisions in `docs/decision-log.md`.
- **SHOULD** end every suggestion or completed step in chat (including across all `Teams 1–14`) with **either** a concise **Best Next Move** (1 concrete recommended action, command, or prompt tailored to the project's current state), **Developer's Choice** (2–3 clear options when multiple paths are equally valid), **or both** together, so the developer can accept the optimal next step or steer in their own direction.
- **SHOULD** provide **Just-In-Time (JIT) Prompt Suggestions** (`.agents/skills/prompt-builder/SKILL.md` and `docs/prompts.md`) whenever a developer prompt is short/ambiguous, long/unstructured, or invokes any `/*-ca-agent` command—grounded in ChatGPT, Claude XML, and Prompt Builder patterns, strictly matched to active project scope (`docs/product.md`, `docs/tech-stacks.md`, `docs/phases.md`, `docs/spec.md`), with a step justification and non-blocking **Developer Choice** to use their own prompt.

**Rule:** IDE switching must never silently change project specifications, engineering guidelines, testing policies, security controls, or repository structure.