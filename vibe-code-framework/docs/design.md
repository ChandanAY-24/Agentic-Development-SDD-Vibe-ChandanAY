# Visual Design & UI System Contract

> **Document class:** Living feature/specification  
> **Framework:** Vibe-Code  
> **Guideline baseline:** 2.0.0  
> **Status:** Template; project-specific instantiation requires review

<!-- SDD-VIBE-3D-DIAGRAM -->
![Staged Web App Development Pipeline](diagrams/workflow-staged-web-dev.svg)

## Purpose

Design system standards, design tokens, responsive layout rules, component state coverage, and visual accessibility contracts.

## Agent read trigger

**MUST** read or consult this file: Before designing or modifying UI components, pages, layout systems, styles, or accessibility features.

---

## 0. Project Design Direction Contract (4-Layer Stack)

Before writing Stage A UI components, consult [`design-patterns.md`](design-patterns.md) and lock the project's intentional **4-Layer Design Stack** (either the agent's #1 project-concept recommendation, a ranked alternative, or the designer/developer's own custom choice). Do **not** fall back to unprompted generic AI-generated defaults:

| Layer | Locked Choice | Rationale / Domain Fit |
|---|---|---|
| **1. Primary Philosophy** | `[TBD: e.g., Swiss / International Style, Neo-Brutalism, Quiet Luxury]` | Matches product domain & user expectations |
| **2. Interface Language** | `[TBD: e.g., Bento Grid + Flat Design, Dark UI]` | Defines surface depth, borders, and elevation |
| **3. Layout & Typography** | `[TBD: e.g., Modular Grid + Neo-Grotesque / Monospace]` | Establishes hierarchy and scannability |
| **4. Motion System** | `[TBD: e.g., Microinteraction Design (150ms ease-out)]` | Functional feedback without decorative bloat |
| **5. Conceptual Metaphor & Shadow Posture** | `[TBD: e.g., Precision Instrument (180deg light, hairline + tonal step)]` | Coherent spatial depth, light-source physics & dark-mode parity |
| **6. Styling & Animation Ownership** | `[TBD: SCSS 7-layer (default) or Tailwind; single-owner CSS/Motion/GSAP/Lenis/Three.js]` | Prevents styling bloat & competing transform/opacity loops (`design-patterns.md` §12) |

---

## 1. Design Tokens Specification

> **Starter Preset Note:** The Dark/Light palette below is an example *Glassmorphism / Dark UI* preset. Replace token values (or adopt a starter preset from [`design-patterns.md`](design-patterns.md)) to match the 4-Layer Design Stack locked in Section 0.

### 1.1 Color Roles & Semantic Palette
| Token Name | Dark Mode | Light Mode | Semantic Purpose |
|---|---|---|---|
| `--bg-canvas` | `#070a11` | `#f8fafc` | Deep background canvas |
| `--bg-surface` | `rgba(15, 23, 42, 0.65)` | `rgba(255, 255, 255, 0.90)` | Glassmorphism cards / panels |
| `--border-subtle` | `rgba(255, 255, 255, 0.08)` | `rgba(0, 0, 0, 0.08)` | Subtle container dividers |
| `--primary-accent` | `#06b6d4` (Cyan) | `#0284c7` (Sky Blue) | Interactive actions, active states |
| `--secondary-accent` | `#38bdf8` (Sky) | `#0369a1` (Deep Sky) | Secondary brand emphasis, supporting highlights |
| `--success-state` | `#10b981` (Emerald) | `#059669` (Emerald) | Passing tests, success alerts |
| `--warning-state` | `#f59e0b` (Amber) | `#d97706` (Amber) | Pending actions, warnings |
| `--error-state` | `#ef4444` (Crimson) | `#dc2626` (Crimson) | Failing tests, error boundaries |
| `--text-main` | `#f8fafc` | `#0f172a` | High-contrast body typography |
| `--text-muted` | `#94a3b8` | `#64748b` | Secondary descriptions, captions |

### 1.2 Typography Hierarchy

> **Typography Anti-Default Rule:** Choose fonts based on the product's personality from Google Fonts or reputable foundries. Do **not** automatically choose `Inter`, `Roboto`, or `Arial` for every project. Target readable prose line lengths (`60ch–75ch`).
| Role | Size | Weight | Line Height | Letter Spacing |
|---|---|---|---|---|
| **Display / Hero** | `2.25rem` (36px) | `700` (Bold) | `1.2` | `-0.02em` |
| **H1 Headline** | `1.50rem` (24px) | `600` (SemiBold) | `1.3` | `-0.01em` |
| **H2 Section** | `1.125rem` (18px) | `600` (SemiBold) | `1.4` | `0` |
| **Body (Main)** | `0.875rem` (14px) | `400` (Regular) | `1.5` | `0` |
| **Caption / Badge** | `0.75rem` (12px) | `500` (Medium) | `1.4` | `+0.02em` |
| **Code / Mono** | `0.8125rem` (13px)| `400` (Regular) | `1.5` | `0` (JetBrains Mono) |

### 1.3 Standardized Sizing & Spacing Scale (4px/8px Grid)
All UI components, padding, margins, card dimensions, and iconography MUST strictly adhere to the standardized 4px/8px modular scale:

| Token | Dimension | Rem Equiv. | Standardized UI Application |
|---|---|---|---|
| `--size-1` | `4px` | `0.25rem` | Micro-spacing, inline badges, tight borders |
| `--size-2` | `8px` | `0.50rem` | Icon gaps, compact chip padding, form field vertical gutters |
| `--size-3` | `12px` | `0.75rem` | Mobile card gutters, button horizontal padding (compact) |
| `--size-4` | `16px` | `1.00rem` | Standard component padding, base input height offsets |
| `--size-5` | `20px` | `1.25rem` | Section gutters, standard icon bounding boxes |
| `--size-6` | `24px` | `1.50rem` | Card padding, header heights, desktop grid gutters |
| `--size-8` | `32px` | `2.00rem` | Modal dialog gutters, container padding |
| `--size-11` | `44px` | `2.75rem` | **Minimum Touch Target** (WCAG 2.1 AA accessibility requirement) |
| `--size-12` | `48px` | `3.00rem` | Standard button and input field height |
| `--size-16` | `64px` | `4.00rem` | Navigation bar heights, major milestone spacing |

### 1.4 Standardized Image & Media Sizing Matrix
All imagery, illustrations, raster thumbnails, video embeds, and diagram wrappers MUST adhere strictly to the standardized aspect ratios, dimensions, and Cumulative Layout Shift (CLS) prevention rules:

| Media Category | Standard Aspect Ratio | Standard Dimensions (Width × Height) | Object Fit | Bounding Container / Usage |
|---|---|---|---|---|
| **Avatar (Small)** | `1:1` (Square) | `32px × 32px` | `cover` | Table rows, compact author chips, comment lists |
| **Avatar (Medium)** | `1:1` (Square) | `40px × 40px` | `cover` | Standard navigation bar, user dropdown menu, roster cards |
| **Avatar (Large)** | `1:1` (Square) | `64px × 64px` (or `80px × 80px`) | `cover` | Profile edit pages, user header cards |
| **Thumbnail (Square)** | `1:1` (Square) | `80px × 80px` | `cover` | Attachment previews, small list item thumbnails |
| **Thumbnail (Standard)**| `4:3` (Standard) | `120px × 90px` | `cover` | Course catalog previews, blog list item thumbnails |
| **Card Media / Feature** | `16:9` (Widescreen) | `320px × 180px` (or `400px × 225px`)| `cover` | Bento grid dashboard cards, feature showcase cards |
| **Hero / Banner (Desktop)**| `16:9` (Widescreen) | `1200px × 675px` (or `1920px × 1080px`)| `cover` | Hero section backgrounds, marketing landing banners |
| **Panoramic / Analytics**| `21:9` (Ultrawide) | `1440px × 617px` | `cover` | Ultrawide header banners, financial chart wrappers |
| **Diagram SVG Viewport** | `16:9` or `2:1` | Max `960px` fluid width (`auto` height) | `contain` | Documentation architecture cards, workflow swimlanes |

#### Cumulative Layout Shift (CLS) & Layout Rules:
1. **Explicit Dimensions & Aspect Ratio:** All `<img>` tags and Next.js `<Image />` components MUST specify explicit `width` and `height` attributes (or `fill` with an `aspect-ratio` container) to reserve layout space prior to asset load.
2. **Object Fit & Focal Position:** Use `object-fit: cover` with `object-position: 50% 20%` on portraits/avatars so faces are never cropped, and `object-fit: contain` for product shots, logos, and diagrams.
3. **Skeleton Shimmer Loading:** Every dynamic image MUST render a background skeleton placeholder matching the exact aspect ratio during loading state to prevent jarring content reflow.
4. **Corner Radii Tokens:** Imagery inherits consistent border radii: `--radius-sm` (`4px` for avatars), `--radius-md` (`8px` for thumbnails/cards), and `--radius-lg` (`12px` for dialogs/hero media).

### 1.5 Elevation, Shadow & Light-Source Tokens
All surface layering MUST reference semantic elevation tokens aligned with the locked **Conceptual Metaphor** in Section 0 (never hardcoded ad-hoc `box-shadow` literals):

| Token Name | Light Mode | Dark Mode | Elevation / Metaphor Role |
|---|---|---|---|
| `--light-angle` | `180deg` (Overhead) | `180deg` (Overhead) | Consistent directional light source across components |
| `--elevation-0` | `none` | `none` | Base canvas, flat editorial surfaces |
| `--elevation-1` | `0 1px 2px rgba(15,23,42,0.06), 0 1px 1px rgba(15,23,42,0.04)` | `inset 0 1px 0 rgba(255,255,255,0.06)` | Raised cards, interactive tiles, subtle surface lift |
| `--elevation-2` | `0 4px 12px rgba(15,23,42,0.08), 0 2px 4px rgba(15,23,42,0.04)` | `0 4px 12px rgba(0,0,0,0.40), inset 0 1px 0 rgba(255,255,255,0.08)` | Sticky headers, dropdowns, floating toolbars |
| `--elevation-3` | `0 12px 28px rgba(15,23,42,0.12), 0 4px 8px rgba(15,23,42,0.06)` | `0 12px 28px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.10)` | Popovers, command palettes, drawers |
| `--elevation-4` | `0 24px 48px rgba(15,23,42,0.16), 0 8px 16px rgba(15,23,42,0.08)` | `0 24px 48px rgba(0,0,0,0.65), inset 0 1px 0 rgba(255,255,255,0.12)` | Modal dialogs, top-layer overlays |
| `--surface-rim-dark` | `transparent` | `rgba(255, 255, 255, 0.08)` | Top-edge specular rim highlight for dark-mode depth |

> **Silhouette vs. Container Rule:** Use `box-shadow` (`--elevation-1`..`--elevation-4`) for rectangular containers, and `filter: drop-shadow(...)` for transparent PNGs, SVGs, and clipped silhouettes.

### 1.6 CSS Craft & Micro-Detail Tokens
Standardized micro-craft tokens for high-polish UI execution (see [`design-patterns.md` §9](design-patterns.md#9-precision-css--ui-craft-hacks-10-production-micro-rules) and `.agents/skills/ui-ux-design-expert/references/07-css-craft-hacks.md`):

| Token Name | Light Mode | Dark Mode | Craft Purpose |
|---|---|---|---|
| `--border-alpha` | `rgba(15, 23, 42, 0.10)` | `rgba(255, 255, 255, 0.10)` | Adaptive translucent borders (omit in Neo-Brutalism) |
| `--icon-stroke-width` | `1.5px` | `1.5px` | Optical SVG stroke pairing with body typography |
| `--underline-offset` | `0.2em` | `0.2em` | Descender-safe link underline offset |
| `--underline-thickness` | `1.5px` | `1.5px` | Crisp editorial link underline weight |
| `--avatar-ring-inner` | `rgba(15, 23, 42, 0.10)` | `rgba(255, 255, 255, 0.14)` | `inset` hairline separating bright avatars from canvas |
| `--avatar-ring-gap` | `var(--bg-canvas)` | `var(--bg-canvas)` | Canvas-colored separator before status/stack ring |
| `--viewport-full` | `100dvh` (`100vh` fallback) | `100dvh` (`100vh` fallback) | Mobile address-bar-safe full-height shells & drawers |
| `--viewport-hero` | `100svh` (`100vh` fallback) | `100svh` (`100vh` fallback) | Stable initial-load hero height without toolbar jumps |
| `--drop-shadow-alpha` | `0.14` | `0.38` | `filter: drop-shadow()` opacity for transparent cutouts |

---

## 2. Dynamic Responsive Breakpoints Matrix

Layouts must be 100% fluid and auto-responsive across **6 device tiers** (*Small mobile, Large mobile, Tablet, Laptop, Desktop, Large desktop*). Fixed widths (e.g. `1440px`) are strictly prohibited. **Do not simply shrink desktop layouts**—reconsider content order, navigation, typography scale, grid structure, component arrangement, image cropping, interaction behavior, touch targets (`>= 44px`), and spacing at each tier.

![Responsive Layout Breakpoint Scale](diagrams/design-responsive-breakpoints.svg)

| Breakpoint Name | Viewport Width | Grid Behavior | Padding / Gutters |
|---|---|---|---|
| **Mobile (`sm`)** | `< 640px` | Single column stack; full-width cards | `12px` gutters |
| **Tablet (`md`)** | `640px – 1024px` | 2-column bento grid; collapsible sidebars | `16px` gutters |
| **Desktop (`lg`)** | `1024px – 1440px`| 3 to 4 columns (`minmax(300px, 1fr)`) | `20px` gutters |
| **Ultra-Wide (`xl/2k/4k`)** | `> 1440px` | 100% fluid auto-fill grid; no max-width clamping | `24px` gutters |

---

## 3. Comprehensive Component State Matrix

> **Visual Reference:** For 35 illustrated UI/UX states and WCAG 2.2 modal keyboard guidance, see [`developer-resources.md`](developer-resources.md) (*35 UI & UX States Visual Guide*).

Every interactive component MUST explicitly define and test the following 8 states:

| State | Visual Treatment | Accessibility (A11y) Requirement |
|---|---|---|
| **Default** | Standard background, clear readable contrast ratio (> 4.5:1). | Semantic role, aria-label if icon-only. |
| **Hover** | Subtle scale (`scale(1.02)`), elevated brightness or glow. | Never hover-dependent for mobile touch. |
| **Active / Pressed** | Slight indentation (`scale(0.98)`), accent ring. | Visual feedback within 50ms. |
| **Focus Visible** | 2px high-contrast outline (`outline-offset: 2px`). | Complete keyboard tab-order navigation. |
| **Disabled** | `opacity: 0.5`, `cursor: not-allowed`. | `aria-disabled="true"`, excluded from tab order. |
| **Loading** | Animated skeleton pulse or spinner with layout stability. | `aria-busy="true"`, screen reader announcement. |
| **Empty State** | Clean illustrative placeholder + action prompt. | Clear descriptive text of missing data. |
| **Error State** | Red border/glow (`--error-state`), descriptive inline message. | `aria-invalid="true"`, `aria-describedby` error text. |

---

## 4. Visual Verification, Information Architecture & Quality Gates

- **MUST** achieve **WCAG 2.2 AA** compliance across all components.
- **MUST** support dynamic light/dark theme switching without layout flashes (FOUC).
- **MUST** verify responsive scaling using dynamic viewport testing across ultra-wide, desktop, tablet, and mobile form factors (including mobile Safari / Android Chrome touch ergonomics).
- **Screen Clarity (4 Questions):** Every screen must communicate: *(1) Where am I? (2) What can I do? (3) What should I do next? (4) What happened after my action?*
- **Zero Placeholder Copy:** All headlines, CTAs, sample data, empty states, and error messages must use realistic, domain-authentic copy (no Lorem Ipsum).
- **Design Director Critique & 12-Point Acceptance:** Before Stage A sign-off, pass `ui-fidelity-review` including the **13-category (`1–10`) Design Director Critique** screenshot refinement loop and **12-Point Final Acceptance Criteria** (do not claim unverified testing or performance results).
- **Global Loading & Cross-Page Consistency (`004-design-guide` Part 26):** Align initial/route loaders, skeletons, and error/retry states with brand tokens and `prefers-reduced-motion` (never block available primary content or harm LCP); verify **14-point page-to-page visual consistency** and zero broken links/images/placeholder copy.
- **Performance, SEO/GEO & 8-Category Production Gate (`004-design-guide` Parts 24–26):** Meet Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`, `FCP <= 1.8s`, `TTFB <= 0.8s`), run Google Lighthouse 4-category audits, validate semantic HTML + Schema.org JSON-LD + `/robots.txt` + `/sitemap.xml` (+ optional `/llms.txt`), and pass the **8-Category (`A–H`) Final Production Checklist** with observed evidence only.

---

## 5. Staged Web Application Lifecycle (Frontend-First Verification)

For websites and web applications, development MUST follow strict staged sequencing:
1. **Stage A (Frontend First & Interactive Demo):** Build UI components, responsive layouts, mock data state, and interactive controls first. Run `/run-ca-agent` and verify design aesthetics, user flows, and features interactively in the browser during a live demo.
2. **Stage B (Backend Integration):** Only after frontend design, layout, and feature workflows are completely approved by the developer during the demo run, proceed to backend API implementation and database persistence.
3. **Stage C (Security & Hardening):** Implement authentication, permissions, and security controls.
4. **Stage D (Production Readiness):** Run automated test suites and finalize deployment checklists.

## Evidence and change control

- **MUST** record owner, revision/date, relevant approval reference, and traceable evidence in the applicable project instantiation.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision; route feature behavior through approved versioned specs and `docs/CHANGELOG.md`.
- **SHOULD** keep links to canonical artifacts instead of duplicating definitions.

## Vibe-Code enforcement

- **MUST** verify the latest approved feature spec version before changing implementation.
- **MUST** stop if this document conflicts with approved guidelines; pursue a guideline revision rather than an implicit exception.