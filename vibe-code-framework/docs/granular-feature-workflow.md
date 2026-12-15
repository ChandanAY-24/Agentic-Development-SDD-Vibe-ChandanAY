# Granular Feature Development Workflow (Agent & Developer)

> **Document class:** Controlled process guideline  
> **Framework:** Vibe-Code  
> **Guideline baseline:** 1.0.0  
> **Status:** Approved

<!-- SDD-VIBE-3D-DIAGRAM -->
![Staged Web App Development Pipeline](diagrams/workflow-staged-web-dev.svg)

## Purpose

Define the granular, step-by-step collaboration protocol between the **Developer** and **AI Agents** when planning, specifying, prototyping, testing, implementing, and shipping individual features (`FEAT-###`) in `Vibe-Code`.

## Agent read trigger

**MUST** read or consult this file: Before initiating a new feature specification (`FEAT-###`), breaking down tasks, or coordinating multi-step feature development between the developer and agents.

## End-to-End Granular Loop

![Vibe-Code Granular Feature-by-Feature Workflow](diagrams/granular-workflow-vibe.svg)

## Developer vs. Agent Granular Collaboration Matrix

Every feature moves strictly **one `FEAT-###` at a time** through the following stages:

| Stage | Developer Action | Agent Action | Commands & Canonical Artifacts |
|---|---|---|---|
| **0. Activation Gate** | Type `/` in IDE chat (optional) to verify the 9 `*-ca-agent` slash commands are loaded. | Verify `.agents/commands/*-ca-agent.md` exist before creating or editing any code. | `/activate-ca-agent`, `/plan-ca-agent` |
| **1. Pre-Planning & System Design** | Provide domain rules, business constraints, and user goals (or ask the agent to formulate HLD/LLD). | Execute the 5-step cyclic loop; inspect `docs/system-architecture.md`, `docs/prd.md`, and `docs/design.md`. | `/plan-ca-agent`, `docs/system-architecture.md` |
| **2. Strictly Flat Mode Feature Note** | Author features in **Flat Mode** (`docs/features/NNN-kebab-name.md`). | Scaffold `docs/features/NNN-kebab-name.md` directly (modular folders are not used in Vibe-Code). | `docs/features/FEATURE-TEMPLATE.md`, `playbooks/03-Features-Development.txt` |
| **3. Living Feature Authoring** | Review drafted requirements (`FR-*`, `NFR-*`) and acceptance checks (`AC-FEAT###-##`). | Scaffold `FEAT-###` in `PROTOTYPE` or `DRAFT`, and update `docs/task.md`. | `docs/features/README.md` |
| **4. Frontend-First Sensory Demo** | Interact with live UI on `:3000` and provide conversational vibe-tuning feedback until satisfied. | Build frontend UI and mock/client state first; verify layout and interactions visually. | `/run-ca-agent`, `docs/plan.md`, `docs/prompts.md` |
| **5. Prototype Review & Decision Log** | Record decisions in `docs/decision-log.md`. | Run `/verify-ca-agent` and update `docs/features/NNN-kebab-name.md`. | `/verify-ca-agent`, `docs/decision-log.md` |
| **6. Iterative UI & Feature Polish** | Confirm task scope and review UI diffs. | Implement scoped UI/client-state updates via `/implement-ca-agent` and verify with `/verify-ca-agent`. | `/plan-ca-agent`, `/implement-ca-agent`, `/verify-ca-agent` |
| **7. Verification, Logs & Dashboard** | Monitor progress on the In-IDE Project-Manager-Dashboard (`:4400`). | Maintain sanitized logs in `logs/*.log`; run `/review-ca-agent`, `/verify-ca-agent`, `check_docs.py`, and `manifest.py --check`. Update `docs/task.md` & `docs/error-tracker.md`. | `/dashboard-ca-agent`, `/review-ca-agent`, `/verify-ca-agent`, `/errorlogs-ca-agent` |
| **8. Security & Production Graduation** | Decide whether to keep as prototype or graduate to `sdlc-framework/` for production. | Run `/security-audit-ca-agent`, `/verify-ca-agent`, and `/review-ca-agent`; append Memory Delta to `docs/memory.md`. | `/security-audit-ca-agent`, `/verify-ca-agent`, `/review-ca-agent` |

## Single-Agent vs. Multi-Agent Execution

- **Single-Agent Sequential Mode:** Ideal for Tier 1 and Tier 2 features. The primary agent executes `/plan-ca-agent` → `/implement-ca-agent` → `/verify-ca-agent` on one `FEAT-###` at a time.
- **Multi-Agent Sub-Task Mode:** Ideal for Tier 3 features. Pass exact `FEAT-###` version, task ID, and allowed files via `.agents/templates/AGENT-TASK-CONTRACT.md`, isolate parallel edits, require `.agents/templates/AGENT-COMPLETION-REPORT.md`, and emit a Memory Delta to `docs/memory.md`.

## Evidence and change control

- **MUST** record owner, revision/date, relevant approval reference, and traceable evidence in the applicable project instantiation.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision; route feature behavior through approved versioned specs and `docs/CHANGELOG.md`.
- **SHOULD** keep links to canonical artifacts instead of duplicating definitions.

## Vibe-Code enforcement

- **MUST** complete Step 0 command verification before creating or editing application code.
- **MUST NOT** start a subsequent `FEAT-###` until the current feature's `AC-FEAT###-##` criteria pass all automated tests and living trackers (`docs/task.md`, `docs/features/`, `logs/*.log`) are updated.