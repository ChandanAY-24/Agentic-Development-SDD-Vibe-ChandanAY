---
name: ui-fidelity-review
description: "Compare implemented UI against docs/design.md and feature acceptance criteria; report deviations with evidence."
---

# Skill: ui-fidelity-review

<!-- SDD-VIBE-3D-DIAGRAM -->
![Staged Web App Development Pipeline](../../../docs/diagrams/workflow-staged-web-dev.svg)

**Purpose:** Execute Visual Quality Control and an independent **Design Director Critique** of implemented frontend components and Phase 2 sensory demos against `docs/design.md`, `docs/design-patterns.md`, responsive breakpoints, interaction states, and `AC-FEAT###-##` UI criteria. Never judge an implementation exclusively from source code.

## Trigger

- **MUST** invoke during Phase 2 visual sign-off (`/run-ca-agent`) and whenever UI components, stylesheets, or layouts are modified.

## Inputs

- **MUST** read `AGENTS.md`, `docs/design.md`, `docs/design-patterns.md`, `docs/accessibility.md`, and the active feature spec in `docs/features/`.

## Workflow

0. **Anti-Generic Quality Check, Originality Audit & Screen Clarity:**
   - Verify `docs/design.md` Section 0 has a locked **4-Layer Design Stack** (Philosophy, Interface Language, Layout/Typography, Motion) and **Conceptual Metaphor & Shadow Posture** from `docs/design-patterns.md` (or a documented Designer/Developer custom choice).
   - Run the **12-Item Anti-Generic Check**: inspect for generic AI layouts, repetitive card grids, unnecessary gradients, excessive rounded corners, weak typography (or unprompted `Inter`/`Roboto`/`Arial`), random decorations, poor whitespace, inconsistent components, unnecessary animation, weak mobile composition, **placeholder content** (Lorem Ipsum), and unfinished interaction states.
   - Run the **8-Question Originality Audit** (*predictable layout? repetitive components? distinctive hero? appropriate typography? recognizable brand identity? consistent imagery? intentional motion? designed vs assembled?*) and **4-Question Screen Clarity Check** (*Where am I? What can I do? What should I do next? What happened after my action?*).
   - Run the **Part 22 Visual Design Validation & Logo-Removed Test (`004-design-guide` Part 22 §§6, 10):** Verify the rendered site looks contemporary, has recognizable brand identity even with the logo temporarily removed, uses intentional color & value-adding FX, avoids repetitive section structures, and retains design intent on mobile.
   - Run the **Part 23–26 Architecture, Global Loading & Cross-Page Consistency Checks:** Confirm single-owner animation control (no competing GSAP/Motion `transform`/`opacity` loops; `ScrollTrigger` cleanup), verify **no unnecessary full-screen preloader** delays primary content or harms LCP, verify **14-point page-to-page visual consistency** across all active domain surfaces (`landing`, `home`, `login`, `pricing`, `catalog`, `checkout`, `detail-view`, `settings`, `billing`, `admin`, `search`, `dashboard`, `onboarding`, `error-pages` per `docs/design-patterns.md` §14), verify **single-family icon parity** (`stroke-width`, `>= 44px` icon-button hit targets, `aria-hidden="true"` vs `aria-label`), and confirm zero broken links/images.
   - When reviewing a vibecoded or AI-looking UI, apply [`heydamir/unslop`](https://github.com/heydamir/unslop) (`Mode 2` — redline UI & copy review; never mix with `taste-skill`) to scrub generic AI defaults and turn it into an intentional designed interface.
1. **Design Token, Elevation & CSS Micro-Craft Audit:**
   - Verify colors, spacing, radii, `--elevation-0`..`--elevation-4` shadow tokens, `--light-angle` consistency, dark-mode `--surface-rim-dark` parity, and font scales match `docs/design.md` CSS custom properties / theme tokens (zero hardcoded off-palette hex values or ad-hoc `box-shadow` literals).
   - Verify **CSS Craft Hacks** (`docs/design-patterns.md` §9 & `references/07-css-craft-hacks.md`): adaptive alpha borders (except Neo-Brutalist solid ink styles), paired `stroke-width` on SVG icons, `oklch` gradient interpolation with fallbacks, `object-fit` + `object-position` (`50% 20%` on portraits) + `aspect-ratio`, `isolation: isolate` alongside `mix-blend-mode: multiply`/`screen`, `text-underline-offset` + `text-decoration-thickness`, `100dvh`/`100svh` dynamic viewport units, `filter: drop-shadow()` on transparent cutouts vs `box-shadow` on cards, `inset` avatar inner hairlines + canvas-gap rings, and native `accent-color`.
   - Confirm any temporary Stage A **Shadow-Mode Design Preview** routes or `[data-shadow-preview]` toggles have been cleanly promoted or removed before Stage B sign-off.
2. **Responsive Breakpoint Verification:**
   - Inspect layout behavior across mobile (`375px`), tablet (`768px`), desktop (`1280px`), and ultrawide (`1920px+`) viewports; confirm zero horizontal overflow or clipped controls.
3. **Interactive State & Micro-Interaction Check:**
   - Verify all interactive elements implement `hover`, `focus-visible`, `active`, `disabled`, `loading`, and `empty`/`error` states.
   - For any component, motion, popup, or toast pattern selected from `.agents/skills/ui-ux-design-expert/references/`, verify `prefers-reduced-motion` fallbacks, keyboard navigation (`Esc`/focus trap for popups & menus), and ARIA live regions for toasts/live search.
4. **Contrast & Visual Hierarchy Check:**
   - Confirm text/background contrast meets **WCAG 2.2 AA** (`4.5:1` normal text, `3:1` large text/UI) and primary CTAs maintain clear visual hierarchy.
5. **Design Director Critique (`1–10` Scoring & Screenshot Refinement Loop):**
   - Act as an independent senior design director reviewing the **actual rendered screenshots** (do not defend previous work, do not inflate scores, and do not claim award-winning quality without evidence).
   - Score all **13 categories (`1–10`)**: *Art direction · Originality · Typography · Visual hierarchy · Composition · Brand identity · Color · Spacing · Component quality · Interaction design · Responsive design · Accessibility · Overall polish*.
   - For every weak category: identify the exact problem -> explain why -> propose concrete improvement -> implement -> capture updated screenshots -> review again.
6. **Deviation Report & 12-Point Acceptance Gate:**
   - Output a structured fidelity report with the 13-category scorecard, matched tokens, visual/layout deviations with file/line references, and pass/fail status against the 12-point Final Acceptance Criteria.

## Restrictions

- **MUST NOT** sign off on UI fidelity without inspecting the actual rendered DOM/CSS or live demo screenshots.
- **MUST NOT** inflate Design Director Critique scores or claim unverified testing/performance results.
- **MUST NOT** introduce unapproved visual libraries or break existing theme tokens (`light`/`dark` parity).
- **MUST NOT** implement backend business logic during a UI fidelity review.