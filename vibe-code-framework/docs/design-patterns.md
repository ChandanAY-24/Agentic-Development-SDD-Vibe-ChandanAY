# Design Pattern Taxonomy & Intentional UI Selection Guide

> **Document class:** Living feature/specification  
> **Framework:** Vibe-Code  
> **Guideline baseline:** 2.0.0  
> **Status:** Canonical Reference; consult during Phase 1 planning and Phase 2 Stage A UI design

## Purpose

Provide an intentional, domain-driven taxonomy of modern design philosophies, interface languages, composition layouts, typography systems, and motion patterns—replacing generic "AI-generated" visual defaults with a deliberate **4-Layer Design Stack** tailored to the project concept or the designer/developer's own choice.

## Agent read trigger

**MUST** read or consult this file: During `/plan-ca-agent` when UI/frontend work is in scope, before locking `docs/design.md` Section 0, and during `ui-fidelity-review` in Stage A.

---

## 1. The 4-Layer Design Composition Rule

Do **not** restrict a digital product to a single isolated visual effect, and do **not** mix unrelated decorative effects. Always compose an intentional **4-Layer Design Stack**:

1. **Layer 1 — Primary Design Philosophy / Movement:** Defines the overarching visual ethos (e.g., *Swiss / International Style*, *Minimalism*, *Neo-Brutalism*, *Bauhaus*, *Editorial*, *Japandi*, *Quiet Luxury*).
2. **Layer 2 — Interface Language / Surface Pattern:** Defines surface depth, borders, and elevation (e.g., *Bento Grid*, *Flat Design*, *Material Design*, *Fluent Design*, *Glassmorphism*, *Dark UI*).
3. **Layer 3 — Composition & Typography Direction:** Defines grid structure and typographic voice (e.g., *Swiss Grid*, *Asymmetric Grid*, *Split-Screen*, *Dashboard Layout*, *Neo-Grotesque*, *Editorial Serif*, *Monospaced*).
4. **Layer 4 — Motion & Microinteraction System:** Defines functional feedback and pacing (e.g., *Microinteraction Design*, *Spring-Based Motion*, *Scroll-Triggered Reveal*, *Ambient Animation*).

---

## 2. Anti-AI-Slop Guardrails (Replacing Generic AI Defaults)

Unless explicitly selected in `docs/design.md` Section 0, agents **MUST NOT** default to generic "AI-generated" patterns:
- **No Unprompted Purple/Cyan Glassmorphism:** Do not apply translucent blur cards + neon cyan/purple gradients to every SaaS or business app by default.
- **No Cookie-Cutter Hero + 3-Card Grids:** Match layout composition (*Split-Screen*, *Swiss Grid*, *Bento*, *Editorial*, *Dashboard*) to the actual information architecture.
- **No Decorative Motion Bloat:** Every animation must communicate state, hierarchy, or spatial continuity—respect `prefers-reduced-motion`.
- **No Mixed Incompatible Aesthetics:** Never combine *Quiet Luxury* serif elegance with *Neo-Brutalist* thick black borders or *Kawaii* stickers unless explicitly directed by the designer/developer.

---

## 3. Project-Concept Recommendations & Designer/Developer Choice

When planning UI/frontend work (`/plan-ca-agent`), the agent **MUST**:
1. **Lead with the #1 Best Recommended 4-Layer Stack** for the project concept, explaining *why* it fits the target users, information density, and brand tone.
2. **Offer 1–2 Ranked Alternatives** from the taxonomy below.
3. **Preserve Full Designer/Developer Choice:** Explicitly allow the designer or developer to accept the #1 recommendation, swap any individual layer, or supply their own custom 4-Layer Design Stack in `docs/design.md` Section 0.

| Project Concept / Domain | #1 Best Recommended Stack (with Rationale) | Ranked Alternative | Avoid / Anti-Pattern |
|---|---|---|---|
| **B2B SaaS / Analytics Dashboard** | **Swiss / International Style** + **Bento / Dashboard Layout** + **Neo-Grotesque & Monospace** + **Microinteraction Design** *(High data scannability, crisp alignment, zero visual noise)* | **Minimalism** + **Flat Design** + **Modular Grid** + **Spring-Based Motion** | Heavy 3D/Claymorphism, Neon Cyberpunk, low-contrast glass |
| **Developer Tool / AI-Native App** | **Neo-Swiss** + **Dark UI** + **Modular Grid & Monospaced Type** + **Spring-Based Motion** *(Technical precision, code/terminal legibility, fast feedback)* | **Minimalism** + **Glass-and-Gradient** + **Bento Grid** + **Cursor-Driven Interaction** | Generic rainbow gradients, cluttering decorative illustrations |
| **Startup / Modern Marketing Web** | **Neo-Brutalism** + **Asymmetric / Split-Screen Grid** + **Oversized Typography** + **Scroll-Triggered Reveal** *(High memorability, bold contrast, instant differentiation)* | **Editorial** + **Bento Grid** + **Variable Typography** + **Magnetic Interaction** | Cookie-cutter 3-column SaaS template |
| **Luxury / Fintech / Premium Brand** | **Quiet Luxury** + **Architectural Minimalism** + **Full-Bleed & High-Contrast Serif** + **Ambient Animation** *(Restrained authority, trust, editorial polish)* | **Swiss Corporate** + **Monochromatic Design** + **Swiss Grid** + **Reveal Animation** | Playful stickers, harsh neon, heavy drop shadows |
| **E-Commerce / Consumer Brand** | **Modern Editorial** + **Card-Based / Masonry Layout** + **Clean Sans + Accent Serif** + **Microinteraction Design** *(Product-first photography, clear hierarchy, smooth cart feedback)* | **Bauhaus** + **Modular Grid** + **Geometric Typography** + **Scroll-Snap Design** | Cramped dashboard tables, low-contrast text over photos |
| **Wellness / Lifestyle / Sustainability** | **Japandi / Biophilic** + **Soft Organic Cards** + **Humanist Sans / Elegant Serif** + **Liquid / Gentle Reveal** *(Calm pacing, natural warmth, low cognitive load)* | **Scandinavian Design** + **Earthy Minimalism** + **Single-Column Layout** + **Ambient Animation** | Cold corporate tables, aggressive brutalism |
| **Gaming / Creative / Experimental** | **Cyberpunk / Brutalism** + **Broken Grid / Infinite Canvas** + **Kinetic / Experimental Type** + **Physics-Based / 3D Motion** *(Expressive energy, spatial immersion)* | **Y2K / Retro-Futurism** + **Generative Design** + **Oversized Type** + **Motion-First** | Flat corporate grey forms |
| **Documentation / Publishing / Media** | **Minimal Editorial** + **Single-Column / Broadsheet Grid** + **Editorial Serif + Mono** + **Minimal Microinteractions** *(Long-form reading comfort, typographic clarity)* | **Swiss Typography** + **F-Pattern Layout** + **Neo-Grotesque** + **Scroll-Triggered** | Heavy card borders, distracting parallax |

---

## 4. Starter CSS Token Presets (Optional Accelerators)

Use these starter token sets when instantiating `docs/design.md` Section 1 for a chosen stack, or define custom tokens per Designer/Developer Choice:

### Preset A: Swiss Corporate / SaaS Precision
```css
:root {
  --bg-canvas: #ffffff;
  --bg-surface: #f4f4f5;
  --border-subtle: #e4e4e7;
  --primary-accent: #18181b;
  --text-main: #09090b;
  --text-muted: #71717a;
  --radius-md: 4px;
}
```

### Preset B: Neo-Brutalism (Startup / Bold Web)
```css
:root {
  --bg-canvas: #fefce8;
  --bg-surface: #ffffff;
  --border-subtle: #09090b; /* Use 2px solid + 4px 4px 0 #09090b hard shadow */
  --primary-accent: #f97316;
  --text-main: #09090b;
  --text-muted: #52525b;
  --radius-md: 2px;
}
```

### Preset C: Quiet Luxury / Editorial
```css
:root {
  --bg-canvas: #faf9f6;
  --bg-surface: #f3f1ec;
  --border-subtle: rgba(28, 25, 23, 0.12);
  --primary-accent: #78350f;
  --text-main: #1c1917;
  --text-muted: #78716c;
  --radius-md: 2px;
}
```

### Preset D: AI-Native Dark / Neo-Swiss
```css
:root {
  --bg-canvas: #09090b;
  --bg-surface: #18181b;
  --border-subtle: rgba(255, 255, 255, 0.10);
  --primary-accent: #38bdf8;
  --text-main: #fafafa;
  --text-muted: #a1a1aa;
  --radius-md: 6px;
}
```

### Preset E: Japandi / Biophilic Calm
```css
:root {
  --bg-canvas: #f5f2eb;
  --bg-surface: #ebe6dc;
  --border-subtle: rgba(41, 37, 36, 0.10);
  --primary-accent: #4d7c0f;
  --text-main: #292524;
  --text-muted: #78716c;
  --radius-md: 12px;
}
```

---

## 5. Complete 11-Category Design Pattern Taxonomy

### 5.1 Core Design Philosophies & Movements
1. **Minimalism** — Simplicity, negative space, essential elements.
2. **Maximalism** — Abundance, expressive layering, visual richness.
3. **Swiss / International Style** — Grid systems, precision, typography, clarity.
4. **Brutalism** — Raw structures, bold typography, exposed layouts.
5. **Postmodernism** — Playfulness, eclecticism, breaking conventions.
6. **Bauhaus** — Form follows function, geometric simplicity.
7. **Art Deco** — Luxury, symmetry, ornamental geometry.
8. **Art Nouveau** — Organic curves, flowing lines, natural forms.
9. **Constructivism** — Dynamic geometry, diagonals, visual hierarchy.
10. **De Stijl** — Primary colors, rectangles, strict geometry.
11. **Expressionism** — Emotion, distortion, expressive forms.
12. **Futurism** — Speed, movement, technology, dynamism.

### 5.2 Modern UI/UX Visual Design Trends
1. **Glassmorphism** — Frosted glass, transparency, background blur.
2. **Neumorphism** — Soft shadows, subtle extruded surfaces.
3. **Claymorphism** — Soft 3D, inflated, clay-like elements.
4. **Skeuomorphism** — Digital elements imitate physical objects.
5. **Flat Design** — Two-dimensional shapes, minimal depth.
6. **Material Design** — Layered surfaces, elevation, interaction rules.
7. **Fluent Design** — Light, depth, motion, acrylic surfaces.
8. **Bento Grid** — Modular cards arranged in asymmetric grids.
9. **Asymmetric Grid** — Intentional imbalance and dynamic composition.
10. **Dark UI** — Dark surfaces, contrast, luminous accents.
11. **Gradient Mesh** — Fluid, blended multi-color gradients.
12. **Oversized Typography** — Large type as a primary visual element.

### 5.3 Typography & Editorial Design Styles
- Swiss Typography • International Typographic Style • Experimental Typography • Kinetic Typography • Brutalist Typography • Expressive Typography • Oversized Typography • Variable Typography • Modular Typography • Monospaced Typography • Editorial Typography • Neo-Grotesque Typography • Geometric Typography • Retro Typography • Art Nouveau Typography • Typography as Image • Collage Typography • Layered Typography • Condensed Typography • Minimal Editorial Design • Newspaper / Broadsheet Design

### 5.4 Retro, Vintage & Nostalgic Design
- **Y2K Aesthetic** (chrome, metallic surfaces) • **Retro-Futurism** • **Vaporwave** • **Synthwave** • **70s Retro** • **90s Grunge** • **Memphis Design** • **Vintage Print** • Retro-Futuristic Minimalism • Psychedelic Design • Mid-Century Modern • Swiss Punk • New Wave • Acid Graphics • Analog Aesthetic • Polaroid Aesthetic • Cyberpunk • Steampunk • Cassette Futurism

### 5.5 Digital Art, Experimental & Generative Design
- Generative Design • Procedural Design • Parametric Design • Algorithmic Art • Abstract Geometric Design • Organic Abstract Design • Surrealism • Digital Surrealism • Glitch Art • Pixel Art • Low-Poly Design • Isometric Design • 3D Abstract Design • Liquid Design • Fluid Design • Data-Driven Design • Holographic Design • Chromatic Aberration • Distorted Design • Fractal Design • Morphing Graphics • Particle-Based Design • Noise-Based Design • Computational Typography

### 5.6 Modern Composition & Layout Patterns
- Bento Layout • Modular Grid • Swiss Grid • Asymmetric Layout • Broken Grid • Masonry Layout • Split-Screen Layout • Full-Bleed Layout • Magazine Layout • Editorial Layout • Card-Based Layout • Dashboard Layout • Layered Composition • Overlapping Layout • Diagonal Composition • Z-Pattern Layout • F-Pattern Layout • Single-Column Layout • Horizontal Scrolling Layout • Infinite Canvas • Scrollytelling • Immersive Full-Screen Layout

### 5.7 Nature-Inspired & Organic Design
- Biophilic Design • Organic Modernism • Biomorphic Design • Botanical Design • Earthy Minimalism • Sustainable Design • Natural Texture Design • Wabi-Sabi • Japandi • Japanese Minimalism • Zen Design • Scandinavian Design • Rustic Modernism • Soft Organic Design • Eco-Futurism

### 5.8 Luxury, Premium & Corporate Design
- Quiet Luxury • Modern Luxury • Swiss Corporate Design • Corporate Minimalism • High-End Editorial • Premium Minimalism • Monochromatic Design • Black-and-Gold Aesthetic • Elegant Serif Design • Modern Heritage Design • Luxury Brutalism • Neo-Classical Design • Sophisticated Neutral Design • Architectural Minimalism • Institutional Design

### 5.9 Playful, Illustrative & Decorative Design
- Doodle Design • Hand-Drawn Design • Cartoon Design • Comic Book Design • Flat Illustration • 3D Illustration • Isometric Illustration • Paper-Cut Design • Cutout Collage • Scrapbook Aesthetic • Sticker Design • Memphis Illustration • Kawaii Design • Whimsical Design • Naive Art Design • Folk Art Design • Pop Art • Psychedelic Illustration • Character-Based Design • Playful Geometric Design

### 5.10 Motion & Interactive Design Patterns
- Motion-First Design • Kinetic Design • Microinteraction Design • Parallax Design • Scroll-Triggered Animation • Liquid Motion • Morphing Transitions • 3D Motion Design • Cinematic Web Design • Physics-Based Animation • Spring-Based Motion • Cursor-Driven Interaction • Magnetic Interaction • Reveal Animation • Scroll-Snap Design • Interactive Storytelling • Spatial UI • Immersive Interaction • Motion Typography • Ambient Animation

### 5.11 Emerging & Hybrid Design Aesthetics
- Neo-Brutalism • Soft Brutalism • Neo-Minimalism • Neo-Morphism • Neo-Swiss Design • Anti-Design • Post-Digital Design • Hypermodernism • Techno-Organic Design • Cyber-Minimalism • AI-Native Design • AI Generative Aesthetic • Glass-and-Gradient Design • Organic Futurism • Digital Craftsmanship • Neo-Retro Design • New Maximalism • Experimental Minimalism • Contemporary Editorial Design • Post-Brutalism

---

## 6. Quick Design Style Reference & Inspiration Resources

| Design Style | Visual Identity | Best Suited For |
|---|---|---|
| Minimalism | Clean, spacious | SaaS, portfolios |
| Swiss | Grid, typography | Corporate, dashboards |
| Brutalism | Raw, bold | Creative, experimental |
| Neo-Brutalism | Bold borders, shadows | Startups, modern web |
| Glassmorphism | Translucent surfaces | Specialized / layered UI |
| Neumorphism | Soft depth | Specialized controls |
| Bento Grid | Modular cards | SaaS, landing pages |
| Maximalism | Rich, expressive | Creative brands |
| Bauhaus | Geometric, functional | Product and branding |
| Editorial | Typography-led | Publishing, portfolios |
| Japandi | Calm, natural | Lifestyle, wellness |
| Cyberpunk | Neon, futuristic | Gaming, technology |
| Y2K | Chrome, playful | Youth brands, fashion |
| Quiet Luxury | Restrained, elegant | Premium brands |
| Anti-Design | Deliberately unconventional | Experimental websites |

### Curated Design Inspiration Resources
- **Awwwards:** https://www.awwwards.com/ — Award-winning websites and experimental interfaces.
- **Behance:** https://www.behance.net/ — Graphic design, branding, UI/UX, visual identity.
- **Dribbble:** https://dribbble.com/ — UI components, product interfaces, visual concepts *(Active Inspiration: consult when visual/micro-interaction concepts are required)*.
- **Mobbin:** https://mobbin.com/ — Real-world iOS, Android, and web UI/UX screen flows and interaction patterns *(Active Inspiration: consult when multi-screen UX flows or interaction states are required)*.
- **Pinterest:** https://www.pinterest.com/ — Visual moodboards, typography, editorial layouts, and color-palette inspiration *(Active Inspiration: consult when moodboards, editorial grids, or palette direction are required)*.
  > **Active Inspiration Rule (Not Passive Reference):** During Stage A / Step 3 (`ui-ux-design-expert`), actively search/consult **Mobbin**, **Dribbble**, and **Pinterest** when inspiration is required; synthesize structure, hierarchy, and aesthetic direction cleanly without verbatim asset copying or bypassing auth/CAPTCHAs.
- **Land-book:** https://land-book.com/ — Curated website and landing-page inspiration.
- **Godly:** https://godly.website/ — Modern, visually distinctive web experiences.
- **Full Creative Frontend, Motion, 3D & UI Library Stack (35+ GitHub & Design References):** See [`developer-resources.md` (§1B)](developer-resources.md#1b-creative-frontend-motion-3d--designer-stack-github-references) (`shadcn/ui`, `Mantine`, `Kokonut UI`, `21st.dev`, `Glass-UI`, `CodeXr UI`, `Code and Chill`, `Motion.dev` / `Framer Motion`, `GSAP`, `Anime.js`, `Motion-Primitives`, `Three.js`, `Spline`, `react-spline`, `Haikei`, `Hairline`, `Lemo-Opuscar`, `VoiceStudio`, `From Data to Viz`, `Bklit UI`, `Recharts`, `Modern Web Guidance`, `Hallmark`, `Motionsites.ai`, `VoltAgent/awesome-design-md`, `meta/astryx`, `nexu-io/open-design`).
- **Additional Visual & Editorial Inspiration:** [Kombai Gallery](https://kombai.com/gallery/web/), [Jiro](https://jiro.build/), [DIXI](https://www.dixi.agency/), [Stacki](https://stacki.build/), [Visuelle](https://visuelle.co.uk/), [It's Nice That](https://www.itsnicethat.com/), [Cosmos](https://www.cosmos.so/explore/graphic-design), and [Higgsfield](https://higgsfield.ai/).
- **Open SaaS (`wasp-lang/open-saas`):** https://github.com/wasp-lang/open-saas — 100% free modern JS SaaS boilerplate (React, NodeJS, Prisma, Shadcn UI) with Auth (Email, Google, GitHub, Slack, MS), email sending, background jobs, landing page, payments (Stripe, Polar.sh), S3 file upload, one-command deploy, and AI-ready `AGENTS.md`, skills, and Claude Code plugin.
- **Payload CMS (`payloadcms/payload`):** https://github.com/payloadcms/payload — Open-source, full-stack Next.js App Router framework and headless CMS (`Tier 2`, MIT) with TypeScript-native collections/fields, instant React Admin Panel, zero-HTTP Local API + auto-generated REST/GraphQL APIs, granular access control, lifecycle hooks, and PostgreSQL/MongoDB/SQLite adapters.
- **UI/UX Pro Max (`nextlevelbuilder/ui-ux-pro-max-skill`):** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill — Searchable local UI/UX design intelligence (~80 styles, ~200 industry color palettes, 70+ Google Fonts pairings, 22+ tech stacks, and UX anti-pattern rules).
- **Vercel Agent Skills (`vercel-labs/agent-skills`):** https://github.com/vercel-labs/agent-skills — Official React, Next.js, and Web Interface craft guidelines (`Tier 1`).
- **Taste Skill (`Leonxlnx/taste-skill`):** https://github.com/Leonxlnx/taste-skill — Anti-AI-slop frontend design skill (`design-taste-frontend`) with configurable design variance, motion intensity, visual density dials, and browser pre-flight layout checks.
- **Unslop (`heydamir/unslop`):** https://github.com/heydamir/unslop — Claude skill (`Tier 3`, `Mode 2`) that turns vibecoded, AI-looking UI into a designed interface via redline UI & copy review (use actively in Stage A when scrubbing generic AI defaults; never mix with `taste-skill`).
- **Impeccable (`pbakaus/impeccable`):** https://github.com/pbakaus/impeccable — Design skill and CLI toolkit (`PRODUCT.md` / `DESIGN.md` direction, heuristic UX/a11y `critique`/`audit`, and `polish`/`bolder`/`quieter` refinement commands) to eliminate generic AI UI defaults.
- **Emil Kowalski Design Engineering Skills (`emilkowalski/skills`):** https://github.com/emilkowalski/skills — Production UI polish, micro-interaction, and animation craft rules (`emil-design-eng`, `animate`, `review-animations`) covering easing curves, snappy durations, and layout physics.
- **Playwright MCP & Agent Skills (`microsoft/playwright-mcp`):** https://github.com/microsoft/playwright-mcp — Official browser automation MCP server and `@playwright/cli` skills for live accessibility-tree inspection, visual verification, and E2E UI testing.
- **Awesome Design Skills (`bergside/awesome-design-skills`):** https://github.com/bergside/awesome-design-skills — Curated collection of `DESIGN.md` and `SKILL.md` design-system references optimized for AI coding agents.

---

## 7. Shadow Metaphor, Elevation Physics & Shadow-Mode Preview

The **Shadow Metaphor** capability unifies three complementary design-system layers so interfaces feel physically coherent, domain-authentic, and safely testable before locking `docs/design.md`:

### 7.1 Conceptual UI Metaphor System
Select one primary spatial/physical metaphor that matches the **4-Layer Design Stack** and governs how surfaces, containers, and interactive controls relate to each other:

| Conceptual Metaphor | Spatial & Material Model | Affordance & Layering Rules | Best-Fit Movements |
|---|---|---|---|
| **Tactile Desk & Paper** | Stacked sheets with soft ambient lift | Elevated cards float above canvas; modals cast key+ambient shadows; active items lift slightly on hover | *Material Design*, *Modern Editorial*, *Bento Grid* |
| **Precision Instrument / Workbench** | Machined chassis, recessed panels, crisp dividers | Depth via tonal luminance steps and `1px` hairline borders rather than heavy drop shadows; clear active-detent states | *Swiss / International Style*, *Neo-Swiss*, *Dark UI* |
| **Hard-Print Poster / Zine** | Flat ink layers with sharp offset drop-blocks | Zero-blur hard offset shadows (`4px 4px 0 #09090b`), thick `2px` borders, physical press-down offset on `:active` | *Neo-Brutalism*, *Soft Brutalism*, *Bauhaus* |
| **Architectural Layered Glass** | Frosted translucent planes over depth-field | Subtle backdrop blur, top-edge specular rim (`rgba(255,255,255,0.12)`), restrained ambient shadow only on floating overlays | *Quiet Luxury*, *Glassmorphism (when justified)*, *Fluent Design* |
| **Editorial Broadsheet** | Single-plane typographic canvas with hairlines | Minimal or zero elevation (`--elevation-0`); hierarchy driven by scale, whitespace, and thin rules rather than shadows | *Minimal Editorial*, *Japandi*, *Quiet Luxury* |

### 7.2 Optical Shadow & Light-Source Physics
- **Single Consistent Light Source:** Lock one light-source angle per system (default `135deg` top-left or `180deg` overhead). Never mix conflicting shadow directions across sibling components.
- **Dual-Layer Shadow Synthesis:** For diffused elevation styles, combine a tight **key shadow** (directional, lower blur, crisp contact edge) with a wide **ambient shadow** (soft, omnidirectional, low opacity) rather than a single muddy `box-shadow`.
- **Dark Mode Luminance & Rim-Light Adaptation:** Dark canvases absorb black drop shadows. In Dark Mode, communicate elevation primarily through **surface luminance step-ups** (canvas -> raised -> overlay), subtle **top-edge rim highlights** (`--surface-rim-dark: rgba(255, 255, 255, 0.08)`), and restrained ambient occlusion.
- **Movement-Authentic Restraint:** Do not force soft Material shadows onto *Swiss*, *Quiet Luxury*, or *Neo-Brutalist* designs; use hairline borders, tonal shifts, or hard `0px`-blur offsets respectively.

### 7.3 Shadow-Mode Design Preview (Stage A Non-Destructive Exploration)
During Phase 2 Stage A (`/run-ca-agent`), when the designer or developer wants to evaluate competing visual directions before locking `docs/design.md`:
1. **Parallel Shadow Variants:** Stage `1–2` non-destructive candidate metaphor/elevation variants (e.g., via an isolated preview route `/preview/design` or a temporary CSS token-override attribute `[data-shadow-preview="variant-a|variant-b"]`) without mutating canonical `docs/design.md` tokens.
2. **Side-by-Side Comparison:** Inspect both variants across Light/Dark modes and mobile/desktop breakpoints against the 5-signal diagnosis.
3. **Promote or Discard:** Once the developer selects a winner, promote its tokens and Conceptual Metaphor into `docs/design.md` (Sections 0 and 1.5) and **remove** temporary shadow-preview toggles/routes before Stage B backend integration.

---

## 8. Component, Interaction & Product Pattern Catalog (`references/`)

When designing specific UI surfaces, flows, motion effects, or digital-product formats, consult the progressive-disclosure catalogs in `.agents/skills/ui-ux-design-expert/references/` and align every choice with your locked **4-Layer Design Stack**, **Shadow Metaphor**, and `prefers-reduced-motion` / WCAG AA rules:

| Reference File | Categories & Pattern Scope |
|---|---|
| `references/01-forms-search-inputs.md` | **1. Form Inputs** (Floating Label, Password Meter, OTP Code Boxes, Tag Inputs, Range Slider, Search Select, Emoji Rating, Drag & Drop, Date Range, Smart Validation) · **5. Search Bars** (Expanding Icon, Spotlight Glow, Rotating Hint, Live Results, Voice, Filter Chips, Gradient Border, Recent+Trending, Image Results, Ask AI) · **20. Toggle Switches** (iOS, Day/Night, Neon, Squishy, Morph Check, Jelly, Retro, Liquid, Icon Swap, Lamp Pull) · **29. Button Styles** (Magnetic, Liquid Fill, Glow Border, 3D Press, Confetti Pop, Shimmer, Morph, Ripple, Neon Pulse, Glitch) |
| `references/02-pages-flows-conversion.md` | **2. Checkout Pages** (One-Page, Progress Steps, Live Card, Urgency, One-Click Upsell, Dark Premium, Promo Codes, Plan Toggle, Thank-You) · **4. Coming Soon** (Flip Countdown, Waitlist, Blurred Reveal, Rocket Fuel, Typewriter, Glitch Reveal, Referral Ladder, Gradient Orb, Daily Teasers, Early Price) · **9. Onboarding** (Welcome Swipe, Pick Goals, Progress Setup, Avatar Builder, Checklist, Chat Setup, Spotlight Tour, Plan Picker, Permission Ask, Celebration) · **22. Login** (Split Image, Glass Card, Magic Link, Passkey, Watching Eye, Social, OTP Code, Dark Neon, Minimal, Illustrated) · **24. Pricing** (Classic 3, Yearly Toggle, Popular Glow, Sliders, Comparison Table, Dark Premium, Single Plan, Pay What You Want, Credits Calculator, Lifetime Deal) · **26. 404 Pages** (Lost Astronaut, Unplugged, Glitch, Brick Breaker, Melting, Flashlight, Falling Letters, No Signal, Paper Plane, Treasure Map) · **27. Hero Sections** (Aurora, Split, Big Type, Floating Cards, 3D Phone, Spotlight, Globe, Logo Marquee, Live Demo, Scroll Zoom) |
| `references/03-dashboards-data-empty-states.md` | **3. Dashboards** (SaaS Revenue, Live Feed, Glass Everything, Health Score, Kanban Board, Donut Charts, Streak Heatmap, Funnel, Live Logs, AI Summary) · **6. Empty States** (Inbox Zero, No Results, Empty Card, No Tasks, Offline, First Project, No Messages, Empty Folder, No Alerts, Drop Zone) · **16. Chart Animations** (Bar Grow, Line Draw, Donut Fill, Bar Race, Area Wave, Radial Bars, Live Ticker, Heatmap, Funnel, Sparkline Cards) |
| `references/04-motion-3d-scroll-cursor.md` | **14. Image Sliders** · **15. Menu Animations** · **17. 3D Effects** · **19. Card Hover** · **21. Scroll Effects** · **23. Cursor Effects** · **25. Text Animations** · **28. Loading Screens** (10 curated patterns per category with `prefers-reduced-motion` fallbacks) |
| `references/05-popups-toasts-social-proof.md` | **7. Review Sections** (Marquee Wall, Tweet Card, Big Quote, Video Review, Rating Summary, Stacked Cards, Result Metric, Text Screenshot, Before/After, Avatar Orbit) · **8. Popups** (Cookie Banner, Newsletter, Spin to Win, Exit Intent, Hold to Delete, Paywall, Success Burst, Rate Us, Command Menu, Share Sheet) · **18. Notification Toasts** (Slide In, Stacked, Progress, Confetti, Dynamic Island, Undo, Error Shake, Bubble Pop, Ticker, Achievement Unlock) |
| `references/06-content-video-ai-digital-products.md` | **10. From One Idea** (Ebook, Paperback, Audiobook, Course, Quizzes, Video Lessons, Kids Storybook, Workbook, Sales Page, Lead Magnet) · **11. Video Styles** (Paper, Chalkboard, Kinetic, Blueprint, Notebook, Magazine, Neon, Flashcards, Terminal, Night Glass) · **12. Made With AI Niches** · **13. Digital Products You Can Sell** (Notion/Canva Templates, Prompt Packs, Mini Courses, Code Starter Kits, Paid Newsletters/Communities, Coaching) |
| `references/07-css-craft-hacks.md` | **10 Precision CSS & UI Craft Hacks** (Alpha Borders, Icon Strokes, OKLCH Gradients, Object Fit, Multiply Blend, Underlines, Dynamic VH, Drop Shadows, Avatar Rings, Native Accent Color) |

---

## 9. Precision CSS & UI Craft Hacks (10 Production Micro-Rules)

Apply these 10 micro-craft rules during Stage A UI implementation (full CSS recipes in `.agents/skills/ui-ux-design-expert/references/07-css-craft-hacks.md`), always respecting the locked **4-Layer Design Stack** and **Conceptual Metaphor**:

| # | Hack | Core CSS Rule | Problem Solved & Guardrail |
|---|---|---|---|
| **1** | **Alpha Borders** | `border: 1px solid var(--border-alpha)` or `outline: 1px solid rgba(...); outline-offset: -1px` | Adapts cleanly to any light, dark, or tinted surface without muddy edges. *Omit for Neo-Brutalist `2px solid` ink borders.* |
| **2** | **Icon Strokes** | `stroke-width: 1.5px; stroke-linecap: round; stroke-linejoin: round; vector-effect: non-scaling-stroke` | Pairs icon weight optically with `400`-weight body text (`1.75px` for `12px–14px` badges; `1.25px` for `24px+` icons). |
| **3** | **OKLCH Gradients** | `linear-gradient(135deg in oklch, ...)` & `color-mix(in oklch, ...)` | Eliminates muddy gray RGB/HSL dead zones in gradients; always provide an sRGB/hex fallback first. |
| **4** | **Object Fit** | `aspect-ratio` + `object-fit: cover` (`object-position: 50% 20%` for portraits) / `contain` for logos | Prevents image stretching, CLS, and cropped faces in `1:1` / `16:9` frames. |
| **5** | **Multiply Blend** | `mix-blend-mode: multiply` (light) / `screen` (dark) + `isolation: isolate` on parent | Knocks out solid white/black backgrounds on logos and cutouts; `isolation: isolate` prevents canvas bleed. |
| **6** | **Underlines** | `text-underline-offset: 0.2em; text-decoration-thickness: 1.5px; text-decoration-skip-ink: auto` | Stops underlines from colliding with descenders (`g, j, p, q, y`); soften with alpha `text-decoration-color`. |
| **7** | **Dynamic VH** | `min-height: 100vh; min-height: 100dvh` (shells/drawers) & `100svh` (heroes) | Prevents mobile Safari/Chrome address-bar clipping and toolbar resize jumps. |
| **8** | **Drop Shadows** | `filter: drop-shadow(...)` for transparent PNGs/SVGs vs `box-shadow` (`--elevation-1..4`) for cards | `drop-shadow()` follows alpha silhouettes instead of drawing a rectangular box around cutouts. |
| **9** | **Avatar Rings** | `box-shadow: inset 0 0 0 1px var(--avatar-ring-inner)` + `0 0 0 2px var(--bg-canvas), 0 0 0 4px ...` | Separates bright-background avatars from light canvases and adds crisp canvas-gap status/stack rings. |
| **10** | **Accent Color** | `accent-color: var(--primary-accent); caret-color: var(--primary-accent)` | Tints native checkboxes, radios, range sliders, and `<progress>` in one line while preserving 100% native a11y. |

---

## Evidence and change control

- **MUST** record the chosen 4-Layer Design Stack (or custom override) in `docs/design.md` Section 0 before Stage A UI implementation.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision.

## Vibe-Code enforcement

- **MUST** verify the latest approved feature spec version before changing implementation.
- **MUST** stop if this document conflicts with approved guidelines; pursue a guideline revision rather than an implicit exception.
