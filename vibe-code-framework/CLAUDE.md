# Claude Code Adapter — Vibe-Code Framework

<!-- SDD-VIBE-3D-DIAGRAM -->
![Cross-IDE Portability Engine 3D Sync Hub](docs/diagrams/3d-cross-ide-portability.svg)

**MUST** obey `AGENTS.md`, then applicable `docs/` policies and Flat Mode feature notes (`docs/features/NNN-kebab-name.md`). **MUST** verify CLI version before creating native skills/hooks/commands under `.claude/`. **MUST** follow the **Vibe-Code Stage A Frontend-First Sensory Pipeline**: plan & synthesize UI/UX and architecture, build and verify the live frontend sensory demo (`:3000`), run quality/security checks, and report actual evidence.

Recommended workflow: `activate ca agents` (or `/activate-ca-agent`, optional) → read `docs/INDEX.md` → inspect `docs/plan.md` & Flat Mode `docs/features/` → Phase 1 plan & UI/UX design → Phase 2 frontend sensory demo (`:3000`) → Phase 3 review, verify & security audit → report. Plain-English prompts always work even without slash commands.

> ⚠️ **Prototype-First & Production Graduation:** `vibe-code-framework/` is optimized for rapid UI/UX prototyping and demos (`PROTOTYPE` → `DRAFT`). When ready for production databases, auth hardening, Red-Green-Refactor TDD, and formal release gates, graduate to `sdlc-framework/` or `adlc-framework/`.

## Intent & Phase Router (Load On Demand)

Load only the documents, commands, and memory lane needed for the active phase:

| Current Phase / Intent | Read First | Optional Command | Primary Skill | Memory Lane (`docs/memory.md`) |
|---|---|---|---|---|
| **Discovery, Prompting & Architecture** | `docs/INDEX.md`, `docs/design.md`, `docs/system-architecture.md` | `/plan-ca-agent` | `requirements-analysis`, `task-planner`, `prompt-builder` | Architecture & Domain Lane |
| **Frontend Sensory Demo** | `docs/design.md`, `docs/design-patterns.md`, `docs/plan.md` | `/implement-ca-agent`, `/run-ca-agent` | `ui-ux-design-expert`, `ui-fidelity-review`, `accessibility-auditor` | UI/UX & Sensory Demo Lane |
| **Quality, Review & Safety** | `docs/acceptance-criteria.md`, `docs/features/` (Flat Mode) | `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent` | `code-reviewer`, `security-auditor`, `documentation-sync` | QA & Safety Lane |
| **Ops & Log Triage** | `docs/error-tracker.md`, `logs/` | `/errorlogs-ca-agent` | `debugging-analyst` | Error Triage Lane |
| **Workspace Dashboard** | `docs/dashboard-inbox.md` | `/dashboard-ca-agent` | `workflow-deployment-guider` | Dashboard Lane |

## Transparency & Universal Skill Rule (0-Confusion)

- **Clarify Critical Ambiguities First:** Resolve `CRITICAL` ambiguities before drafting `docs/prd.md` or Flat Mode `docs/features/NNN-kebab-name.md`.
- **Zero-Confusion Skill Routing:** Consult `docs/skills.md` and `guides/vibe-code-External-Skills-Guide.md` across Core (`16` skills), Antigravity, Vercel, Claude, and GitHub skills (`scripts/resolve_skills.py`). Disclose `Skill | Ecosystem | Why Now | Mode` before activating; never silently load Mode 2/3 skills.
- **Minimum Necessary Complexity & Utilities:** Enforce `docs/minimum-necessary-complexity.md` (`mnc-guardrail`: 3-Question Rule & 8-Point Overengineering Audit) and use `scripts/route_model.py`, `scripts/check_reasoning.py`, and `scripts/task_tracker.py` where applicable.
- **Proactive Next Move / Developer Choice:** Always close suggestions or completed turns with **either** a concrete **Best Next Move (Recommended)**, **Developer's Choice** options, **or both** together.
- **Just-In-Time (JIT) Prompt Suggestions:** Whenever a developer prompt is short/ambiguous, long/unstructured, or invokes any `/*-ca-agent` command, use `.agents/skills/prompt-builder/SKILL.md` and `docs/prompts.md` to offer scope-matched prompt suggestions while always letting the developer use their own prompt.
