# Complete Commands (`13` / `21` / `36`) & Skills Catalog

All custom slash commands use the **`*-ca-agent`** suffix so they never collide with built-in IDE commands.

---

## 1. Command Matrix by Mode

### Tier 1 — Vibe Commands (`13` commands — optional in `vibe`, mandatory in `sdlc` & `adlc`)

| Command | Purpose |
| :--- | :--- |
| `/activate-ca-agent` | Bootstrap framework mode (`vibe`/`sdlc`/`adlc`), `.adlc-sdlc-vibe.json`, `logs/`, and IDE adapters |
| `/plan-ca-agent` | Deep web research, domain-scope pruning, feature selection, and Task-Tracker Gate #1 |
| `/reverse-engineering-ca-agent` | Clean-room Reverse Engineering Architect (REA) workflow (`Observe → Analyze → Deconstruct → Reconstruct → Validate`) with `clean-room-bla` gates, adversarial BLA analysis, 2-step REA prompt, and `docs/provenance.md` |
| `/system-design-ca-agent` | Dedicated System Design & Architecture (DDD, 17-Pillar, SVG-first/3D/non-overlapping Mermaid) → Gate #2 |
| `/frontend-design-ca-agent` | Dedicated Frontend Research Team (Golden Rules, 5-pillar live research `>= 5` examples, 3 distinct creative directions, Design Director Critique, seed prototype) → Gates #3/#4 |
| `/backend-design-ca-agent` | Dedicated Backend / BaaS Design (API contracts, DB schema, AuthN/AuthZ, RLS) → Gate #5 |
| `/run-ca-agent` | Start local server / Stage A demo and verify observed URLs |
| `/implement-ca-agent` | Implement scoped UI or approved feature code |
| `/review-ca-agent` | Pre-commit diff, lint, and secret-leak review |
| `/verify-ca-agent` | Objective verification against acceptance criteria |
| `/security-audit-ca-agent` | SAST, secret scan, and dependency security audit |
| `/dashboard-ca-agent` | Launch/verify project dashboard (`:4400` Vibe / `:4200` SDLC / `:4300` ADLC) |
| `/errorlogs-ca-agent` | Analyze `logs/error.log` and runtime diagnostics |

### Tier 2 — SDLC Additions (`+8` = `21` commands — mandatory in `sdlc` & `adlc`)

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

### Tier 3 — ADLC Additions (`+15` = `36` commands — mandatory in `adlc`)

| Command | Purpose |
| :--- | :--- |
| `/team-ecosystem-ca-agent` | Orchestrate the 14-team ecosystem step by step |
| `/team-1-ca-agent` .. `/team-14-ca-agent` | Direct invocation of Teams 1–14 (see [adlc-scope.md](adlc-scope.md)) |

---

## 2. Core Skills Included in the Tri-Framework Suite

- **Vibe (`22`):** `accessibility-auditor`, `andrej-karpathy-skill`, `api-contract-review`, `architecture-review`, `clean-room-bla`, `code-reviewer`, `database-migration-review`, `debugging-analyst`, `deepmind-agent-capabilities`, `documentation-sync`, `domain-driven-design`, `harness2-self-improving`, `mnc-guardrail`, `prd-writer`, `prompt-builder`, `requirements-analysis`, `security-auditor`, `system-design-architect`, `task-planner`, `ui-fidelity-review`, `ui-ux-design-expert`, `workflow-deployment-guider`.
- **SDLC (`26` = Vibe 22 + `4`):** `performance-profiler`, `release-validator`, `spec-validator`, `tdd-enforcer`.
- **ADLC (`30` = SDLC 26 + `4`):** `adlc-evals`, `agentic-team-ecosystem`, `fde-engagement`, `ml-evaluation`.

---

## 3. Just-In-Time (JIT) Prompt Builder Pattern

When a developer writes a short/ambiguous prompt or pastes a long/unstructured prompt:
1. Clarify **Goal**, **Scope/Files**, **Constraints**, and **Done Criteria**.
2. Offer a concise structured prompt option alongside letting the developer proceed with their own prompt.
3. Close with **Best Next Move (Recommended)** and/or **Developer's Choice**.

---

## 4. Creative Frontend, Motion, 3D, Marketing & AI Reference Stack (Curated JIT Resources)

All instantiated `vibe`, `sdlc`, and `adlc` projects include the curated creative frontend, marketing, AI agent, and skill-security stack in `docs/developer-resources.md` (§1B & §4–5) and `guides/*-External-Skills-Guide.md`:
- **AI Design, Brand `DESIGN.md` & Anti-Slop Skills:** `nextlevelbuilder/ui-ux-pro-max-skill`, `GoogleChrome/modern-web-guidance`, `Nutlope/hallmark`, `pbakaus/impeccable`, `emilkowalski/skills`, `heydamir/unslop`, `Motionsites-AI/claude-skill`, `VoltAgent/awesome-design-md`, `meta/astryx`, `nexu-io/open-design`
- **UI Component Systems & Bundles:** `shadcn-ui/ui`, `mantinedev/mantine`, `kokonut-labs/kokonutui`, `21st-dev` (`magic-mcp` & `registry`), `AndreyBegma/glass-ui` / `artyhoo/shadcn-glass-ui-library`, `CodeXr UI` (`codexrui.com`), `Code and Chill Bundles` (`codeandchill.store/collections`), `payloadcms/payload`, `stacki.build`
- **Motion, Shaders, 3D & Interactive UI:** `motiondivision/motion` (`Motion.dev` & `Framer Motion`), `greensock/GSAP`, `Lenis` (`lenis.darkroom.engineering`), `Lottie` (`lottiefiles.com`), `juliangarnier/anime`, `ibelick/motion-primitives`, `mrdoob/three.js` (Fluid Sim, Halftone/Ripple shaders, Scroll 3D, 3D Carousel), `Spline` (`splinetool/spline-viewer`), `splinetool/react-spline`, `lucasmarkes/hairline`, `Haikei` (`haikei.app`) — covering **Fluid Sim**, **Image Trail**, **Scroll 3D**, **3D Carousel**, **Mask Reveal**, **Halftone Shader**, **Text Scramble**, **Ripple**, **Hover Preview**, and **Timeline Choreography (`CSS -> Motion -> GSAP -> Lenis`)** in `ui-ux-design-expert/references/04-motion-3d-scroll-cursor.md`
- **Video, Voice, Digital & Performance Marketing:** `lemomo-ai/lemo-opuscar`, `higgsfield.ai`, `debpalash/VoiceStudio`, `blader/humanizer`, `ethanplusai/sellbird` (human-approved sends), `Auriti-Labs/geo-optimizer-skill`
- **AI Agent Frameworks, Harnesses & Skill Security:** `e2b-dev/awesome-ai-agents`, `langflow-ai/langflow`, `mastra-ai/mastra`, `crewAIInc/crewAI`, `deepseek-ai/deepseek-harness`, `google-research/harness2`, `boracomet/go-anything`, `Jakeschincariol/replica-skill` (`clean-room-bla` gated), `NVIDIA/SkillSpector`, `awsm-research/AgentJailbreak`
- **Graphs, Charts & Dashboards:** `From Data to Viz` (`data-to-viz.com` / `holtzy/data_to_viz`), `Bklit UI` (`bklit/bklit-ui`), `Recharts` (`recharts/recharts`)
- **Design Inspiration (Active When Required):** `Mobbin` (`mobbin.com`), `Dribbble` (`dribbble.com`), `Pinterest` (`pinterest.com`), `Kombai Gallery` (`kombai.com/gallery/web/`), `Jiro` (`jiro.build`), `DIXI` (`dixi.agency`), `Visuelle` (`visuelle.co.uk`), `It's Nice That` (`itsnicethat.com`), `Cosmos` (`cosmos.so/explore/graphic-design`) — clean-room synthesis only.
