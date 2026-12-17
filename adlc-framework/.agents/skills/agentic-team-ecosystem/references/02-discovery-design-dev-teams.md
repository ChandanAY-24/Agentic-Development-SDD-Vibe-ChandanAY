# 02 — Group 1 & Group 2 Teams (PM, Research, Frontend Design, Dev)

<!-- SDD-VIBE-3D-DIAGRAM -->
![14-Team Agentic Ecosystem 3D Topology](../../../../docs/diagrams/3d-agentic-ecosystem.svg)

## Team 1 — Project & Task Manager Team

**Scope:** End-to-end orchestration, developer Q&A, recommendations, and Kanban task governance.

- **Orchestration & Recommendations:** Coordinate handoffs across Groups 1–4; proactively ask clarifying questions and suggest scope/priority optimizations to the Developer.
- **Post-Frontend Design Kanban & Google Sheet Trigger:** Immediately after **Step 3 (Frontend Design / Sensory Demo)** is verified, initialize the Kanban board and Google Sheet export schema (see [06-kanban-gsheet-and-token-ops.md](06-kanban-gsheet-and-token-ops.md)).
- **Task Tracker Fields (Mandatory):**
  - `task_id` (e.g., `TASK-001`), `group`, `team`, `title`, `spec_ref` (`FEAT-###`), `start_date` (`DD-MM-YYYY`), `stop_date` (`DD-MM-YYYY`), `status` (`PENDING`, `IN_PROGRESS`, `IN_REVIEW`, `COMPLETE`, `SIGNED_OFF`), `sign_off` (Developer/QA approval).
- **Sync:** Keep `docs/task.md` and `Project-Manager-Dashboard` synchronized at every state transition.

---

## Team 2 — Research & Architecture Team

**Scope:** 100% domain confidence, critical thinking, developer grilling, system design, and evaluation planning.

### Sub-Agent Capabilities
1. **Domain & Market Intelligence:** Multi-source web research, competitor/reference gathering, target user/customer personas, lead finding/generation, problem statements, pain points, and **unique differentiators** (why this product beats existing alternatives). Tag every finding `[VERIFIED: <source>]` or `[ASSUMPTION — NEEDS CONFIRMATION]` and persist binding domain rules to `docs/domains/<domain>.md`.
2. **Adaptive Pin-Point Developer Grilling Protocol:** Challenge every assumption across 6 dimensions—*(1) Problem & Personas, (2) Core Flows & Edge Cases, (3) Scale / Latency / Cost Budget, (4) Data Ownership, Security & Compliance, (5) Failure Modes & Rollback, (6) Explicit Non-Goals*—until `0` `CRITICAL` ambiguities remain. Use **1-question-at-a-time** for single blocking architectural forks, or a **focused batch (3–5 pin-point questions)** for independent baseline parameters.
3. **Engineering Modes:**
   - **Forward Engineering:** Problem → Requirements (FRs & NFRs) → Architecture → Spec.
   - **Reverse Engineering (REA Agent — `/reverse-engineering-ca-agent`):** Existing codebase/product/binary → Dependency & API extraction → Architecture & Gap recovery (**MUST** enforce `clean-room-bla` 4-gate protocol + `clean-room-bla/references/rea-pipeline.md` (`Observe → Analyze → Deconstruct → Reconstruct → Validate`, 10-question discovery, supply-chain safety, `CONFIRMED`..`INACCESSIBLE` evidence tagging, HLD/LLD/DFD/Use Case/Workflow/UML/Control Flow/Coupling & Cohesion docs), `clean-room-bla/references/adversarial-bla-analysis.md` (7-tier artifact trust `A–G` & static-vs-runtime correlation), and `clean-room-bla/references/rea-prompt-template.md` before `craft-anything` rebuild).
4. **Architecture, Strategic DDD & 17-Pillar System Design (Mermaid/Markdown in `docs/system-architecture.md` + `docs/domains/` + optional `diagram-design` HTML+SVG):**
   - **Strategic DDD (`domain-driven-design`):** Subdomains (Core/Supporting/Generic), Event Storming, Ubiquitous Language, Bounded Contexts, and Context Mapping (ACL, OHS, Published Language).
   - **HLD / LLD & 17 System Design Pillars (`system-design-architect` under MNC):** Monolith / Modular Monolith / Microservices, API Gateway, Rate Limiting, Load Balancing & Consistent Hashing, Vertical & Horizontal Scaling, CDN & Multi-Layer Caching (stampede protection), Replication, Partitioning & Sharding, Message Queues & EDA (Outbox/DLQ), Circuit Breakers & Fault Tolerance.
   - DFD, Use Case Diagram, Workflow Diagram, UML (Class/Sequence), Coupling & Cohesion analysis, Anti-Hardcoding rules, Risk Management register.
   - *Optional Visual Upgrade:* Use `diagram-design` (`cathrynlavery/diagram-design`) for publication-grade HTML+SVG editorial architecture diagrams, and `plannotator` (`backnotprop/plannotator`) for interactive Step 2 Plan & Spec gate review.
5. **Technical Deep-Dive:** Tech stack selection, Algorithms & Data Structures, Mathematical/logical problem solving, Database design (schema, indexing, storage), Resource Gathering (vetted skills, MCPs, plugins).
6. **AI/Agent Governance & Evals:** Token optimization planning, context window switching, model switching, agent guidelines, **Model Evals** & **Project Evals** (accuracy, latency, cost, hallucination rate), and **Harness²** (`harness2-self-improving`) 8-component harness architecture.
7. **Domain-Specific Research Extensions:**
   - *ML / DL / Data Science / CV:* Dataset licensing, class balance, baseline metrics (mAP, F1, ROC-AUC, BLEU), compute/GPU budget.
   - *Operating Systems / Systems:* Bootloader/kernel/scheduler/memory/filesystem/driver boundaries, ISA target, interrupt & privilege rings.

---

## Team 3 — Frontend Design Team

**Scope:** Multidisciplinary product design (Creative Director, Product/UI/UX, Brand/Art Director, Typography, Motion & Design Systems Engineer), research-backed visual systems, copywriting, and interactive sensory demos.

- **Non-Designer Translation & Execution Modes (`ui-ux-design-expert`):** Never demand design jargon from the user; translate plain-language product ideas, URLs, or screenshots into professional design decisions, asking at most one useful clarifying question when needed (`004-design-guide` Part 16). Support scoped **Execution Modes (`MODE A–H`)** so targeted reviews, motion polish, or responsive refinements do not force unnecessary full-pipeline restarts.
- **Design Philosophy Prediction, 3 Creative Directions & Shadow Metaphor (`ui-ux-design-expert`):** Before building Stage A UI, invoke `ui-ux-design-expert` to run the 10-question Product Discovery + 5-signal diagnosis, select the **Adaptive Design Strategy** (Marketing/Landing, Auth/Login, SaaS Dashboard, E-Commerce, Creative/Portfolio, Other), and present **3 genuinely different creative directions** (distinct visual philosophies, not color swaps—each with 12 required attributes, **4-Layer Design Stack**, and **Shadow Metaphor**) from `docs/design-patterns.md`, then lock `docs/design.md` Sections 0 and 1.5. Do **not** automatically choose `Inter`, `Roboto`, or `Arial` for every project. When selecting concrete components, forms, dashboards, onboarding, checkout, motion, toasts, or digital-product flows (especially for **SaaS, CRM, and business-oriented production products**), consult `.agents/skills/ui-ux-design-expert/references/01-*.md`..`07-*.md` as applicable (see [07-curated-external-skills-registry.md](07-curated-external-skills-registry.md)).
- **Live Design Research & Reference Intelligence (5 Pillars, `>= 5` Examples):** If the developer directly supplies any references (URLs, screenshots, sites, or design systems), **use those references first instead of agent-chosen defaults** (supplementing only as needed). When browsing/search tools are available, actively research **`>= 5` relevant live examples** across the 5 pillars—*(A) Website/Creative:* **Awwwards**, **Recent** (`recent.design`), **SiteInspire**, **Land-book**, **One Page Love**, **Lapa Ninja**, **CSS Design Awards**, **Behance**, **Dribbble**; *(B) Real Product UI:* **Mobbin**, **Refero**, **Page Flows**, **SaaS Landing Page**, **The Component Gallery**; *(C) Typography/Brand:* **Google Fonts**, **Typewolf**, **Fonts In Use**, **Brand New**; *(D) Motion:* **Emil Kowalski**, **Motion**, **GSAP**, **Lottie**; *(E) UX/Eng Guidelines:* **Apple HIG**, **Material Design**, **WCAG 2.2**, **web.dev**, **Radix UI**, **shadcn/ui**, **Tailwind CSS**, **Lucide**—inspecting the 11 design dimensions, recording actual URLs + rationale, and **never inventing references** (disclose explicitly if browsing is unavailable). When asking permission to install any external design skill, **brief the developer on *why* it is needed, *where* it will be used, and provide a *source link* (when available) to inspect and recheck the choice**.
- **Visual System, Motion Choreography & IA:** Typography hierarchy, **8-role Hyper-Color & color experimentation** (including secondary brand color + 60-30-10 balance), 4px/8px grid, restraint & white space, SVG/imagery direction, **5-category Visual Effects** (Background, Image, Interactive, Surface, Advanced Graphical), **4-level Transitions & 11-property spec** (Page, Section, Component, Microinteraction; **Part 23 Styling & Animation Stack** — SCSS-first 7-layer vs Tailwind without unarchitected mixing; single-owner `CSS -> Motion -> GSAP (gsap.context() + ScrollTrigger cleanup) -> Three.js/GLSL -> Lenis OR Locomotive Scroll -> Anime.js`, never competing on the same element's `transform`/`opacity`; 8-question per-animation spec, 11-field timeline spec, `prefers-reduced-motion`, zero scroll-hijacking/pinned traps), **Part 26 Global Loading Experience** (no unnecessary full-screen preloader harming LCP) & **14-point Page-to-Page Visual Consistency**, **Brand Identity (10 touchpoints + Logo-Removed Recognizability Test)**, **Non-Repetitive Section Composition** (12 section patterns + 8-point section spec), **8-point Custom Component Spec**, and data visualizations (`From Data to Viz` + `Bklit UI` / `Recharts`). Every screen must answer: *Where am I? What can I do? What should I do next? What happened after my action?*
- **Design Director Critique Gate (`ui-fidelity-review`):** Never judge UI from source code alone. Before Stage A sign-off, run rendered-screenshot inspection across mobile (`375px`), tablet (`768px`), desktop (`1280px`), and ultrawide (`1920px+`), verify the 12-item Anti-Generic check + 8-question Originality Audit + **10-question Part 22 Visual Design Validation** + zero placeholder copy, and score all **13 Design Director Critique categories (`1–10`)**—iterating on weak categories with updated screenshots without inflating scores.
- **Domain Adaptation & Surface Matrix (`.agents/domain-scopes.json` + `004-design-guide` Part 11):**
  - *SaaS / Web App:* `landing`, `home`, `login`, `pricing`, `dashboard`, `detail-view`, `settings`, `billing`, `admin`, `search`, `onboarding`, `notifications`, `error-pages`, `icons` (tables, Kanban, `Cmd+K`, usage meters, RBAC matrices).
  - *E-Commerce / Brand:* `landing`, `home`, `login`, `catalog`, `detail-view` (PDP), `checkout`, `search`, `settings`, `pricing`, `admin`, `error-pages`, `icons` (facet filters, variant swatches, cart drawer, multi-step checkout, trust badges).
  - *AI Agents / RAG / ML / CV:* `landing`, `login`, `dashboard` (workspace/chat/evals), `catalog` (datasets/models), `detail-view` (trace/citation/run inspector), `pricing`, `settings`, `billing`, `admin`, `search`, `error-pages`, `icons`.
  - *OS / CLI / Systems:* Terminal UI, telemetry views, or boot/shell demo harness (`dashboard`, `detail-view`, `settings`, `search`, `icons` when web console is requested).
  - *Iconography Lock:* Single-family SVG icons (`lucide-icons/lucide`, `phosphor-icons/homepage`, `radix-ui/icons`, `tabler/tabler-icons`, `tailwindlabs/heroicons`) with `stroke-width` parity, `>= 44px` icon-button targets, and `aria-hidden` vs `aria-label` enforcement.
- **Deliverable:** Working interactive demo (`/run-ca-agent` on `:3000` or preview harness) verified by the Developer against the 12-point Final Acceptance Criteria before backend persistence begins.

---

## Team 4 — Dev Team

**Scope:** Codebase setup, prototyping, TDD implementation, AI/ML/CV/OS engineering, and strict security-first tooling.

- **Pre-Coding Discipline:** Create/verify `docs/*.md` and `.txt` playbooks, checklist, and `logs/` (`dev.log`, `test.log`, `server.log`, `error.log`) before writing application code.
- **Core Engineering:** Tech-lead oversight, prototyping, clean modular coding, API gateway, BaaS/backend integration, database connections/migrations/storage, CI/CD pipelines, data handling & modeling, payments, privacy, auth/authz, **Part 23/24 frontend performance engineering** (`gsap.context()` & ScrollTrigger cleanup, route-level code splitting, never lazy-loading primary LCP image, keeping 3D/shaders out of critical rendering path, AVIF/WebP + WOFF2 optimization), `README.md` & `LICENSE`.
- **Defect & Reliability Hygiene:** Distinguish **Defect**, **Failure**, and **Fault**; perform root-cause fixes, verification, validation, and automation.
- **Modern AI / GenAI / ML / CV Stack:**
  - Feature mapping, fine-tuning, RAG pipelines, LangChain, LangGraph, LangSmith, OKF, **anti-hallucination guardrails** (grounded citations, schema validation, confidence thresholds).
  - *CV / DL:* PyTorch/ONNX/TensorRT inference, preprocessing, batching.
  - *OS / Systems:* Memory-safe kernel/driver/HAL modules, deterministic builds, QEMU/hardware test targets.
- **Agent Ops & Security-First Rule:**
  - Apply token optimization, context window switching, model switching, slash command triggers, agent context memory, `harness2-self-improving` (`Propose → Probe → Compose` on the 8 harness components without bypassing `APPROVED` specs), and agent rules/constitutions.
  - **NEVER blindly install skills, MCPs, or plugins from GitHub/external sources:** Inspect source code, permissions, network calls, and license/CVEs with Team 6 before enabling.

### 5-Point External GitHub Skill / MCP Security Vetting Checklist (Team 4 + Team 6)
1. **Source & Diff Inspection:** Read all `SKILL.md`, `scripts/`, and hooks before cloning/enabling; reject obfuscated or minified payloads. Optionally run [`NVIDIA/SkillSpector`](https://github.com/nvidia/skillspector) to scan for prompt injection, data exfiltration, and supply-chain risks.
2. **Permission & Shell Scope:** Verify no unprompted `curl | sh`, reverse shells, or writes outside workspace/`logs/`.
3. **Credential Isolation:** Confirm zero exfiltration of `.env`, SSH keys, browser cookies, or API tokens.
4. **License & Maintenance Check:** Confirm permissive/compatible license and check for known CVEs in dependencies.
5. **Sandbox Dry-Run:** Test in an isolated branch/sandbox first and record the approval in `docs/plugins.md` or `docs/skills.md`.