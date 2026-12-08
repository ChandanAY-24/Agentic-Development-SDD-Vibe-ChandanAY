# Complete Commands (`9` / `17` / `32`) & Skills Catalog

All custom slash commands use the **`*-ca-agent`** suffix so they never collide with built-in IDE commands.

---

## 1. Command Matrix by Mode

### Tier 1 — Vibe Commands (`9` commands — optional in `vibe`, mandatory in `sdlc` & `adlc`)

| Command | Purpose |
| :--- | :--- |
| `/activate-ca-agent` | Bootstrap framework mode (`vibe`/`sdlc`/`adlc`), `logs/`, and IDE adapters |
| `/plan-ca-agent` | Research, domain/HLD synthesis, and `docs/plan.md` generation (read-only) |
| `/run-ca-agent` | Start local server / Stage A demo and verify observed URLs |
| `/implement-ca-agent` | Implement scoped UI or approved feature code |
| `/review-ca-agent` | Pre-commit diff, lint, and secret-leak review |
| `/verify-ca-agent` | Objective verification against acceptance criteria |
| `/security-audit-ca-agent` | SAST, secret scan, and dependency security audit |
| `/dashboard-ca-agent` | Launch/verify project dashboard (`:4400` Vibe / `:4200` SDLC / `:4300` ADLC) |
| `/errorlogs-ca-agent` | Analyze `logs/error.log` and runtime diagnostics |

### Tier 2 — SDLC Additions (`+8` = `17` commands — mandatory in `sdlc` & `adlc`)

| Command | Purpose |
| :--- | :--- |
| `/spec-check-ca-agent` | Validate `docs/spec.md` & `docs/features/FEAT-###.md` traceability |
| `/tdd-ca-agent` | Enforce Red-Green-Refactor TDD against `APPROVED` specs |
| `/testing-ca-agent` | Run targeted test suites and report failures without altering app code |
| `/task-ca-agent` | Execute isolated atomic tasks with strict scope contracts |
| `/release-check-ca-agent` | Final evidence-based ship / no-ship production gate |
| `/change-request-ca-agent` | Formal impact analysis & spec revision before changing approved code |
| `/handoff-ca-agent` | Generate verifiable engineering handoff summary |
| `/gitlogs-ca-agent` | Validate commit history & traceability against task/spec IDs |

### Tier 3 — ADLC Additions (`+15` = `32` commands — mandatory in `adlc`)

| Command | Purpose |
| :--- | :--- |
| `/team-ecosystem-ca-agent` | Orchestrate the 14-team ecosystem step by step |
| `/team-1-ca-agent` .. `/team-14-ca-agent` | Direct invocation of Teams 1–14 (see [adlc-scope.md](adlc-scope.md)) |

---

## 2. Core Skills Included in the Tri-Framework Suite

- **Vibe (`15`):** `accessibility-auditor`, `andrej-karpathy-skill`, `clean-room-bla`, `code-reviewer`, `debugging-analyst`, `deepmind-agent-capabilities`, `documentation-sync`, `prd-writer`, `prompt-builder`, `requirements-analysis`, `security-auditor`, `task-planner`, `ui-fidelity-review`, `ui-ux-design-expert`, `workflow-deployment-guider`.
- **SDLC (`22` = Vibe 15 + `7`):** `api-contract-review`, `architecture-review`, `database-migration-review`, `performance-profiler`, `release-validator`, `spec-validator`, `tdd-enforcer`.
- **ADLC (`26` = SDLC 22 + `4`):** `adlc-evals`, `agentic-team-ecosystem`, `fde-engagement`, `ml-evaluation`.

---

## 3. Just-In-Time (JIT) Prompt Builder Pattern

When a developer writes a short/ambiguous prompt or pastes a long/unstructured prompt:
1. Clarify **Goal**, **Scope/Files**, **Constraints**, and **Done Criteria**.
2. Offer a concise structured prompt option alongside letting the developer proceed with their own prompt.
3. Close with **Best Next Move (Recommended)** and/or **Developer's Choice**.

---

## 4. Creative Frontend, Motion, 3D & Designer Reference Stack (25 Curated Resources)

All instantiated `vibe`, `sdlc`, and `adlc` projects include the curated 25-resource creative frontend stack in `docs/developer-resources.md` (§1B) and `guides/*-External-Skills-Guide.md` (Category C):
- **AI Design & Anti-Slop Skills:** `nextlevelbuilder/ui-ux-pro-max-skill`, `GoogleChrome/modern-web-guidance`, `Nutlope/hallmark`, `pbakaus/impeccable`, `emilkowalski/skills`, `heydamir/unslop`, `Motionsites-AI/claude-skill`
- **UI Component Systems & Bundles:** `shadcn-ui/ui`, `mantinedev/mantine`, `kokonut-labs/kokonutui`, `21st-dev` (`magic-mcp` & `registry`), `AndreyBegma/glass-ui` / `artyhoo/shadcn-glass-ui-library`, `CodeXr UI` (`codexrui.com`), `Code and Chill Bundles` (`codeandchill.store/collections`)
- **Motion & Animation Engines:** `motiondivision/motion` (`Motion.dev` & `Framer Motion`), `greensock/GSAP`, `juliangarnier/anime`, `ibelick/motion-primitives`
- **3D, Spatial & SVG:** `mrdoob/three.js`, `Spline` (`splinetool/spline-viewer`), `splinetool/react-spline`, `Haikei` (`haikei.app`)
- **Design Inspiration (Active When Required):** `Mobbin` (`mobbin.com` — UX flows), `Dribbble` (`dribbble.com` — UI concepts), `Pinterest` (`pinterest.com` — moodboards & layouts) — actively consulted during Stage A / Step 3 when visual/UX inspiration is required (clean-room synthesis, no verbatim copying).
