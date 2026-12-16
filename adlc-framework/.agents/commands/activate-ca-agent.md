---
description: "Bootstrap and verify all ADLC *-ca-agent commands, IDE adapters, logs/ hygiene, and docs after copying or renaming the framework."
argument-hint: "[optional flags, e.g. --ides antigravity,claude | --no-prune | --install-git-hooks]"
---

# /activate-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![ADLC 1-in-2 Single Workflow 3D Stack](../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Zero-friction, idempotent workspace activation after copying or renaming `adlc-framework/` to a new project folder. Triggered immediately when the Developer types **`activate`** (one-word chat prompt), **`activate ca agents`**, or **`/activate-ca-agent`** in chat.

## When to run

**MUST** invoke immediately when the Developer types **`activate`**, **`activate ca agents`**, or **`/activate-ca-agent`** in chat after renaming the codebase, or before starting Step 1 on a newly copied workspace.

## Inputs

- Workspace root containing `AGENTS.md`, `.agents/`, `docs/`, `logs/`, and `scripts/init_project.py`.

## Procedure

1. **Detect Workspace & `logs/` Hygiene:**
   - Confirm the workspace root name (e.g., `my-project/`) and verify `logs/.gitkeep` exists (creating `logs/` if missing).
2. **Sync Active IDE Adapter (Idempotent `.py` Runner):**
   - Run `python scripts/init_project.py --ides auto` (or pass `--ides <active-ide>`, e.g., `--ides antigravity`, `--ides claude`, `--ides codex`; preserves `.agents/`, `AGENTS.md`, and all existing `docs/`, syncs only the active/detected IDE, prunes unused IDE adapters unless `--no-prune` is passed, and only creates Prettier/ESLint/pre-commit configs if declared in `package.json` or opted in via `--install-git-hooks` / `--with-runtime-configs`). Pass `--ides all` only when multi-IDE adapters are explicitly desired.
3. **Validate Docs, Specs & Manifest (Self-Resolve Errors):**
   - Run `python scripts/check_docs.py` and `python scripts/manifest.py --check`.
   - **Self-Healing Rule:** If any error occurs during `init_project.py`, `check_docs.py`, or `manifest.py --check`, resolve it yourself automatically (e.g., create missing `logs/.gitkeep`, sync adapters, repair runtime configs) and re-run until all checks pass.
   - **Skill Trigger:** Load `documentation-sync` (`.agents/skills/documentation-sync/SKILL.md`) if docs need alignment, and optionally `workflow-deployment-guider` (`.agents/skills/workflow-deployment-guider/SKILL.md`) for intake guidance (resolve via `python scripts/resolve_skills.py --command /activate-ca-agent`).
4. **Optional Sample Cleanup & Git Hook Inquiry (Non-Blocking):**
   - Keep sample specs (`docs/features/001-example-feature`, `002-student-enrollment.md`) by default; if present, mention in 1 line that the developer can run `python scripts/init_project.py --clean-samples --install-git-hooks` anytime.
5. **Announce "Your codebase is ready!", Check `grill-me`, & Start JIT Prompt Suggestion:**
   - Announce clearly: **"Your codebase is ready! Now you can develop like this:"**
   - Show the active `32` `*-ca-agent` slash commands (`18` canonical + `14` team), `/dashboard-ca-agent` (`http://127.0.0.1:4300`), and recommend `/team-ecosystem-ca-agent` or `/plan-ca-agent` as the next step.
   - **Check & Install `grill-me` (If Missing or Not Installed):** Check if `grill-me` (or `mattpocock-skills` / `grilling`) is installed in the developer's system/workspace (user/workspace skills directory, `~/.claude/skills/grill-me`, `~/.gemini/config/plugins/mattpocock-skills/skills/grilling`). If missing or not installed, offer/run (with developer consent) `npx skills add mattpocock/skills --skill grill-me` (or IDE plugin `mattpocock-skills`), keeping `requirements-analysis` as the built-in fallback.
   - **Start `## JIT Prompt Suggestion & Reference`:** Immediately invoke `.agents/skills/prompt-builder/SKILL.md` + `docs/prompts.md` — **understand/confirm the project topic first** (from repo context, `docs/product.md`, or 1 concise question if unknown), ingest any provided references, and present a topic- and scope-matched starter **JIT Prompt Suggestion Card** (Option A / Option B / Option C) for universal project scope prompting, `/plan-ca-agent`, or `/plan`.

## Ecosystem Team Mapping (Optional JIT)
- **Step & Team:** `Step 0` → **Team 14** (`/team-14-ca-agent`) | **Playbook:** `.agents/skills/agentic-team-ecosystem/references/01-hierarchy-and-auto-triggers.md`
- **Best Git Reference (Rank #1):** [`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official) (`Tier 1`)

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###` / `AGENT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions

**MUST** stop if `scripts/init_project.py`, `check_docs.py`, or `manifest.py --check` reports errors.