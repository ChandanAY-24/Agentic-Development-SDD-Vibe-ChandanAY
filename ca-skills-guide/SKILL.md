---
name: ca-skills-guide
description: "Portable, all-in-one unified skill for Agentic-SDD-Vibe (Vibe, SDLC, ADLC). Auto-detects project scope, enforces Spec-Driven / TDD / ADLC guardrails, and bootstraps *-ca-agent workflows in any repository with zero dependencies."
---

# Skill: `ca-skills-guide` (Unified Tri-Framework Skill Suite)

**Purpose:** Provide one self-contained, portable skill folder that brings the complete **Agentic-SDD-Vibe** tri-framework system (**Vibe**, **SDLC**, **ADLC**) to **any** repository—greenfield or brownfield, any language or stack—with **zero external dependencies** and **zero errors**.

---

## 1. Activation & Scope Routing

When this skill is triggered (via bare **`activate`** in chat, `activate ca agents`, `/activate-ca-agent`, `/plan-ca-agent`, or any request to set up/follow Vibe, SDLC, or ADLC):

0. **Zero-Touch Auto-Activation (when user types `activate` in chat):**
   - Immediately locate `<skill-dir>/scripts/activate.py` and run `python <skill-dir>/scripts/activate.py --mode auto --ides auto` (or `--ides <active-ide>`, e.g., `antigravity`, `claude`, `codex`; never force `--ides all` unless requested) followed by `python <skill-dir>/scripts/doctor.py`.
   - If any error occurs during activation or `doctor.py` checks, resolve it automatically yourself (e.g., create missing `logs/.gitkeep`, fix `.gitignore`, re-run sync) and re-verify until `0 failures, 0 warnings`.
   - Once verified, announce **"Your codebase is ready! Now you can develop like this:"** with the detected mode, synced commands/skills across IDEs, and immediate next steps (`/plan-ca-agent` or `/plan`).

1. **Check Active Scope:**
   - Read `.adlc-sdlc-vibe.json` (or legacy `.sdd-vibe.json`) in the repo root if present (`mode`: `"vibe" | "sdlc" | "adlc"`).
   - If `.adlc-sdlc-vibe.json` is absent, inspect `AGENTS.md` and `docs/spec.md`, or consult [references/tri-framework-matrix.md](references/tri-framework-matrix.md) to recommend the best mode and run `scripts/activate.py`.
2. **Load Only the Active Scope Reference (Context-Lean):**
   - **Vibe (`vibe`):** Read [references/vibe-scope.md](references/vibe-scope.md) — Stage A Frontend-First Sensory Demo (`:3000`), `PROTOTYPE` → `DRAFT`, `13` optional `*-ca-agent` commands. *(Not for production.)*
   - **SDLC (`sdlc`):** Read [references/sdlc-scope.md](references/sdlc-scope.md) — 1-in-2 Single Workflow, `APPROVED` spec lock, `AC-*` → `TEST-*` Red-Green-Refactor TDD, SAST & release gate, `21` mandatory `*-ca-agent` commands.
   - **ADLC (`adlc`):** Read [references/adlc-scope.md](references/adlc-scope.md) — 4-Phase ADLC, 14-Team Ecosystem, Golden/Trajectory/Red-Team Evals, FDE overlay, AI Security, `36` mandatory `*-ca-agent` commands.
3. **Cross-Reference as Needed:**
   - Commands & Skills: [references/commands-and-skills-catalog.md](references/commands-and-skills-catalog.md)
   - Stack-Specific Setup (Web, API, CLI, Mobile, ML/AI, Monorepo): [references/universal-project-setup.md](references/universal-project-setup.md)
   - Human Run & Activation Guide: [README.md](README.md)
4. **Start JIT Prompt Suggestion & Reference & `grill-me` Check (Post-Activation & Planning):**
   - Immediately after activation (`/activate-ca-agent` or `scripts/activate.py`), check whether `grill-me` (or `mattpocock-skills` / `grilling`) is installed on the developer's system (`.agents/skills/grill-me`, `~/.claude/skills/grill-me`, `~/.gemini/config/plugins/mattpocock-skills/skills/grilling`); if missing or not installed, offer `npx skills add mattpocock/skills --skill grill-me` (with `requirements-analysis` as fallback).
   - **Understand the project topic first** (from the prompt, repo context, or 1 concise question if unknown), process any developer-provided references (links, images, files, documents, web search references), and invoke `prompt-builder` (`bundles/skills/prompt-builder/SKILL.md` + `bundles/templates/JIT-PROMPT-BUILDER.md`) to offer Option A / B / C prompts for universal project scope prompting, `/plan-ca-agent`, or `/plan` (where `grill-me` is triggered during planning).

---

## 2. Four Foundational Directives (Always Enforced)

1. **Never Code Speculatively:** Always read the prompt, analyze impact, check `docs/` (`docs/plan.md`, `docs/spec.md`, `docs/features/`), and align on architecture before writing implementation code.
2. **Pre-Prompting Domain Knowledge & System Design Synthesis:** Establish domain vocabulary, business rules, and HLD/LLD boundaries before scaffolding code.
3. **Dedicated `logs/` Hygiene:** Write runtime, test, server, and error logs only inside `logs/` (`logs/dev.log`, `logs/test.log`, `logs/server.log`, `logs/error.log`), redact PII/secrets, and keep `logs/*.log` in `.gitignore`.
4. **Staged Web/App Development:** Never build all features at once. Progress through **Stage A** (Frontend-First Sensory Demo) → **Stage B** (Backend & Persistence) → **Stage C** (Auth, Security & Permissions) → **Stage D** (Testing, Release & Maintenance).

---

## 3. Portable Tooling Commands (Zero Dependencies)

Run from the host repository root (adjust `<skill-dir>` if placed at `.agents/skills/ca-skills-guide` or `./ca-skills-guide`):

- **Activate / Upgrade Mode (deploys full `13`/`21`/`36` commands, `22`/`26`/`30` skills, templates, runtime configs & `hooks.json`):**
  `python <skill-dir>/scripts/activate.py --mode auto` (or `vibe` / `sdlc` / `adlc`)
- **Permission-Gated External Skill Check:** `python <skill-dir>/scripts/external_skills.py check --surface landing,home,login,architecture`
- **Domain-Scope Auto-Pruning:** `python <skill-dir>/scripts/prune_domain_scope.py --domain <scope> --apply`
- **Sync IDE Commands & Skills:** `python <skill-dir>/scripts/sync_ide.py --ides auto` (or `--ides all` for multi-IDE)
- **Verify Zero-Error Health:** `python <skill-dir>/scripts/doctor.py`
- **JIT Model/Effort Router (Quality-First Token Optimization):** `python <skill-dir>/scripts/route_model.py --command <cmd> --job <job> [--files ...] [--diff-lines N]`
- **Reasoning Adequacy Gate:** `python <skill-dir>/scripts/check_reasoning.py --job <job> --effort-used <effort> [--artifact <path>] --strict`
- **Local `task-tracker/Task-Tracking.xlsx` (Post-Planning / Pre-Design Developer Verification Gate):**
  `python <skill-dir>/scripts/task_tracker.py --root . init` *(created after planning/research, before Design; gitignored; supports Flat, Modular 2.1 & 2.2)*
  `python <skill-dir>/scripts/task_tracker.py --root . verify --task TASK-001 --verdict APPROVED --by "<name>"`
  `python <skill-dir>/scripts/task_tracker.py --root . check-gate --next-step Design --strict`
- **Bundled Assets:** Full deduplicated commands, skills, templates, and hooks live in [bundles/bundle-manifest.json](bundles/bundle-manifest.json).

---

## 4. Response Closing Rule

Whenever finishing a step or giving recommendations, close with **Best Next Move (Recommended)** (exact command or action + why) and/or **Developer's Choice** options, plus **JIT Prompt Suggestion & Reference** (`prompt-builder`) when prompting for project scope, `/plan-ca-agent`, or `/plan`, so the developer stays in full control.
