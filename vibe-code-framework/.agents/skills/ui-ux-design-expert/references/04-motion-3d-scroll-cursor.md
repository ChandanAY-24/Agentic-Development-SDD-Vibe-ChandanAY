# Reference 04: Motion, 3D Effects, Scroll, Sliders, Menus, Text & Loaders

> **Categories covered:** 14. Image Sliders · 15. Menu Animations · 17. 3D Effects · 19. Card Hover Effects · 21. Scroll Effects · 23. Cursor Effects · 25. Text Animations · 28. Loading Screens · 30. Shaders & Generative Surfaces  
> **Usage:** Load when designing interactive galleries, navigation menus, 3D showcases, card microinteractions, scroll storytelling, cursor effects, kinetic typography, shaders, or loading states. **Every pattern here MUST respect `prefers-reduced-motion: reduce`.**

---

## Cinematic Motion, Scroll Storytelling & Library Orchestration (`004-design-guide` Parts 7, 19, 22 & 23)

1. **8-Question Per-Animation Spec:** Before writing motion code, define: *(1) Purpose, (2) Trigger, (3) Moving element, (4) Changed properties (prefer `transform` & `opacity`), (5) Duration, (6) Easing/spring, (7) Interruption behavior, (8) `prefers-reduced-motion` fallback*.
2. **4-Level Transition Taxonomy & 11-Property Spec (Part 22 §4):** Connect transitions across **Page Transitions** (fade, slide, scale, reveal, mask, shared-element, route choreography), **Section Transitions** (full-bleed, background shifts, overlapping, sticky scenes, scroll-based scene changes), **Component Transitions** (dropdowns, menus, accordions, modals, tabs, drawers, card expansion, search), and **Microinteractions** (button press, nav indicators, icon morphs, focus, validation, counters, progress). Define all **11 properties**: *Initial visual state · Trigger · Intermediate states · Final visual state · Duration · Easing · Direction · Transform origin · Stagger & delay · Interruption behavior · `prefers-reduced-motion` alternative*.
3. **5-Category Visual Effects Performance Matrix (Part 22 §3):** Select only effects that strengthen depth/storytelling without hurting maintainability: *Background FX* (gradient mesh, radial light, grain, SVG FX), *Image FX* (clip-path, morph, duotone, blend modes, parallax), *Interactive FX* (magnetic buttons, spotlight, 3D card tilt, dynamic borders), *Surface FX* (frosted glass, translucent layers, soft/key shadows), and *Advanced Graphical FX* (WebGL/3D/shaders/Canvas/particles — lazy-loaded with static reduced-motion fallback).
4. **Library Selection Matrix & Conflict Prevention (Part 23):** Choose the smallest suitable stack (*CSS* for simple hovers · *Motion* for React/layout/spring/modals · *GSAP + ScrollTrigger* using named timelines, labels, `gsap.context()`, and unmount/route cleanup for complex/scroll timelines · *Three.js/GLSL* for justified 3D/shaders kept out of the critical rendering path · *Lenis* OR *Locomotive Scroll*, never both · *Anime.js* for lightweight SVG/text timelines). Assign **one clear owner per animation responsibility**—never let GSAP and Motion animate the same element's `transform`/`opacity` simultaneously.
5. **5 Cinematic Zoom Archetypes:** *Hero Zoom-In*, *Hero Zoom-Out*, *Image-to-Fullscreen*, *Depth Zoom (foreground/mid/background)*, and *Product Zoom*.
6. **11-Field Timeline Choreography Spec (Per Animated Section):** Define *Start state · End state · Trigger · Scroll progress range · Duration/progression · Delay · Easing · Stagger · Layer order · Overlap · Exit transition*.
7. **Scroll, Loading & Accessibility Guardrails (Parts 19, 24 & 26):** Zero layout shifts, zero accidental horizontal overflow, zero scroll hijacking, never trap users in pinned scenes, never animate every heading the same way, **never** block available primary content or harm LCP with an unnecessary full-screen preloader, and provide simpler responsive fallbacks on mobile when complex scroll/3D scenes cannot run reliably.

---

## Category 14: Image Sliders (10 Patterns)

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit | Accessibility & Motion Guardrail |
|---|---|---|---|
| **Fade Slider** | Cross-dissolve hero/gallery slides | *Quiet Luxury*, *Editorial* | Provide Prev/Next buttons + slide indicator dots |
| **Swipe Cards** | Touch/drag deck (Tinder-style or mobile showcase) | *Mobile-First*, *Consumer* | Add keyboard/button controls (`Previous` / `Next`) |
| **Ken Burns** | Slow subtle pan-and-zoom on editorial photography | *Editorial*, *Luxury* | Freeze pan/zoom under `prefers-reduced-motion` |
| **Thumbnail Strip** | Main image paired with clickable thumbnail row below | *E-Commerce*, *Portfolio* | Mark active thumbnail with `aria-current="true"` |
| **Netflix Row** | Horizontal scrollable media rail with edge fade & arrow buttons | *Media*, *Marketplace* | Support `scroll-snap-type: x mandatory` + keyboard arrow scrolling |
| **Before & After** | Interactive split-handle slider comparing two images | *SaaS*, *Design / Photo* | Make divider handle focusable (`role="slider"`, `ArrowLeft`/`ArrowRight`) |
| **Stacked Deck** | Overlapping card stack cycling front-to-back | *Tactile Desk*, *Creative* | Clear `1 / N` counter + Prev/Next buttons |
| **Infinite Marquee** | Continuous horizontal strip of logos, cards, or photos | *SaaS*, *Agency* | Pause on hover/focus and under `prefers-reduced-motion`; `aria-hidden` on duplicated track |
| **Zoom Gallery** | Click-to-zoom lightbox with smooth shared-element transition | *E-Commerce*, *Editorial* | Trap focus in lightbox; `Esc` closes and restores focus |
| **Polaroids** | Tilted instant-photo cards with handwritten/mono captions | *Creative*, *Community* | Keep tilt subtle (`<= 4deg`) so captions remain legible |

---

## Category 15: Menu Animations (10 Patterns)

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit | Accessibility & Motion Guardrail |
|---|---|---|---|
| **Hamburger Morph** | 3-line icon smoothly morphing into `×` on toggle | *All Responsive Stacks* | `aria-expanded` + `aria-controls` on `<button>` |
| **Fullscreen Overlay** | Editorial full-viewport nav takeover with oversized links | *Editorial*, *Agency* | Focus trap + `Esc` to close; lock body scroll |
| **Slide Drawer** | Off-canvas left/right navigation panel | *Mobile*, *Dashboard* | Return focus to trigger on close |
| **Circle Expand** | Radial clip-path reveal expanding from menu button | *Creative*, *Modern Web* | Instant opacity reveal under `prefers-reduced-motion` |
| **Bottom Sheet** | Mobile thumb-zone drawer sliding up from bottom edge | *Mobile-First*, *PWA* | Include visible close button alongside swipe-down |
| **Top Bar Pill** | Floating pill navbar with sliding active-tab indicator | *AI-Native*, *Modern SaaS* | Ensure sticky pill never obscures focused elements (`scroll-margin-top`) |
| **Dropdown Stagger** | Submenu items cascading in (`20–40ms` stagger) | *Swiss SaaS*, *Editorial* | Keep total cascade `< 200ms` so navigation feels instant |
| **Radial Menu** | Circular pie/hub menu around trigger point | *Creative Tools*, *Canvas* | Provide linear keyboard tab order fallback |
| **Mega Menu** | Multi-column structured dropdown with icons & descriptions | *Enterprise*, *E-Commerce* | Support `Esc` close and hover-intent delay |
| **Command Palette** | `Cmd+K` / `Ctrl+K` modal search & action launcher | *Developer Tool*, *SaaS* | `role="dialog"`, `aria-modal="true"`, arrow-key navigation |

---

## Category 17: 3D Effects (10 Patterns)

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit | Accessibility & Motion Guardrail |
|---|---|---|---|
| **Rotating Cube** | 6-face CSS 3D cube for feature/category switching | *Experimental*, *Gaming* | Provide face-selector buttons; static view under reduced motion |
| **3D Text** | Extruded or perspective-tilted display headline | *Neo-Brutalism*, *Creative* | Keep DOM text clean; use `text-shadow` or decorative layers `aria-hidden` |
| **Coverflow** | Perspective-angled horizontal carousel focusing center item | *Media*, *Portfolio* | Keyboard `ArrowLeft`/`ArrowRight` + clear focus indicator |
| **Floating Phone** | Perspective device frame with subtle hover/scroll tilt | *Mobile App*, *Fintech* | Static render under `prefers-reduced-motion` |
| **Folding Cards** | Accordion/origami unfold revealing secondary details | *Tactile Desk*, *Editorial* | Instant expand/collapse under `prefers-reduced-motion` |
| **Tilted Stack** | Layered perspective cards fanning on hover | *Creative*, *SaaS* | Maintain `>= 4.5:1` text contrast on top card |
| **Flip Book** | Page-turn 3D transition for catalogs, lookbooks, or ebooks | *Publishing*, *Editorial* | Provide standard Prev/Next page controls |
| **Isometric City** | Isometric 3D architectural/workflow diagram | *Infra*, *Cloud / Fintech* | Provide accessible text legend/list for interactive nodes |
| **Carousel Ring / 3D Carousel** | Cylindrical/perspective 3D ring of showcase items (`Three.js` / CSS 3D) | *Creative*, *3D Web*, *Showcase* | Pause auto-spin on hover/focus; keyboard `ArrowLeft`/`ArrowRight` fallback |
| **Scroll 3D** | Scroll-scrubbed 3D camera, mesh, or perspective choreography (`Three.js` + `GSAP ScrollTrigger`) | *Product Launch*, *Spatial* | Render static keyframe pose under `prefers-reduced-motion`; lazy-load WebGL canvas |
| **Room Box** | Interactive 3D perspective room/stage container | *Spatial*, *Gaming / Interior* | Always offer 2D fallback controls |

---

## Category 19: Card Hover Effects (10 Patterns)

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit | Accessibility & Motion Guardrail |
|---|---|---|---|
| **Lift Shadow** | Subtle `translateY(-2px to -4px)` + key/ambient shadow expansion | *Tactile Desk*, *Swiss* | Consistent `--light-angle` |
| **3D Tilt** | Pointer-tracked `rotateX/Y` perspective tilt | *Creative*, *Gaming* | Cap tilt (`<= 6deg`); disable on touch & `prefers-reduced-motion` |
| **Glow Border** | Cursor-following radial border illumination on dark cards | *AI-Native Dark*, *Neo-Swiss* | Keep border contrast crisp without cursor too |
| **Image Zoom** | Inner media scales (`1.04–1.08`) inside `overflow: hidden` frame | *E-Commerce*, *Editorial* | Never shift card outer layout |
| **Flip Card** | 180° Y-axis flip revealing back-side specs/actions | *Flashcards*, *Pricing* | **MUST** trigger on click/Enter too (not hover-only for touch/keyboard) |
| **Spotlight Card** | Soft radial highlight moving across card surface | *AI-Native Dark* | Purely decorative (`pointer-events: none` overlay) |
| **Reveal Info** | Secondary metadata/CTA slides up smoothly on hover/focus | *Portfolio*, *E-Commerce* | Trigger on `:focus-within` as well as `:hover` |
| **Gradient Shift** | Subtle background gradient angle/position shift | *Modern SaaS* | Ensure text contrast stays `>= 4.5:1` at all gradient positions |
| **Stack Fan** | Card stack fans out slightly on hover to preview contents | *Tactile Desk*, *Collections* | Static fan or simple highlight on touch |
| **Magnetic Card** | Gentle cursor attraction on featured bento tile | *Creative*, *Editorial* | Cap travel (`<= 6px`); disable under reduced motion |

---

## Category 21: Scroll Effects (10 Patterns)

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit | Accessibility & Motion Guardrail |
|---|---|---|---|
| **Parallax** | Layered background/foreground depth differential on scroll | *Editorial*, *Storytelling* | Disable under `prefers-reduced-motion`; use GPU `transform` only |
| **Fade Up** | IntersectionObserver entrance (`opacity + translateY`) | *All Marketing Stacks* | Trigger once (`once: true`); never hide above-the-fold content |
| **Sticky Zoom** | Sticky viewport section scaling media smoothly as user scrolls | *Product Launch*, *Editorial* | Static media under `prefers-reduced-motion` |
| **Horizontal Scroll** | Vertical scroll driving horizontal showcase track | *Portfolio*, *Timeline* | Ensure standard scrollbar/keyboard scrolling still works |
| **Text Fill** | Scroll-linked opacity/color fill across manifesto paragraph | *Quiet Luxury*, *Editorial* | Keep unfilled text readable (`>= 3:1` or higher) before activation |
| **Progress Bar** | Top-of-viewport reading/article completion indicator | *Docs*, *Blog*, *Editorial* | Use `role="progressbar"` or mark decorative if redundant |
| **Card Stack** | Sticky stacking cards overlapping sequentially on scroll | *SaaS Features*, *Storytelling* | Ensure mobile spacing doesn't trap scroll |
| **Reveal Mask (Mask Reveal)** | Clip-path, SVG, or WebGL mask wipe revealing photography or UI mockups on scroll/hover | *Editorial*, *Luxury* | Instant reveal under `prefers-reduced-motion` |
| **Number Scroll** | Odometer/roll-up KPI counters entering viewport | *SaaS*, *Impact* | Render final number immediately for screen readers & reduced motion |
| **Pin & Swap** | Sticky visual panel updating as left-column text steps scroll past | *B2B SaaS*, *DevTools* | Collapse to stacked step-by-step sections on mobile |

---

## Category 23: Cursor Effects (10 Patterns)

> **Global Guardrail for Category 23:** Never hide or break the native OS cursor on form inputs, text selection, or accessibility tools; disable custom cursor followers on touch devices (`pointer: coarse`) and under `prefers-reduced-motion: reduce`.

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit |
|---|---|---|
| **Trail** | Fading geometric/dot trail behind pointer | *Creative*, *Experimental* |
| **Image Trail** | Staggered pointer-following media/image stack (`GSAP` / `Motion.dev`) on hero or portfolio hover | *Agency*, *Editorial*, *Portfolio* |
| **Hover Preview** | Floating cursor-tracked image/video preview card on link, project-row, or index hover (`:focus-visible` fallback) | *Portfolio*, *Editorial*, *Catalog* |
| **Fluid Sim (Fluid Slim)** | Lightweight WebGL Navier-Stokes fluid trail & velocity-reactive canvas behind pointer | *Creative*, *3D Web*, *Launch* |
| **Ripple** | Pointer/click radial water/displacement ripple (CSS/SVG filter or WebGL shader) | *Interactive*, *Editorial*, *Media* |
| **Spotlight** | Radial light cone illuminating dark canvas | *AI-Native Dark*, *Portfolio* |
| **Magnetic** | Cursor snaps/pulls toward interactive buttons | *Modern Editorial*, *Agency* |
| **Paintbrush** | Canvas stroke/ink trail on interactive hero | *Creative*, *Design Tool* |
| **Gravity Dots** | Ambient dot-grid gently repelled/attracted by cursor | *Developer Tool*, *AI-Native* |
| **Blob Follow** | Soft organic trailing shape behind pointer | *Organic*, *Creative* |
| **Sparkles** | Subtle particle glints on special/AI zones | *AI-Native*, *Playful* |
| **Emoji Rain** | Celebratory/playful emoji burst on click/hover | *Playful*, *Community* |
| **Ring Follow** | Minimalist outer ring scaling on interactive links | *Editorial*, *Quiet Luxury* |
| **Text Cursor** | Context badge (`"View"`, `"Drag"`, `"Play"`) attached to pointer | *Portfolio*, *Media* |

---

## Category 25: Text Animations (10 Patterns)

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit | Accessibility & Motion Guardrail |
|---|---|---|---|
| **Typewriter** | Character-by-character typing with blinking caret | *Developer Tool*, *Terminal* | Keep full text in accessible DOM (`aria-label` or `sr-only`) |
| **Split Letters** | Staggered per-character/word entrance on hero headline | *Editorial*, *Creative* | Wrap split spans with `aria-hidden="true"` + `sr-only` full string |
| **Gradient Sweep** | Subtle animated metallic/accent sheen across headline | *AI-Native*, *Launch* | Static gradient under `prefers-reduced-motion` |
| **Blur Reveal** | Text transitions from `blur(8px)` + `opacity: 0` to crisp focus | *Quiet Luxury*, *AI-Native* | Instant crisp render under `prefers-reduced-motion` |
| **Word Rotator** | Cycles action verbs/audiences (`"Build for [Teams / Founders / Devs]"`) | *SaaS Hero* | Pause on hover/focus; static primary word under reduced motion |
| **3D Flip** | Vertical/perspective word flip inside headline | *Modern SaaS*, *Creative* | Maintain fixed line height to prevent CLS |
| **Wave** | Gentle sine-wave ripple across short display text | *Playful*, *Creative* | Hover-only or brief entrance; never continuous on body copy |
| **Marker Highlight** | Animated highlighter stroke sweeping behind key phrase | *Editorial*, *EdTech* | Ensure `>= 4.5:1` text contrast over highlight color |
| **Underline Draw** | Smooth `scaleX` / SVG underline draw on link hover/focus | *Editorial*, *Quiet Luxury* | Trigger on both `:hover` and `:focus-visible` |
| **Text Scramble** | Monospace/display character-decode reveal settling into final headline or label | *Developer Tool*, *Editorial*, *Launch* | Keep full string in `aria-label`/`sr-only`; instant static text under `prefers-reduced-motion` |
| **Number Counter** | Smooth count-up for metrics (`$1.2M`, `99.9%`) | *SaaS*, *Fintech* | Use `tabular-nums` so width doesn't jitter while counting |

---

## Category 28: Loading Screens (10 Patterns)

| Pattern | UX Intent & When to Use | Stack / Metaphor Fit | Accessibility & Motion Guardrail |
|---|---|---|---|
| **Skeleton** | Content-shaped shimmering placeholders matching final layout | *All Production Apps* | Best default for Stage A/B data loading; prevents CLS |
| **Progress Ring** | Circular determinate/indeterminate SVG ring | *Precision Instrument*, *Mobile* | `role="progressbar"` with `aria-valuenow` when determinate |
| **Liquid Fill** | Brand logo/container filling with wave level | *Creative*, *Wellness* | Pair with numeric `%` readout |
| **Dot Waves** | Minimal 3-dot rhythmic pulse (typing/AI thinking) | *AI Chat*, *Messaging* | `aria-label="Loading..."` / `aria-busy="true"` |
| **Morphing Blob** | Smooth organic shape-shifting loader | *AI-Native*, *Organic* | Static icon under `prefers-reduced-motion` |
| **Mini Game** | Playable micro-interaction during long cold-starts/processing | *Gaming*, *Creative* | Never block auto-redirect once ready; provide `"Skip"` |
| **Rocket Launch** | Playful launch sequence during workspace provisioning | *Onboarding*, *Startup* | Pair with real step status (`"Creating database..."`) |
| **Text Scramble** | Monospace character decode settling into status message | *Developer Tool*, *Cyberpunk* | Static status text under `prefers-reduced-motion` |
| **Orbit** | Minimalist planetary/electron ring rotation | *Science*, *AI*, *SaaS* | Smooth 60fps CSS `transform` only |
| **Curtain Reveal** | Full-screen intro wipe transitioning into loaded hero | *Luxury*, *Portfolio* | Keep `<= 500ms` and skip completely on repeat visits / reduced motion |

---

## Category 30: Shaders & Generative Surfaces (WebGL / Canvas / SVG)

> **GPU & Accessibility Guardrail for Category 30:** Lazy-load WebGL/Three.js shaders below the fold, cap `devicePixelRatio <= 2`, pause `requestAnimationFrame` when offscreen (`IntersectionObserver`), and render static high-contrast fallbacks under `prefers-reduced-motion: reduce` or WebGL-disabled environments.

| Pattern | UX Intent & When to Use | Library / Stack Fit | Accessibility & Performance Guardrail |
|---|---|---|---|
| **Fluid Sim (Fluid Slim)** | Velocity-reactive WebGL fluid simulation for interactive heroes or cursor canvases | `Three.js` / custom GLSL / lightweight fluid shader | Cap resolution scale (`<= 0.5x` sim grid); static gradient fallback on low-power/reduced-motion |
| **Halftone Shader** | Real-time GLSL/Canvas halftone dot-matrix filter reacting to pointer, scroll, or media luminance | `Three.js` fragment shader / HTML5 Canvas | Maintain `>= 4.5:1` contrast for any overlaid text; provide static poster image |
| **Ripple Shader** | Pointer/click radial wave & displacement distortion over photography or hero surfaces | `Three.js` / SVG `feDisplacementMap` + `GSAP` | Never distort readable body copy; disable displacement under `prefers-reduced-motion` |
| **Mask Reveal (WebGL / SVG)** | Organic noise, ink, or geometric clip-path/shader wipe between scenes or images | `GSAP` + SVG `<clipPath>` / `Three.js` | Instant full-opacity swap under `prefers-reduced-motion` |
| **Isometric Pointer Lines** | Pointer-reactive isometric geometric line figures (`lucasmarkes/hairline`) | `lucasmarkes/hairline` (React / DOM) | Purely decorative (`aria-hidden="true"`); cap DOM/SVG node count for 60fps |

---

## Recommended Motion & 3D Implementation Stack

For verified GitHub repositories and JIT activation rules (`Mode 2` / `Mode 3`) covering **Motion.dev / Framer Motion**, **GSAP**, **Anime.js**, **Motion-Primitives**, **Three.js**, **Spline**, **react-spline**, **Hairline**, **Lemo-Opuscar**, and **Haikei**, see `docs/developer-resources.md` (§1B: *Creative Frontend, Motion, 3D & Designer Stack*).
