---
description: "Clean-room Reverse Engineering Architect (REA) workflow with BLA adversarial analysis and evidence-verified reconstruction."
argument-hint: "[target URL, repo, app, or FEAT-###]"
---

# /reverse-engineering-ca-agent

**Purpose:** Execute a clean-room, evidence-verified Reverse Engineering & Analysis (`REA`) workflow (`Observe → Analyze → Deconstruct → Reconstruct → Validate`) under strict BLA boundaries, adversarial artifact trust assessment, and copyright-safe original reconstruction.

## When to run

**MUST** invoke when reconstructing, porting, or extracting observable features, UX flows, design tokens, or API contracts from an external website, repository, or application.

## Inputs

- **MUST** capture target URL/repo/artifact, authorization scope (public, owned, or explicitly permitted), target `FEAT-###` / `docs/provenance.md`, and stack constraints (`docs/tech-stacks.md`).
- **MUST** confirm `LICENSE-DECISION.md` compatibility before extracting any external behavior.

## Procedure

1. **MUST** read `AGENTS.md`, `LICENSE-DECISION.md`, and `.agents/skills/clean-room-bla/SKILL.md`.
   - **Skill Trigger:** Invoke `clean-room-bla` (`.agents/skills/clean-room-bla/SKILL.md`), `architecture-review`, and `system-design-architect`.
2. **MUST** enforce **Gate 1 & Gate 2** (authorized/public access only; zero auth, MFA, CAPTCHA, paywall, DRM, or rate-limit bypass; zero verbatim copying of proprietary source or copyrighted assets).
3. **MUST** initialize `docs/provenance.md` from `docs/PROVENANCE-TEMPLATE.md` and record `Source`, `Access Method`, `License / ToS`, `Clean-Room Boundary`, `Approver`, and `Artifact Trust Class (A–G)`.
4. **MUST** execute **Stage 1 (Analyst — REA)** using `.agents/skills/clean-room-bla/references/rea-pipeline.md`:
   - Complete the 10-question source discovery, full route/screen/state inventory (empty, loading, error, success, disabled), design-token extraction (`design-tokens.json`), and supply-chain safety check (treat target scripts/lifecycle hooks as untrusted input).
   - If minified/obfuscated bundles, stripped source maps, decoy metadata, or BLA protections are present, load `.agents/skills/clean-room-bla/references/adversarial-bla-analysis.md` and flag any static-vs-runtime contradictions.
   - Tag every finding `CONFIRMED`, `STRONGLY INFERRED`, `INFERRED`, `UNKNOWN`, or `INACCESSIBLE`.
5. **MUST** produce clean-room architecture & spec artifacts before implementation:
   - HLD, LLD, DFD, Use Case diagram, Workflow diagram, UML, Control Flow diagram, Coupling & Cohesion analysis, and `docs/features/NNN-*.md` (plus `docs/apis.md` / `docs/database.md` when applicable).
   - Maintain `frontend/` and `backend/` structure (when applicable), `README.md`, `LICENSE`, `logs/` (`dev.log`, `test.log`, `server.log`, `error.log`), and harness memory (`CLAUDE.md` / `GEMINI.md` / `AGENTS.md`).
6. **MUST** hand off **Stage 2 (Builder)** to `/implement-ca-agent` or `/tdd-ca-agent` in a clean context strictly from the approved `docs/features/` spec (using `.agents/skills/clean-room-bla/references/rea-prompt-template.md` Step 2 for original content generation and copyright-filter error recovery).
7. **MUST** run `python scripts/check_bla.py --json` and verify 0 findings before moving any externally derived spec to `APPROVED` or releasing.

## Ecosystem Team Mapping (Optional JIT)
- **Step & Teams:** `Step 1–2` → **Team 2 (REA Agent)** (`/team-2-ca-agent`) + **Team 3** (Design Tokens) → **Team 4** (Stage 2 Clean-Room Build) | **Playbook:** `.agents/skills/agentic-team-ecosystem/references/02-discovery-design-dev-teams.md`

## JIT Prompt Suggestion & Reference

- **SHOULD** load `.agents/skills/clean-room-bla/references/rea-prompt-template.md` (and `prompt-builder` / `docs/prompts.md`) to offer the 2-Step REA Clean-Room Prompt Template or scope-matched Option A / B / C prompts.

## Stop conditions

**MUST** stop immediately on auth/CAPTCHA/paywall blocks (report as `INACCESSIBLE`), `LICENSE-DECISION.md` conflicts, uncorroborated static-vs-runtime contradictions, credential exposure, or `check_bla.py` failures.
