# Frontend & Design Architect Blueprint (10-Phase Contract)

> **Purpose:** Reusable 10-Phase UX, Design System, Motion Choreography, Device Responsiveness, and Design Director Critique blueprint invoked during `/plan-ca-agent`, `/frontend-design-ca-agent`, and `ui-ux-design-expert` before Stage A UI coding.
> **Execution Mode (`MODE A–H`):** `[e.g., MODE H: Complete Product | MODE E: Design Review | MODE F: Motion Design]`

## Phase 01 — Discovery (5-Signal Project Diagnosis)
1. **Domain & Trust Posture:** `[e.g., B2B SaaS / Developer Tool / Fintech / E-commerce]`
2. **Information Density & Cognitive Load:** `[e.g., Operational Kanban / Telemetry / Narrative]`
3. **Target Audience & Device Ergonomics:** `[Mobile-first thumb-zone / Tablet / Desktop keyboard power-user / WCAG AA]`
4. **Brand Personality & Emotional Tone:** `[e.g., Swiss Precision / Quiet Luxury / Neo-Brutalism]`
5. **Motion & Performance Budget:** `[e.g., 150ms microinteractions + prefers-reduced-motion; LCP <= 2.5s, INP <= 200ms, CLS <= 0.1]`

## Phase 02 — Live Research & Benchmarks (`>= 5` Real Examples)
- **Live Reference Log (5 Pillars — Never Fabricate; Disclose If Browsing Unavailable):** `[List >= 5 actual URLs, 11-dimension observations, and relevance]`
- **Domain UX Conventions:** `[Navigation, data density, keyboard shortcuts, accessibility expectations]`
- **Technical & Security Constraints:** `[Framework/stack, CSP/XSS/PII rules per My Resources/001-Spec-Security-guide.md]`

## Phase 03 — UX Blueprint, Information Architecture & Screen Clarity
- **Domain-Scope Surface Matrix (`.agents/domain-scopes.json` + `004-design-guide` Part 11):** Check off all applicable surfaces beyond `landing`/`home`/`login`/`dashboard`:
  - `[ ] pricing` · `[ ] catalog` · `[ ] checkout` · `[ ] detail-view` · `[ ] settings` · `[ ] billing` · `[ ] admin` · `[ ] search` · `[ ] onboarding` · `[ ] notifications` · `[ ] error-pages (404/403/500)`
- **Universal UI Component & Icon Lock (`004-design-guide` Parts 6, 11, 20–22, 26):**
  - Navigation (`top-nav`, `sidebar`, `breadcrumbs`, `tabs`, `Cmd+K`), Forms/Inputs, Data Display (`tables`, `cards`, `timelines`), Overlays (`modals`, `drawers`, `toasts`), and Domain Components (`facet-filters`, `cart-drawer`, `usage-meters`, `rbac-matrix`, `streaming-chat`/`trace-tree`).
  - **Icon Library Lock:** `[Lucide | Phosphor | Radix Icons | Tabler | Heroicons]` — single family, `stroke-width` paired to typography, `>= 44px` icon-button hit targets, `aria-hidden="true"` on decorative icons.
- **Navigation & Page Hierarchy:** `[Primary routes, mobile drawer/tabs, tablet/desktop shell]`
- **Core Task Flows:** `[1–3 primary user journeys]`
- **4-Question Screen Clarity Check:** Every screen answers: *Where am I? · What can I do? · What should I do next? · What happened after my action?*
- **Explicit State Matrix:** Every view MUST define:
  - `loading` (skeleton matching final aspect ratio — zero CLS)
  - `empty` (clear onboarding/next-step CTA)
  - `error` (recoverable message + retry action, no raw stack traces)
  - `success` (accessible confirmation / `aria-live="polite"`)

## Phase 04 — Creative Direction (3 Distinct Philosophies -> Locked Stack in `docs/design.md`)
- **3-Direction Comparison (12 Attributes Each — No Color-Only Swaps):** `[Direction A (Recommended), Direction B, Direction C — covering philosophy, personality, emotion, typography (no Inter/Roboto/Arial default), color, layout, imagery, components, motion, responsive, strengths/weaknesses]`
| Layer | Selection | Rationale |
|---|---|---|
| **1. Philosophy** | `[TBD]` | |
| **2. Interface Language** | `[TBD]` | |
| **3. Layout & Typography** | `[TBD]` | |
| **4. Motion System** | `[TBD]` | |
| **5. Shadow & Light Posture** | `[--light-angle, --elevation-0..4, --surface-rim-dark]` | |

## Phase 05 — Design System, Motion Storyboard & Device Responsiveness Matrix
- **Fluid Typography (`clamp()`):** Display, H1, H2, Body, Caption, Mono (personality-matched; no automatic `Inter`/`Roboto`/`Arial`).
- **4px/8px Spacing Scale:** `--size-1` (`4px`) to `--size-16` (`64px`).
- **Motion Storyboard & 11-Field Timeline Spec:** `[Minimal stack: CSS -> Motion -> GSAP -> Lenis; 8-question per-animation spec; 4-level transitions (Page/Section/Component/Microinteraction) + 11-property transition spec; start/end/trigger/range/duration/delay/easing/stagger/layer/overlap/exit; prefers-reduced-motion]`
- **Styling & Animation Ownership (`004-design-guide` Part 23):** `[SCSS 7-layer (Abstracts/Base/Layout/Components/Pages/Themes/Utilities) or Tailwind policy (never mix without reason); single-owner stack: CSS / Motion / GSAP (gsap.context() + ScrollTrigger cleanup) / Three.js+GLSL / Lenis OR Locomotive Scroll / Anime.js]`
- **Global Loading Experience (`004-design-guide` Part 26):** `[Branded initial/route loaders, skeletons, Suspense fallbacks, error/retry states, reduced-motion fallbacks — never block primary content or harm LCP]`
- **Brand Identity & Section Rhythm (`004-design-guide` Part 22 §§6–7):** `[10 brand touchpoints + Logo-Removed Recognizability Test; non-repetitive section compositions (split-screen, asymmetric, editorial, bento, sticky storytelling) + 5-category FX budget]`
- **CSS Micro-Craft Tokens (`docs/design.md` §1.6 & `references/07-css-craft-hacks.md`):** Alpha borders, paired SVG `stroke-width`, `oklch` gradients, `object-fit`/`object-position`, `mix-blend-mode` + `isolation: isolate`, `text-underline-offset`, `100dvh`/`100svh`, `filter: drop-shadow()` vs `box-shadow`, `inset` avatar rings, and native `accent-color`.
- **Device Breakpoint Architecture (Zero Horizontal Overflow):**
  - **Mobile (`375px–639px`):** Single-column / tabbed views, `>= 44px × 44px` touch targets (`--size-11`), drawer/bottom nav.
  - **Tablet (`768px–1023px`):** 2-column adaptive grid, collapsible rail/sidebar.
  - **Laptop/Desktop (`1024px–1535px`):** Multi-column workspace, keyboard shortcuts.
  - **Ultrawide (`1920px+`):** `max-width` container caps to preserve readable line lengths.

## Phase 06 — Task-Based Implementation Plan (Staged)
- **Stage A (Frontend-First Sensory Demo):** Tokens → UI primitives → Responsive pages → Interactive states.
- **Stage B (Backend & Persistence):** Typed API/Zod contracts → Optimistic/error-handled data flows.
- **Stage C (Auth, Security & Permissions):** Session guards, CSRF/XSS-safe rendering, PII-free logs.
- **Stage D (Testing, CWV & QA):** Automated tests, `ui-fidelity-review`, `accessibility-auditor`, multi-viewport verification.

## Phases 07–10 — Execution & Verification Checklist
- [ ] Phase 07: Incremental implementation using design tokens & reusable primitives (no ad-hoc hex/shadow literals)
- [ ] Phase 08: API/auth integration & `loading`/`empty`/`error`/`success` states verified
- [ ] Phase 09: `375px`, `768px`, `1280px`, `1920px+` responsiveness (`scrollWidth <= innerWidth`), CSS Micro-Craft audit, **13-Category (`1–10`) Design Director Critique** screenshot loop (`ui-fidelity-review`), 12-item Anti-Generic & 8-question Originality Audit, **14-point Cross-Page Visual Consistency** & no LCP-blocking preloaders, **Google Lighthouse 4-category + CWV** (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`, `FCP <= 1.8s`, `TTFB <= 0.8s`), **Technical SEO/GEO/AEO/AIO** (`/robots.txt`, `/sitemap.xml`, JSON-LD, optional `/llms.txt`), WCAG 2.2 AA contrast, `prefers-reduced-motion`, zero console errors, zero Lorem Ipsum
- [ ] Phase 10: **8-Category (`A–H`) Final Production Checklist** verified across Chrome/Edge/Firefox/Safari/mobile, passing build/test suite logged in `logs/test.log` + `walkthrough.md` (disclose any untested items; never fabricate scores)
