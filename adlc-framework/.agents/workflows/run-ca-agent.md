---
description: "Execute documented local startup; report observed URL only if actually provided by runtime output."
argument-hint: "[service or entry point]"
---

# /run-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![ADLC 1-in-2 Single Workflow 3D Stack](../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Execute documented local startup; report observed URL only if actually provided by runtime output.

## When to run

**MUST** invoke only for a task whose intent and permissions match this command.

## Inputs

- **MUST** capture task ID, goal, guideline baseline, applicable approved spec/version, acceptance IDs and allowed files.
- **MUST** identify required tools and human approval for destructive, external or production effects.

## Procedure

1. **MUST** read `AGENTS.md` and the relevant `docs/` source of truth.
2. **MUST** inspect existing artifacts and identify missing approvals or conflicts.
3. **MUST** perform only the approved operation: Start the documented local dev server or entry point (e.g., `npm run dev`, `pnpm dev`, `python -m uvicorn ...`, or `python -m http.server 3000`) as a background process reachable from the user's browser, write sanitized output to `logs/server.log`, and wait/probe until the server is listening and responding.
   - **Skill Trigger:** For Stage A frontend sensory demos, invoke `ui-fidelity-review` (`.agents/skills/ui-fidelity-review/SKILL.md`), `accessibility-auditor` (`.agents/skills/accessibility-auditor/SKILL.md`), and `workflow-deployment-guider` (`.agents/skills/workflow-deployment-guider/SKILL.md`). On runtime errors, invoke `debugging-analyst` (`.agents/skills/debugging-analyst/SKILL.md`).
4. **MUST** verify the live local endpoint responds (e.g., HTTP `200`/`3xx` probe) and capture the exact host/port from runtime output; never invent a URL if startup failed.
5. **MUST** present a **proper clickable local running link** in the response (e.g., `**Local Running URL:** [http://localhost:<port>](http://localhost:<port>)`, plus API/health URL if applicable), along with `logs/server.log` status and the next authorized action.

## Ecosystem Team Mapping (Optional JIT)
- **Step & Teams:** `Step 3` → **Team 3** (`/team-3-ca-agent`) + **Team 4 [UI]** (`/team-4-ca-agent`) | **Playbook:** `.agents/skills/agentic-team-ecosystem/references/02-discovery-design-dev-teams.md`
- **Best Git Reference (Rank #1):** [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) (`Tier 1`)

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###` / `AGENT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions

**MUST** stop on an unauthorized feature, baseline conflict, credential exposure, failed blocking gate, or missing approval.