# Changelog

All notable changes to **Agentic-SDD-Vibe** (`vibe-code-framework/`, `sdlc-framework/`, `adlc-framework/`, and `ca-skills-guide/`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.3.0] - 2026-12-17

### Added
- **Clean-Room Reverse Engineering Architect (`/reverse-engineering-ca-agent`):**
  - Added `/reverse-engineering-ca-agent` command and workflow across `vibe-code-framework/`, `sdlc-framework/`, `adlc-framework/`, and `ca-skills-guide/` (`13` Vibe / `21` SDLC / `36` ADLC commands), plus `docs/PROVENANCE-TEMPLATE.md`, `clean-room-bla` reference guides, and expanded `scripts/check_bla.py` validation.
- **Dashboard Prompt Optimizer & JIT Prompt Builder Upgrades:**
  - Added `project-dashboard/backend/src/services/promptOptimizer.ts` and `tests/promptOptimizer.test.ts` across all three frameworks, integrated into `chatOrchestrator.ts` and `contextGraph.ts`.
  - Updated `prompt-builder`, `JIT-PROMPT-BUILDER.md`, `docs/prompts.md`, `mnc-guardrail`, and `skill-triggers.json` across all three frameworks and `ca-skills-guide/`.

### Changed
- **Test, Bundle, Manifest & Release Sync:**
  - Updated `project-dashboard/backend/tests/api.test.ts` command-count assertions (`13` Vibe / `21` SDLC / `36` ADLC) and `ca-skills-guide/tests/test_ca_skills_guide.py` + `references/commands-and-skills-catalog.md`.
  - Rebuilt `ca-skills-guide/bundles/` (`121` files) and regenerated `MANIFEST.json` across `vibe-code-framework/`, `sdlc-framework/`, and `adlc-framework/`.
  - Bumped all framework `package.json`, `README.md`, `docs/index.html`, `llms.txt`, and `llms-full.txt` metadata to `v3.3.0`.

## [3.2.0] - 2026-12-16

### Added
- **Frontend Architecture, Performance, SEO/GEO & Production Gates (`004-design-guide` Parts 21, 23–26):**
  - Updated `ui-ux-design-expert`, `ui-fidelity-review`, `performance-profiler`, `release-validator`, `FRONTEND-DESIGN-BLUEPRINT.md`, `docs/design-patterns.md`, `docs/design.md`, `docs/performance.md`, `docs/developer-resources.md`, `/frontend-design-ca-agent`, `/team-3-ca-agent`, `agentic-team-ecosystem` references (`02`, `03`, `07`, `08`), `external-skills-registry.json`, `domain-scopes.json`, `scripts/external_skills.py`, and `guides/*-External-Skills-Guide.md` across `vibe-code-framework/`, `sdlc-framework/`, `adlc-framework/`, and `ca-skills-guide/` with developer-supplied reference priority, explicit external skill briefing/permission prompts, SCSS 7-layer vs. Tailwind policy, single-owner animation orchestration, Core Web Vitals & Lighthouse 4-category targets, Technical SEO/GEO/AEO/AIO gates, and 14-point cross-page consistency & global loading rules.

### Changed
- **Editorial 2D Diagrams, Bundle & Manifest Sync:**
  - Updated `scripts/generate_3d_diagrams.py`, `docs/diagrams/*.svg`, and `docs/diagrams/gallery.html` across root and all three frameworks.
  - Rebuilt `ca-skills-guide/bundles/` (`117` files) and regenerated `MANIFEST.json` across `vibe-code-framework/` (`334` files), `sdlc-framework/` (`380` files), and `adlc-framework/` (`434` files).

## [3.1.0] - 2026-12-16

### Added
- **Universal `readme-architect` Skill & Documentation Standard:**
  - Added `readme-architect` across `vibe-code-framework/`, `sdlc-framework/`, `adlc-framework/`, and `ca-skills-guide/` (with `docs/readme-guide.md`) and wired it into `documentation-sync`, `/handoff-ca-agent`, `/release-check-ca-agent`, and `/verify-ca-agent`.
- **Contemporary Web Design Intelligence (`004-design-guide` Part 22):**
  - Expanded `ui-ux-design-expert`, `ui-fidelity-review`, `FRONTEND-DESIGN-BLUEPRINT.md`, `docs/design-patterns.md`, `/frontend-design-ca-agent`, `/team-3-ca-agent`, and `02-discovery-design-dev-teams.md` with the 13-Step Creative Decision Process, 8-role Hyper-Color architecture, 5-category Visual Effects, 4-level Transitions (11-property spec), Brand Identity (10 touchpoints + Logo-Removed Recognizability Test), Non-Repetitive Section Composition, 8-point Custom Component Spec, and 10-question Part 22 Visual Design Validation across all three frameworks and `ca-skills-guide/`.

### Changed
- **Active-IDE Auto-Detection & Unused-IDE Pruning (`--ides auto`):**
  - Defaulted `init_project.py`, `activate.py`, `sync_ide.py`, `/activate-ca-agent`, `AGENTS.md`, `GEMINI.md`, `session_start.py`, and all `README.md` guides to `--ides auto` (detecting the active IDE, pruning unused IDE folders/files unless `--no-prune`, and generating `.prettierrc`, `.eslintrc.json`, `.editorconfig`, and `.pre-commit-config.yaml` only when declared in `package.json` or opted in via `--with-runtime-configs` / `--install-git-hooks`).
- **Workflow & Manifest Sync:**
  - Synced `.agents/workflows/` parity in `sdlc-framework/` and `vibe-code-framework/`, updated `ca-skills-guide/README.md` bundle counts (`116` unique files; `12`/`20`/`35` commands and `23`/`27`/`31` skills), and bumped all framework `package.json` manifests to `3.1.0`.

## [3.0.0] - 2026-12-15

### Added
- **Tri-Framework Separation (`Agentic-SDD-Vibe`):**
  - **`vibe-code-framework/` (Vibe-Coding Only):** Lightweight Stage A Frontend-First Sensory Demo (`:3000`, `12` optional `*-ca-agent` commands, `22` skills, `:4400`/`:4002` dashboard; prototypes & learning only).
  - **`sdlc-framework/` (Full SDLC — 1-in-2 Workflow):** Deterministic software development (`docs/features/`, Stage A `:3000` + `APPROVED` spec lock + Red-Green-Refactor TDD, `20` mandatory `*-ca-agent` commands, `26` skills, `:4200`/`:4000` dashboard).
  - **`adlc-framework/` (Full Orchestration ADLC):** Standalone framework for autonomous AI agents, `AGENT-###` contracts (`docs/agents/`), 14-team `agentic-team-ecosystem` (`35` commands, `30` skills), Golden/Trajectory/Red-Team evals, Forward Deployed Engineering (FDE), OWASP LLM/Agentic Top-10 security (`scripts/ai_security_check.py`), and `:4300`/`:4100` dashboard.
- **Portable Unified Skill Suite (`ca-skills-guide/`):**
  - Self-contained, zero-dependency Python `3.9+` skill suite (`activate.py`, `sync_ide.py`, `doctor.py`, `build_bundle.py`) supporting `auto`, `vibe`, `sdlc`, and `adlc` modes across Antigravity, Claude Code, Cursor, Windsurf, Codex, and GitHub Copilot.
  - Deduplicated `ca-skills-guide/bundles/` (`111`+ unique assets: `12`/`20`/`35` commands, `22`/`26`/`30` skills, templates, `domain-scopes.json`, `external-skills-registry.json`, and `hooks.json`) with `unittest` coverage.
- **Separated Staged Design Commands (`12` Vibe / `20` SDLC / `35` ADLC):**
  - Added `/system-design-ca-agent` (HLD/LLD, DDD, 17-Pillar architecture, `cathrynlavery/diagram-design` editorial 2D SVGs), `/frontend-design-ca-agent` (Golden Rules of Design, 2–3 explored directions, MotionSites.ai / Mobbin / Dribbble / Pinterest / Awwwards inspiration, `heydamir/unslop` anti-AI-slop rules, Public Landing / Home / Login / Dashboard blueprints, seed-data prototype), and `/backend-design-ca-agent` (API contracts, DB schema, BaaS rules, RBAC/RLS) across `vibe-code-framework/`, `sdlc-framework/`, `adlc-framework/`, and `ca-skills-guide/`.
- **Architecture, DDD, Self-Improving Harness & CSS Craft Skills:**
  - Synced `domain-driven-design`, `system-design-architect`, `harness2-self-improving`, and `ui-ux-design-expert/references/07-css-craft-hacks.md` across all three frameworks and `ca-skills-guide/`.
- **Permission-Gated External Skill Installer & Domain-Scope Pruning:**
  - Added `.agents/skills/external-skills-registry.json` and `scripts/external_skills.py` (`check`, `request-install`, `install --approved`) for `diagram-design`, `vercel-agent-skills`, `astryx`, `21st-dev`, `claude-frontend-design`, `modern-web-guidance`, `awesome-design-skills`, `ui-ux-pro-max`, `impeccable`, `emil-design-eng`, and `grill-me`.
  - Added `.agents/domain-scopes.json` and `scripts/prune_domain_scope.py` to categorize requirements/files by domain (`saas-webapp`, `ecommerce-brand`, `website-landing`, `software-app`, `ai-agents-rag`, `ml-llm-cv`, `os-systems`) and prune irrelevant domain assets in universal projects.
- **Minimum Necessary Complexity (MNC), Reasoning, Routing & Task Tracking:**
  - Added `mnc-guardrail` skill and `docs/minimum-necessary-complexity.md` (3-Question Rule & 8-Point Overengineering Audit) across all three frameworks and `ca-skills-guide/`.
  - Added `scripts/check_reasoning.py`, `scripts/route_model.py`, `scripts/task_tracker.py`, and Stage-D deployment templates (`Dockerfile`, `docker-compose.yml`, `smoke_check.py`) across all three frameworks and `ca-skills-guide/`.
  - Added `COMPLETE-STEP-BY-STEP-GUIDE.md` covering all 3 frameworks and `ca-skills-guide/` end-to-end.
- **Agent Capabilities, Clean-Room BLA, Design Blueprints & Evals:**
  - Added `clean-room-bla` skill and `scripts/check_bla.py` across all three frameworks.
  - Added `deepmind-agent-capabilities` skill and `docs/agent-capabilities.md` across all three frameworks.
  - Added `.agents/templates/FRONTEND-DESIGN-BLUEPRINT.md` and `ui-ux-design-expert/references/` (`01`–`07`) across all three frameworks, plus dashboard theme token and `HomePage.tsx` refinements.
  - Added `adlc-framework/evals/` and `adlc-framework/scripts/run_agent_evals.py` for automated agent evaluation.

### Changed
- **Editorial 2D SVG Diagram Migration (95 Diagrams):**
  - Converted all 95 Mermaid diagrams across root, `vibe-code-framework/`, `sdlc-framework/`, `adlc-framework/`, and `ca-skills-guide/` into `diagram-design` editorial 2D SVGs.
- **One-Word Chat Activation & State File Rename:**
  - Enabled one-word `activate` in chat and defaulted `--ides all` across all three frameworks and `ca-skills-guide/`.
  - Renamed `.sdd-vibe.json` to `.adlc-sdlc-vibe.json` (with legacy read-fallback), added runtime-only config generation (`.prettierrc`, IDE adapters only when required), activated JIT hooks/skill resolution during activation, and fixed `manifest.py --check` & `check_docs.py` for universal/renamed projects.
  - Updated `/plan-ca-agent` (working JIT `prompt-builder`, Task-Tracker Gate #1), `/change-request-ca-agent` (mid-flight `add-feature` / `modify-feature`), and `/implement-ca-agent` (staged gates + opt-in Git/GitHub).
- **Root, CI & AEO Sync:**
  - Updated `README.md`, `GEMINI.md`, `docs/index.html`, `llms.txt`, `llms-full.txt`, `.github/scripts/check_framework_parity.py`, `.github/scripts/sync_frameworks.py`, `.github/workflows/frameworks-ci.yml`, and hardened `.gitignore` across all frameworks.

## [2.2.0] - 2026-12-03

### Added
- **Advanced & Grounded Project Chat (`project-dashboard`):**
  - **Live Context Graph & Universal Project History (`contextGraph.ts`, `projectHistory.ts`):** Answers natural-language and `/history` / `/search` / `/changelog` / `/decisions` queries across *any* registered local repository (`repoPath`), including git commit/pickaxe/contributor history and DB updates/meetings.
  - **Citation & Hyperlink Guard (`citationGuard.ts`):** Verifies `[VERIFIED: path#Lline]` and commit hashes against the workspace, blocks unsafe `javascript:` / `data:` links, and resolves clickable hyperlinks (in-app File Preview Modal, remote commit URLs, and dashboard routes).
  - **Hybrid Chat Orchestrator & Intent Gate (`chatOrchestrator.ts`):** Routes `@architect`, `@tdd`, `@security`, `@reviewer`, `@debugger`, and `@team-1..14`; presents interactive **Intent & Ambiguity Gate** cards before queueing to `docs/dashboard-inbox.md`; and supports **Deterministic Local**, **`AGENT_CLI_CMD`**, and env-backed **LLM API** modes.
  - **Hide / Show & Expandable Studio Chat UI (`ProjectChatPanel.tsx`, `ChatMessageCard.tsx`, `AppShell.tsx`, `SettingsPage.tsx`):** Persisted Hide/Show toggle with a topbar **Show Chat** pill, expandable Studio Chat Drawer, Universal Project scope selector, `/` & `@` autocomplete, and Project Chat Engine settings.
- **External Skills Registry (`07-curated-external-skills-registry.md` & `SDD-Vibe-External-Skills-Guide.md`):** Added Tier 1 [`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills) reference for Stitch MCP UI skills.
- **IDE/CLI Protocol Sync:** Added `CHAT_THREAD_ID`, `INTENT_GATE_CONFIRMED`, and `VERIFIED_CITATIONS` to `DEVELOPER-INTENT-BRIEF.md` and `AGENT-TASK-CONTRACT.md`, and surfaced `pending_inbox_count` in `scripts/hooks/session_start.py`.

## [2.1.0] - 2026-11-29

### Added
- **Curated External Skills, Plugins & MCP Registry (`SDD-Vibe-External-Skills-Guide.md` & `07-curated-external-skills-registry.md`):** Added `Rank`, `Tag` (`Skill`, `Plugin`, `MCP`), and verified `GitHub Stars` across all entries, plus new references (`paperclip`, `vercel-labs/skills`, `Context7` MCP, `21st` MCP, `open-code-review`, `Claude-BugHunter`, `OpenManus`, `Watermelon UI`, `agentic-ai-starters`, `elephant-goldfish-model`, `claude-code-setup`, `unslop`, `ai-design-skills`, `logo-design`, `pixelfx`, `Agent-Reach`, and `100x-engineer-skill`).
- **Project Memory Enforcement (`session_start.py` & `handoff-ca-agent.md`):** `SessionStart` hook now verifies and surfaces `docs/memory.md`, and `/handoff-ca-agent` requires reading and updating `docs/memory.md` (Global Verified State + Related-Agent Memory Lanes).
- **Post-Planning `docs/*.md` Handoff (`/plan-ca-agent`):** Added mandatory post-planning checklist enforcing `NNN-` numbering on both Flat and Modular feature specs, `INDEX.md`/`spec.md`/`task.md`/`memory.md` reconciliation, and `check_docs.py` + `manifest.py` verification.
- **GitHub `README.md`, Release Versioning & `.md`/`.txt` Standards (`docs/devops.md` §10 & `documentation-sync`):** Codified rules for professional `README.md` presentation, visual clarity assets (diagrams/images/optional demo videos), synchronized release versions, and `.md`/`.txt` formatting compliance.

## [2.0.0] - 2026-11-27

### Added
- **Unified 1-in-2 Single Workflow (`SDD-Vibe-Framework/`):** Combined Vibe-Coding's frontend-first sensory demo (`:3000`) with formal Spec-Driven Development and Red-Green-Refactor TDD.
- **18 Collision-Free `-ca-agent` Slash Commands & 18 Agent Skills:** Including `/activate-ca-agent`, `/team-ecosystem-ca-agent` (14-team `agentic-team-ecosystem`), and deepened domain-specific skill workflows.
- **In-IDE Project-Manager-Dashboard (`:4200`):** Zero-dependency local telemetry mission control with live SSE streaming, AC contract engine, HEAD commit pinning, active task prioritization, and token telemetry.
- **Automated Quality & Security Gates:** `check_docs.py`, `manifest.py`, `run-tests.js` (including fixture-driven behavioral parser tests), ESLint/Prettier configs, and Gitleaks secret scanning in CI.
- **Open-Source Community Standards:** Added `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md`, `SECURITY.md`, GitHub Issue/PR templates, and template repository onboarding.
