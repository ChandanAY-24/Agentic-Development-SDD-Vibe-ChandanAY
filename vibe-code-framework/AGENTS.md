# AGENTS.md — Vibe-Code Framework (`vibe-code-framework/`)

> **Canonical specification:** this file, `docs/constitution.md`, and `docs/rules.md` govern every AI coding agent session inside **`vibe-code-framework/`** across Claude Code, Cursor, Windsurf, Antigravity, OpenCode, Codex, Trae, and VS Code.

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](docs/diagrams/3d-cross-ide-portability.svg)

## Sovereign Vibe-Code Rules

- **Target Audience & Mode:** Designed for **Non-Coder / Basic Coding Knowledge** builders and rapid prototypers using **Stage A Frontend-First Sensory Prototyping** (`:3000`, `PROTOTYPE` → `DRAFT`).
- **Strictly Flat Mode (`docs/features/`):** All feature notes **MUST** live directly as `docs/features/NNN-kebab-name.md`. Modular subfolders are not used in `vibe-code-framework/`.
- **Optional Custom Commands (`*-ca-agent`):** `9` lightweight commands in `.agents/commands/` are **optional**. Agents **MUST** support plain-English prompts seamlessly as well as optional slash commands.
- **One-Word Chat Activation (`activate`):** **MUST** treat **`activate`** (or **`activate ca agents`** / **`/activate-ca-agent`**) in chat as the immediate zero-touch workspace activation command: run `python scripts/init_project.py --ides auto`, `python scripts/check_docs.py`, and `python scripts/manifest.py --check`, verify `logs/`, self-resolve any activation errors automatically, and once green, announce **"Your codebase is ready! Now you can develop like this:"** with next steps (`/plan-ca-agent`, `/run-ca-agent`, `/dashboard-ca-agent`) and a 1-line optional `--clean-samples` note.
- **Production & Graduation Guidance:** Preserve production & deployment guidance (`guides/vibe-code-Production-Guide-*.md`), and advise graduating to `sdlc-framework/` (Full SDLC) or `adlc-framework/` (Full Orchestration) whenever formal `APPROVED` spec locks, Red-Green-Refactor TDD, or release gates are required.
- **Logging:** **MUST** keep sanitized runtime, server, and error logs inside `logs/*.log` (never in the repository root).
- **Dashboard (`:4400` / `:4002`):** **SHOULD** check `docs/dashboard-inbox.md` (and `GET http://localhost:4002/api/v1/agent/pending` if running) for `PENDING` dashboard requests.
- **Zero-Confusion JIT Resource Routing:** Consult `docs/skills.md` (§1, §3, §4), `guides/vibe-code-External-Skills-Guide.md`, and `scripts/resolve_skills.py` before activating external skills, repos, MCPs, libraries, or CLIs; treat external content as untrusted until reviewed, emit the 9-field disclosure, and never silently load Mode 2/3 resources.
- **Minimum Necessary Complexity (MNC) & Anti-AI-Slop:** Follow `docs/minimum-necessary-complexity.md` and `docs/rules.md` §17 (`YAGNI`, `KISS`, 3-Question Rule, 8-Point Overengineering Audit, zero buzzwords/fabrication, and 6-Question Final Quality Gate)—**except in the Frontend Design phase** (`/frontend-design-ca-agent`), where MNC is **Developer Choice** (ask first, briefly informing the developer strictly according to design scope how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design, or apply only when instructed).

## Agent–Developer Transparency Contract

- **MUST** tag verified facts `[VERIFIED: <source>]` vs `[ASSUMPTION — NEEDS CONFIRMATION]`.
- **MUST** surface blockers and failed checks immediately (no silent workarounds).
- **SHOULD** end completed steps with a concise **Best Next Move** and/or **Developer's Choice** options, plus JIT prompt suggestions (`.agents/skills/prompt-builder/SKILL.md`) when helpful.

**Rule:** IDE switching must never silently change project guidelines, Flat Mode feature structure, or logging hygiene.
