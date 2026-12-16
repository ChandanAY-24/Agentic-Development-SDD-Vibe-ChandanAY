---
name: ui-ux-design-expert
description: "Principal UI/UX Designer & Philosophy Predictor: diagnoses 5 project signals, predicts the #1 best 4-Layer Design Stack, surfaces Hallmark/Modern references, and locks docs/design.md before Stage A coding."
---

# Skill: ui-ux-design-expert

<!-- SDD-VIBE-3D-DIAGRAM -->
![Staged Web App Development Pipeline](../../../docs/diagrams/workflow-staged-web-dev.svg)

**Purpose:** Operate as an elite multidisciplinary product design team (Creative Director, Product Designer, UI/UX Designer, Brand Identity Designer, Art Director, Typography Specialist, Interaction & Motion Designer, Design Systems Architect, Frontend Design Engineer, Accessibility Specialist, and Design Critic) during Phase 1 planning and Phase 2 Stage A intake. Diagnose product requirements, conduct live design research, propose **3 genuinely different creative directions** + **4-Layer Design Stack** from `docs/design-patterns.md`, and eliminate generic AI-generated UI defaults.

## Execution Modes & Non-Designer Communication (Parts 16–17)

- **Execution Modes (`MODE A–H`):** Adapt workflow depth to the request—`MODE A: Discovery`, `MODE B: Creative Direction`, `MODE C: Design System`, `MODE D: Implementation`, `MODE E: Design Review`, `MODE F: Motion Design`, `MODE G: Responsive Refinement`, `MODE H: Complete Product`. For small changes on existing projects, use judgment and avoid repeating all 10 phases unnecessarily.
- **Non-Designer Translation:** Never demand typography, grid, or design-system jargon from the user. Accept a rough idea, URL, or screenshot, translate preferences into professional design decisions, ask at most one useful clarifying question when needed, and explain recommendations in ordinary language.

## Trigger

- **MUST** invoke during `/frontend-design-ca-agent` (and `/run-ca-agent` Stage A) whenever UI, frontend components, or any domain surface from `.agents/domain-scopes.json` (`landing`, `home`, `login`, `pricing`, `catalog`, `checkout`, `detail-view`, `settings`, `billing`, `admin`, `search`, `dashboard`, `onboarding`, `notifications`, `error-pages`, `icons`) or `docs/design.md` are in scope.
- **Pre-Flight External Skill & Icon Check:** Run `python scripts/external_skills.py check --domain <scope> --include-icons` (or `--surface landing,home,login,pricing,catalog,checkout,detail-view,settings,billing,admin,search,dashboard,icons`). **Always prioritize developer-supplied references and external GitHub repos first** (`004-design-guide` Part 21 §5 & §I). For any missing external design skill (`vercel-agent-skills`, `astryx`, `21st-dev`, `claude-frontend-design`, `modern-web-guidance`, `awesome-design-skills`, `ui-ux-pro-max`, `impeccable`, `emil-design-eng`, `unslop`, `taste-skill`), **ask developer permission with a clear briefing explaining *why* it is needed, *where* (which surface/phase) it will be used, and a *source link* (when available) so the developer can inspect and recheck the choice** via `request-install` before installing and applying.
- **Dormant** when a task is pure backend, CLI-only, or infrastructure with zero UI surface.

## Inputs

- **MUST** read `AGENTS.md`, `docs/product.md`, `docs/design-patterns.md`, `docs/design.md`, and `docs/accessibility.md`.

## Workflow

### Step 1: Product Discovery (10 Questions), 5-Signal Diagnosis & Adaptive Strategy
Before suggesting any color, font, or layout, investigate: *product purpose, problem solved, target users, industry, primary user journeys, business objectives, most important user action, competitors, differentiators, and target emotions*—then diagnose the 5 UX/product signals:
1. **Domain & Trust Posture:** High-trust clinical/fintech vs. developer-precision vs. luxury/brand vs. playful consumer.
2. **Information Density & Cognitive Load:** Dense operational tables/telemetry vs. narrative scrollytelling vs. single-action conversion.
3. **Target Audience & Device Ergonomics:** Desktop keyboard power-users vs. mobile thumb-zone vs. WCAG 2.2 AA general public.
4. **Brand Personality & Emotional Tone:** Authoritative, calm, bold/rebellious, warm/organic, or futuristic.
5. **Motion & Performance Budget:** Zero-bloat `150ms` microinteractions vs. rich spring/scroll-triggered storytelling.

Select the matching **Adaptive Design Strategy** (`docs/design-patterns.md` §3.5: *Marketing/Landing*, *Authentication/Login*, *SaaS Dashboard*, *E-Commerce*, *Creative Agency/Portfolio*, or *Other*). Do **not** apply the same design philosophy to every product.

### Step 1.5: Live Design Research & Reference Intelligence (5 Pillars)
- **Developer-Supplied References First:** If the developer directly provides any reference URLs, sites, screenshots, or design systems, **use those references first instead of the agent's own picks** (supplementing from the 5 pillars only if needed to reach `>= 5` examples or cover missing dimensions).
When browsing/search tools are available, research **`>= 5` relevant live examples** from category-matched sources across the 5 pillars (`docs/design-patterns.md` §6: *Awwwards, Recent, SiteInspire, Land-book, One Page Love, Lapa Ninja, CSS Design Awards, Behance, Dribbble, Mobbin, Refero, Page Flows, SaaS Landing Page, The Component Gallery, Google Fonts, Typewolf, Fonts In Use, Brand New, Emil Kowalski, Motion, GSAP, Lottie, Apple HIG, Material Design 3, WCAG 2.2, web.dev, Radix UI, shadcn/ui, Tailwind CSS, Lucide*). Inspect the **11 dimensions** (*composition, hero, nav, typography, color, layout, section transitions, components, motion, responsive, visual identity*), record **actual URLs + rationale**, and **never invent URLs, awards, or observations**. If browsing is unavailable, explicitly disclose that limitation.

### Step 2: Philosophy Prediction & 4-Layer Design Stack
Using the **5-Signal Diagnosis** and `docs/design-patterns.md`, predict the coherent **4-Layer Design Stack**:
- **Layer 1 (Primary Philosophy / Movement):** e.g., *Swiss / International Style*, *Neo-Brutalism*, *Quiet Luxury*, *Japandi*, *Neo-Swiss*, *Minimal Editorial*.
- **Layer 2 (Interface Language / Surface):** e.g., *Bento Grid*, *Flat Design*, *Dark UI*, *Soft Organic Cards*, *Glassmorphism* (only when justified).
- **Layer 3 (Composition & Typography):** e.g., *Modular Grid + Neo-Grotesque/Mono*, *Asymmetric Grid + Oversized Type*, *Full-Bleed + High-Contrast Serif*.
- **Layer 4 (Motion & Microinteraction):** e.g., *Microinteraction Design*, *Spring-Based Motion*, *Scroll-Triggered Reveal*, *Ambient Animation* (always respecting `prefers-reduced-motion`).
- **Shadow Metaphor & Elevation Physics (`docs/design-patterns.md` Section 7):**
  - **Conceptual UI Metaphor:** Choose one primary spatial model (*Tactile Desk & Paper*, *Precision Instrument / Workbench*, *Hard-Print Poster / Zine*, *Architectural Layered Glass*, or *Editorial Broadsheet*).
  - **Optical Light & Shadow Rules:** Lock a single `--light-angle` (`135deg` or `180deg`), use dual-layer `key + ambient` shadows for diffused styles, use luminance step-ups + `--surface-rim-dark` in Dark Mode, and preserve movement-authentic restraint (hard `0px`-blur offsets for Neo-Brutalism; hairlines for Swiss/Quiet Luxury).

Apply core **Golden Rules of Design & UX Heuristics**:
- **Rule of Thirds & Golden Ratio (`1.618`):** Structure hero focal points, editorial asymmetry, and typographic/container proportions around `1.618` and balanced thirds rather than flat uniform grids.
- **Visual Hierarchy (F-Pattern & Z-Pattern):** Guide scanning on content-heavy pages (F-Pattern) and conversion/landing pages (Z-Pattern) with clear primary, secondary, and tertiary focal anchors.
- **8pt Spacing Grid & White Space:** Base spacing on `4px`/`8px` increments with generous breathing room so dense SaaS/dashboard/e-commerce surfaces stay scannable.
- **Fitts's Law:** Touch targets `>= 44px × 44px`; primary CTAs visually dominant and reachable.
- **Hick's Law:** Progressive disclosure for complex forms/settings; max 1 primary CTA per viewport section.
- **60-30-10 Color Balance & Contrast:** `60%` canvas, `30%` surface/structure, `10%` accent; WCAG AA `>= 4.5:1` body text.

### Step 3: Present 3 Genuinely Different Creative Directions & Designer/Developer Choice
Output a structured **Design Direction Proposal** with **THREE genuinely different creative directions** (distinct visual philosophies from `docs/design-patterns.md`—never 3 color-only variations), each defining all **12 attributes** (*Concept name, Design philosophy, Brand personality, Emotional character, Typography direction [never default automatically to `Inter`, `Roboto`, or `Arial`], Color strategy, Layout & composition, Image & illustration direction, Component language, Animation philosophy, Responsive behavior, Strengths & potential weaknesses*):
1. **#1 Best Recommended 4-Layer Design Stack** — Explain *why* it fits the 5 project signals, product discovery, and beats the 10 generic AI defaults.
2. **2 Genuinely Distinct Ranked Alternatives** — Different visual philosophies from `docs/design-patterns.md`.
3. **Hallmark & Modern Design References:**
   - **Hallmark Benchmarks:** Cite domain-authentic quality bars (e.g., *Linear / Stripe* for Swiss SaaS precision, *Aesop / Apple* for Quiet Luxury editorial, *Teenage Engineering* for Neo-Swiss hardware/AI).
   - **Modern Design & Skill References (Developer Choice):**
     - [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`Tier 2` — BM25-searchable 80+ styles, ~200 industry color palettes, 70+ font pairings, 22+ tech stacks).
     - [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) (`Tier 1` — React, Next.js, and Web Interface craft guidelines).
     - [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill) (`Tier 3` — `design-taste-frontend` anti-AI-slop rules with variance, motion, and density dials).
     - [`heydamir/unslop`](https://github.com/heydamir/unslop) (`Tier 3`, `Mode 2` — Turns vibecoded, AI-looking UI into a designed interface via redline UI & copy review; use actively in Stage A when scrubbing generic AI defaults, without mixing with `taste-skill`).
     - [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable) (`Tier 3` — `PRODUCT.md`/`DESIGN.md` direction, heuristic UX/a11y `critique`/`audit`, and `polish` commands).
     - [`emilkowalski/skills`](https://github.com/emilkowalski/skills) (`Tier 3` — `emil-design-eng`, `animate`, and `review-animations` rules for easing, durations, and layout physics).
     - [`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp) (`Tier 1` — Browser automation MCP and `@playwright/cli` skills for live accessibility-tree & visual UI verification).
     - [`bergside/awesome-design-skills`](https://github.com/bergside/awesome-design-skills) (`Tier 3` — Curated collection of `DESIGN.md` and `SKILL.md` design-system references), [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) (`Tier 3` — Brand-analyzed `DESIGN.md` files for instant agent UI generation), [`google-labs-code/design.md`](https://github.com/google-labs-code/design.md) (`Tier 1` — Official Google Labs `DESIGN.md` spec with YAML tokens & rationale), and [`alexpate/awesome-design-systems`](https://github.com/alexpate/awesome-design-systems) (`Reference` — Curated index of open-source design systems and pattern libraries).
     - [`Owl-Listener/designer-skills`](https://github.com/Owl-Listener/designer-skills) (`Tier 3` — Collection of agentic product design skills for user research, interaction design, UI composition, and design systems) & [`enesozturk/dimensional-drawing`](https://github.com/enesozturk/dimensional-drawing) (`Tier 3` — Generates monochrome Apple-style technical spec sheets with computed component padding, gaps, radii, and layers).
     - [`meta/astryx`](https://github.com/meta/astryx) (`Tier 2` — Customizable, agent-ready open-source design system), [`nexu-io/open-design`](https://github.com/nexu-io/open-design) (`Tier 3` — Collaborative AI design agent workspace with portable `DESIGN.md` & `tokens.css`), and [`penpot/penpot`](https://github.com/penpot/penpot) (`Tier 2` — Open-source design & prototyping platform with SVG/CSS/design-token handoff).
     - [`lucasmarkes/hairline`](https://github.com/lucasmarkes/hairline) (`Tier 3` — Pointer-reactive isometric line figures for React & DOM) alongside `Three.js` (`mrdoob/three.js`) and `GSAP` (`greensock/GSAP`) for shaders, Scroll 3D, Image Trail, and Mask Reveals.
     - [`wasp-lang/open-saas`](https://github.com/wasp-lang/open-saas) (`Tier 2` — Full-stack SaaS + Shadcn UI boilerplate reference), [`payloadcms/payload`](https://github.com/payloadcms/payload) (`Tier 2` — Full-stack Next.js App Router CMS, Admin Panel & TypeScript backend), and `docs/design-patterns.md` inspiration links (Awwwards, Behance, Dribbble, Land-book, Godly, [Kombai Gallery](https://kombai.com/gallery/web/), [Jiro](https://jiro.build/), [DIXI](https://www.dixi.agency/), [Stacki](https://stacki.build/), [Visuelle](https://visuelle.co.uk/), [It's Nice That](https://www.itsnicethat.com/), [Cosmos](https://www.cosmos.so/explore/graphic-design)).
   - **Active Visual Inspiration (Award-Winning, 3D & Animation References):** Do **not** treat **MotionSites.ai** (`motionsites.ai`), **Mobbin** (`mobbin.com`) & **Mobbin MCP** (`mobbin.com/griffin`), **Dribbble** (`dribbble.com`), **Pinterest** (`pinterest.com`), **Awwwards** (`awwwards.com`), **Godly** (`godly.website`), and **Land-book** (`land-book.com`) as passive links only — actively consult them via web search or browser inspection whenever designing SaaS, webapps, websites, Public Landing Pages, Home Pages, Login Pages, portfolios, or 3D/animated experiences (`Three.js`, `GSAP`, `motion`). Synthesize structure, hierarchy, and aesthetic direction cleanly without verbatim asset copying or bypassing auth/CAPTCHAs.
   - **Explore Multiple Directions:** Present **3 genuinely different creative directions** (distinct visual philosophies, not color swaps) before locking `docs/design.md`. Wait for approval when the user explicitly participates in creative direction; otherwise select the strongest direction and proceed.
4. **Designer/Developer Choice:** Explicitly invite the designer/developer to accept the #1 prediction, mix layers, or supply their own custom 4-Layer Stack.
5. **Shadow-Mode Design Preview (Optional Stage A Exploration):** When comparing competing metaphor or elevation directions, stage `1–2` non-destructive parallel variants (via an isolated preview route or `[data-shadow-preview]` token override) without mutating `docs/design.md` until the developer selects a winner.

### Step 3.5: Pattern & Component Reference Lookup (`references/`, When Applicable)
When the project includes specific UI surfaces, interactions, or content/product flows, load **only** the matching file(s) from `.agents/skills/ui-ux-design-expert/references/` (progressive disclosure) and select patterns that match the locked **4-Layer Design Stack** and **Shadow Metaphor**:
- `references/01-forms-search-inputs.md` — Form Inputs (1), Search Bars (5), Toggle Switches (20), Button Styles (29)
- `references/02-pages-flows-conversion.md` — Checkout (2), Coming Soon (4), Onboarding (9), Login (22), Pricing (24), 404 (26), Hero (27)
- `references/03-dashboards-data-empty-states.md` — Dashboards (3), Empty States (6), Chart Animations (16), plus **From Data to Viz** (`data-to-viz.com`), **Bklit UI** (`bklit/bklit-ui`), and **Recharts** (`recharts/recharts`) for graphs/charts/dashboards
- `references/04-motion-3d-scroll-cursor.md` — Sliders (14), Menus (15), 3D / Scroll 3D / 3D Carousel (17), Card Hover (19), Scroll & Mask Reveal (21), Cursor / Image Trail / Hover Preview / Fluid Sim / Ripple (23), Text & Text Scramble (25), Loaders (28), Shaders & Halftone / Generative Surfaces (30)
- `references/05-popups-toasts-social-proof.md` — Reviews (7), Popups (8), Notification Toasts (18)
- `references/06-content-video-ai-digital-products.md` — From One Idea (10), Video Styles (11), Made with AI Niches (12), Digital Products (13)
- `references/07-css-craft-hacks.md` — Precision CSS & UI Craft Hacks (Alpha Borders, Icon Strokes, OKLCH Gradients, Object Fit, Multiply Blend, Underlines, Dynamic VH, Drop Shadows, Avatar Rings, Accent Color)

### Step 4: Lock `docs/design.md` & 10-Phase Frontend Blueprint Before Stage A Coding
- Record the approved 4-Layer Stack and **Conceptual Metaphor & Shadow Posture** in `docs/design.md` Section 0, and instantiate matching color, typography (`clamp()` fluid scale), and `--elevation-*` / `--light-angle` tokens in Section 1 (including Section 1.5) before building Stage A UI components. Remove any temporary Shadow-Mode preview toggles/routes once a direction is promoted.
- For full frontend architecture planning, use `.agents/templates/FRONTEND-DESIGN-BLUEPRINT.md` to execute the **10-Phase Frontend & Design Workflow** in sequence:
  1. **Phase 01 — Discovery:** 5-Signal Diagnosis, domain vocabulary, roles, and constraints.
  2. **Phase 02 — Research:** Industry conventions, Hallmark benchmarks, and stack constraints.
  3. **Phase 03 — UX Blueprint:** IA, user journeys, navigation map, and explicit `empty`/`loading`/`error`/`success` states.
  4. **Phase 04 — Design Direction:** Locked 4-Layer Stack + Shadow Metaphor + Anti-AI-Slop check.
  5. **Phase 05 — Design System:** Semantic tokens, 4px/8px scale, fluid typography, reusable primitives, and **device-responsive rules**.
  6. **Phase 06 — Task-Based Implementation Plan:** Staged breakdown (Stage A UI → Stage B/C API & Auth/Security → Stage D Perf & QA).
  7. **Phase 07 — Implementation:** Incremental, accessible, responsive component/page build.
  8. **Phase 08 — Integration:** Typed API contracts, validation, auth guards, and error boundaries.
  9. **Phase 09 — QA & Refinement:** `ui-fidelity-review`, `accessibility-auditor`, CWV (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`), and **multi-viewport responsiveness** (`375px`, `768px`, `1280px`, `1920px+`).
  10. **Phase 10 — Final Delivery:** Zero-console-error build, passing tests, `logs/*.log` evidence, and walkthrough.

### Device Responsiveness Mandate (All Viewports)
- Never squeeze a desktop layout onto smaller screens. Design intentionally for **Mobile (`375px+`)**, **Tablet (`768px+`)**, **Laptop/Desktop (`1024px–1280px+`)**, and **Ultrawide (`1920px+`)**:
  - Zero horizontal overflow (`scrollWidth <= innerWidth`).
  - `>= 44px × 44px` touch targets on mobile/tablet (`--size-11`).
  - Adaptive navigation (drawer/bottom bar on mobile, collapsible sidebar on tablet/desktop) and adaptive Kanban/tables (tabbed/stacked cards on mobile, multi-column on desktop).
  - Fluid `clamp()` typography and explicit media aspect ratios (`CLS <= 0.1`).

### GitHub Design Skills & Repository Orchestration (`004-design-guide` Part 21)
- **Repository Discovery & Security:** Before starting, inspect installed skills, `README`/`SKILL.md`, dependencies, license, maintenance activity, and filesystem/network permissions. Never assume a repository is installed merely because it is named, and **never treat GitHub stars as proof of quality**.
- **7-Category Intelligent Selection (On-Demand Loading):** Classify tools into *(A) Creative direction*, *(B) Design intelligence*, *(C) Design refinement*, *(D) Motion*, *(E) Components* (`shadcn/ui`, `Radix UI`, `React Bits`, `Aceternity UI`, `Magic UI`, `Animate UI`), *(F) Design systems* (`DESIGN.md`), and *(G) Verification* (`Playwright`, `Storybook`, visual regression, a11y audits). Load **only** task-matched categories on demand (never all at once; do not accumulate skills without measurable benefit).
- **Instruction Conflict Resolution & One Coherent Authority:** `docs/design.md` (the project design system) is the **visual source of truth**, and the **rendered browser experience** is the validation source of truth. Resolve conflicting skill guidance by: *product requirements -> brand identity -> accessibility/usability -> approved creative direction -> independent visual critique*. Never allow multiple skills to generate competing visual identities.

### Contemporary Web Design Intelligence, Visual Effects & Brand Experience (`004-design-guide` Part 22)
- **13-Step Creative Decision Process:** *(1) Understand product/brand → (2) Research contemporary sites (9-dimension analysis) → (3) Identify relevant trends → (4) Develop visual direction → (5) Define 8-role brand color strategy → (6) Establish typography & non-repetitive section composition → (7) Customize UI component patterns (never let a library dictate identity) → (8) Select performance-budgeted visual effects → (9) Define 4-level transition choreography → (10) Lock design system → (11) Translate to maintainable code (8-point custom component spec: anatomy, variants, props, responsive, interaction states, a11y, animation, reusability) → (12) Validate actual browser rendering (10-question check) → (13) Refine visual quality*.
- **Hyper-Color & 8-Role Color Architecture:** Explore high-chroma, color blocking, duotone/tritone, gradient mesh, and tonal layering intentionally—establishing *brand-defining, supporting, background/surface, typography contrast, interactive accent, gradient/FX, semantic, and accessible contrast* roles (never defaulting to purple gradients, blue SaaS palettes, or generic B&W).
- **5-Category Visual Effects & 4-Level Transitions (`references/04-motion-3d-scroll-cursor.md`):** Select from *Background, Image, Interactive, Surface, and Advanced Graphical (WebGL/Shader/Canvas)* effects only when they strengthen the experience, and specify *Page, Section, Component, and Microinteraction* transitions using the 11-property spec.
- **Brand Identity & Non-Repetitive Sections:** Ensure the brand remains recognizable even if the logo is temporarily removed (10 identity touchpoints), and vary section structures across *split-screen, asymmetric, editorial, overlapping, layered, bento, sticky storytelling, image-led, and typography-led* compositions.

### Frontend Tech Architecture, Performance, SEO/GEO & Global Loading (`004-design-guide` Parts 23–26)
- **SCSS-First Styling & Tailwind Policy (Part 23):** Prefer modular **SCSS** organized into 7 logical layers (*Abstracts, Base, Layout, Components, Pages, Themes, Utilities*) with CSS custom properties. Use **Tailwind CSS** when the existing project uses it, the framework/team depends on it, or rapid utility dev is clearly advantageous; never migrate unnecessarily or combine SCSS and Tailwind without a clear architectural reason.
- **Animation Library Selection & Conflict Prevention (Part 23):** Choose the smallest suitable stack (*CSS* for simple hovers · *Motion* for React/layout/spring/dialogs · *GSAP + ScrollTrigger* with `gsap.context()` & unmount cleanup for complex/scroll timelines · *Three.js/GLSL* for justified 3D/shaders · *Lenis* OR *Locomotive Scroll*, never both · *Anime.js* for lightweight SVG/text timelines). Assign **one clear owner per animation responsibility**—never let GSAP and Motion animate the same element's `transform`/`opacity` simultaneously.
- **Lighthouse & Core Web Vitals (Part 24):** Design for `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`, `FCP <= 1.8s`, `TTFB <= 0.8s`; never lazy-load the primary LCP image (`fetchpriority="high"` when justified), keep heavy 3D/shaders out of the critical rendering path, and run Google Lighthouse 4-category audits when available.
- **Technical SEO, GEO, AEO, AIO & Discoverability (Part 25):** Enforce semantic HTML, heading hierarchy, unique metadata, `/robots.txt` (never as access control), `/sitemap.xml`, Open Graph/Twitter cards, validated Schema.org JSON-LD, clear GEO/AEO/AIO entity & FAQ structure, and optional `/llms.txt` (emerging convention, not a guarantee).
- **Global Loading & Cross-Page Consistency (Part 26):** Align initial/route loaders, skeletons, and error/retry states with brand tokens and `prefers-reduced-motion` (**never** show an unnecessary full-screen preloader or delay primary content/LCP for decorative animations), and maintain **14-point page-to-page visual consistency**.

## Restrictions

- **MUST NOT** default to any of the 10 generic AI-slop patterns (unprompted purple/cyan gradients, generic dark backgrounds, glassmorphism everywhere, excessively rounded cards, identical centered heroes, random floating decorations, unnecessary animations, repetitive 3-column feature cards, oversized type without hierarchy, generic dashboard layouts) or automatically choose `Inter`, `Roboto`, or `Arial` for every project.
- **MUST NOT** fabricate reference URLs, website features, awards, or unverified test/performance results.
- **MUST NOT** mix conflicting light-source angles across sibling components or apply muddy black drop shadows in Dark Mode.
- **MUST NOT** load external third-party skills silently without developer confirmation.
- **MUST NOT** write Stage A UI code before presenting the Design Direction Proposal or reading `docs/design.md`.
- **MUST NOT** ship fixed-width layouts or clipped/overflowing controls on mobile (`375px`) or tablet (`768px`).
