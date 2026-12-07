# Task

> **Document class:** Living feature/specification  
> **Framework:** SDLC  
> **Guideline baseline:** 1.0.0  
> **Status:** Template; project-specific content requires review

<!-- SDD-VIBE-3D-DIAGRAM -->
![Feature Spec Lifecycle & Change Control](diagrams/flow-feature-lifecycle.svg)

## Purpose

Scoped, traceable units of work.

## Agent read trigger

**MUST** read or consult this file: Before assigning or implementing any feature task.

## Normative sections and rules

### 1. Identity

- **MUST** — Set task ID, owner, status, priority, feature ID and approved spec version.

### 2. Scope

- **MUST** — Record goal, in/out boundaries, allowed files and dependencies.

### 3. Acceptance

- **MUST** — Link requirement/acceptance IDs, expected tests and definition of done.

### 4. TDD

- **MUST** — Require failing test evidence before SDD production implementation.

### 5. Execution

- **MUST** — Record steps, commands actually run, test results, blockers and reviewer.

### 6. Status

- **SHOULD** — Use Backlog, Ready, In Progress, Blocked, Review and Done states.

### 7. Size

- **MUST** — Keep each task small enough for one reviewable pull request; split larger work into dependent tasks.

### 8. Readiness

- **MUST** — Agents start only `READY` tasks whose dependencies are `DONE` and whose acceptance criteria are linked.

### 9. Local `task-tracker/Task-Tracking.xlsx` (Post-Planning / Pre-Design Developer Verification Gate)

- **MUST** — After planning and domain research complete and **before starting the Design phase**, create `task-tracker/Task-Tracking.xlsx` at the project root via `python scripts/task_tracker.py init` (local to the developer codebase only; gitignored via `task-tracker/`).
- **MUST** — Include `Spec_Mode` (`FLAT` | `MODULAR_2_1` | `MODULAR_2_2`), `Module_Name`, `Feature_ID`, `Spec_Path`, `TASK-###` IDs, JIT `Recommended_Model` / `Effort_Level`, `Manual_Verification_Step`, `Developer_Verified` (`PENDING` | `APPROVED` | `CHANGES_REQUESTED`), and `Next_Step_Gate`.
- **MUST** — Update continuously over time (`task_tracker.py update`, `task_tracker.py sync`) and verify `task_tracker.py check-gate --next-step <Stage> --strict` before starting the next step.

## Instantiation template

Copy into the project instantiation (below this section or into a dedicated file) and replace every placeholder. Keep IDs from `docs/requirements-traceability.md`.

```markdown
### TASK-###: [Short title] [BACKLOG] [P2]

| Field | Value |
|---|---|
| Feature | FEAT-### (version x.y.z) |
| Acceptance criteria | AC-FEAT###-##, AC-FEAT###-## |
| Owner | [agent / person] |
| Branch | feat/FEAT-###-TASK-###-short-slug |
| Depends on | None / TASK-### |
| Allowed files | [disjoint paths] |
| Definition of Done | Tests TEST-FEAT###-## red → green; review approved; docs synced |

- [ ] Write failing test TEST-FEAT###-## for AC-FEAT###-## in `tests/...`
- [ ] Implement minimal change in `src/...`
- [ ] Run suite and record evidence

Status values: BACKLOG, READY, IN_PROGRESS, BLOCKED, REVIEW, DONE (separate from feature lifecycle).
```

## Evidence and change control

- **MUST** record owner, revision/date, relevant approval reference, and traceable evidence in the applicable project instantiation.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision; route feature behavior through approved versioned specs and `docs/CHANGELOG.md`.
- **SHOULD** keep links to canonical artifacts instead of duplicating definitions.

## SDLC enforcement

- **MUST** verify the latest approved feature spec version before changing implementation.
- **MUST** stop if this document conflicts with approved guidelines; pursue a guideline revision rather than an implicit exception.

