# Curated Free Developer Resources & Checklists

> **Document class:** Living reference  
> **Framework:** Vibe-Code  
> **Guideline baseline:** 2.0.0  
> **Status:** Optional Supplementary References (Developer Choice)

## Purpose

Catalog curated, free, practical developer checklists, security playbooks, UI/UX state guides, AI/GEO references, and launch guides from [VikasBuilds Resources](https://vikasbuilds.com/resources) mapped to Vibe-Code phases so agents and developers can reference verified checklists without bloated context.

## Agent read trigger

**SHOULD** consult this file: During Stage A UI state design, pre-launch performance reviews, security/DPDP audits, and production release readiness checks.

---

## 1. UI/UX, Frontend & Performance (Stage A & Stage D)

| Resource | Category | Focus & Key Checks | URL |
|---|---|---|---|
| **35 UI & UX States Visual Guide** | App Development | 35 illustrated UI states, implementation checks, WCAG 2.2 accessibility & modal keyboard guidance | https://vikasbuilds.com/resources/35-ui-ux-states-visual-guide |
| **Vibe Coding Performance Checklist** | App Development | 100 performance checks across frontend, APIs, databases, caching, testing, and monitoring | https://vikasbuilds.com/resources/vibe-coding-performance-checklist |
| **Production App Checklist** | App Development | 25 production app tools, free allowances, billing limits, auth, DB, hosting, backups & release readiness | https://vikasbuilds.com/resources/production-app-checklist |
| **Store Listing Design Checklist** | Play Store | Readable phone screenshots, accurate feature framing, and user-need store review checklist | https://vikasbuilds.com/resources/store-listing-design-checklist |
| **UI/UX Pro Max (`nextlevelbuilder/ui-ux-pro-max-skill`)** | UI/UX Skill | BM25-searchable UI/UX design intelligence (~80 styles, ~200 palettes, 70+ font pairings, 22+ tech stacks) | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| **Vercel Agent Skills (`vercel-labs/agent-skills`)** | UI/UX Skill | Official React, Next.js, and Web Interface craft guidelines (`Tier 1`) | https://github.com/vercel-labs/agent-skills |
| **Taste Skill (`Leonxlnx/taste-skill`)** | UI/UX Skill | `design-taste-frontend` anti-AI-slop rules with variance, motion intensity, and visual density dials | https://github.com/Leonxlnx/taste-skill |
| **Impeccable (`pbakaus/impeccable`)** | UI/UX Skill | `PRODUCT.md`/`DESIGN.md` direction, heuristic UX/a11y `critique`/`audit`, and `polish`/`bolder`/`quieter` commands | https://github.com/pbakaus/impeccable |
| **Emil Kowalski Skills (`emilkowalski/skills`)** | UI/UX Skill | `emil-design-eng`, `animate`, and `review-animations` rules for easing curves, snappy durations, and layout physics | https://github.com/emilkowalski/skills |
| **Playwright MCP & Skills (`microsoft/playwright-mcp`)** | Browser / E2E | Official browser automation MCP server and `@playwright/cli` skills for accessibility-tree inspection and E2E testing | https://github.com/microsoft/playwright-mcp |
| **Awesome Design Skills (`bergside/awesome-design-skills`)** | UI/UX Skill | Curated collection of `DESIGN.md` and `SKILL.md` design-system references for AI coding agents | https://github.com/bergside/awesome-design-skills |

---

## 1B. Creative Frontend, Motion, 3D & Designer Stack (GitHub References)

> **Stage A & JIT Guardrail:** External libraries, registries, and skills below are **Developer Choice** (`docs/skills.md` Mode 2 / Mode 3). Every motion, scroll, cursor, or 3D effect **MUST** respect `prefers-reduced-motion: reduce`, provide keyboard/static fallbacks, and meet WCAG 2.1/2.2 AA contrast & focus standards.

### 1B.1 AI Design & Anti-Slop Agent Skills

| Resource | Category | Focus & Key Checks | GitHub / Official URL | JIT Mode |
|---|---|---|---|---|
| **UI/UX Pro Max (`nextlevelbuilder/ui-ux-pro-max-skill`)** | AI Design Skill | Searchable UI/UX design intelligence (~80 styles, ~200 palettes, 70+ font pairings, 22+ tech stacks) | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Mode 2 |
| **Modern Web Guidance (`GoogleChrome/modern-web-guidance`)** | AI Web Skill | Chrome/Edge/Firefox/MDN native web-platform best practices (popovers, view transitions, container queries, `:has()`) | https://github.com/GoogleChrome/modern-web-guidance | Mode 2 |
| **Hallmark (`Nutlope/hallmark`)** | Anti-Slop Skill | Distinct design themes, structured layout anatomy, real assets & `sloplint` browser checks | https://github.com/Nutlope/hallmark | Mode 2 |
| **Impeccable Design (`pbakaus/impeccable`)** | AI Design Skill | `PRODUCT.md`/`DESIGN.md` direction, heuristic UX/a11y `critique`/`audit` & `polish`/`bolder`/`quieter` | https://github.com/pbakaus/impeccable | Mode 2 |
| **Emil Kowalski Skills (`emilkowalski/skills`)** | Motion Craft Skill | `emil-design-eng`, `animate`, and `review-animations` rules for easing curves, snappy durations & physics | https://github.com/emilkowalski/skills | Mode 2 |
| **Motionsites.ai (`Motionsites-AI/claude-skill`)** | AI Motion Prompts | Cinematic landing-page motion prompts & scroll-scrubbed web experience skills | https://github.com/Motionsites-AI/claude-skill · https://motionsites.ai/ | Mode 3 |

### 1B.2 UI Component Systems, Registries & Bundles

| Resource | Category | Focus & Key Checks | GitHub / Official URL | JIT Mode |
|---|---|---|---|---|
| **shadcn/ui (`shadcn-ui/ui`)** | UI Primitives | Copy-paste accessible Radix + Tailwind CSS components (`npx shadcn`) | https://github.com/shadcn-ui/ui | Mode 2 |
| **Mantine (`mantinedev/mantine`)** | React UI Suite | Full-featured React components & hooks library (100+ accessible components) | https://github.com/mantinedev/mantine | Mode 2 |
| **Kokonut UI (`kokonut-labs/kokonutui`)** | Animated UI Kit | 100+ animated Tailwind + Motion + shadcn/ui components & AI chat/agent blocks | https://github.com/kokonut-labs/kokonutui | Mode 3 |
| **21st.dev (`21st-dev`)** | Registry & MCP | Community React/Tailwind component registry (`21st-dev/registry` & `21st-dev/magic-mcp`) | https://github.com/21st-dev · https://21st.dev/ | Mode 3 |
| **Glass-UI (`AndreyBegma/glass-ui`)** | Liquid Glass UI | Frosted/Liquid Glass design system for React 19 + Tailwind 4 (alt: `artyhoo/shadcn-glass-ui-library`) | https://github.com/AndreyBegma/glass-ui | Mode 3 |
| **CodeXr UI** | Component Library | Production-ready React & Tailwind CSS UI components | https://codexrui.com/ | Mode 3 |
| **Code and Chill Bundles** | Template Bundles | Curated sets of frontend templates and UI component bundles | https://codeandchill.store/collections | Mode 3 |

### 1B.3 Motion & Animation Engines

| Resource | Category | Focus & Key Checks | GitHub / Official URL | JIT Mode |
|---|---|---|---|---|
| **Motion.dev (`motiondivision/motion`)** | Motion Engine | Modern React/JS/Vue animation engine (successor to Framer Motion) | https://github.com/motiondivision/motion · https://motion.dev/ | Mode 2 |
| **Framer Motion (`motiondivision/motion`)** | React Motion | Declarative React gestures, layout animations & `AnimatePresence` (now unified under Motion) | https://github.com/motiondivision/motion | Mode 2 |
| **GSAP (`greensock/GSAP`)** | Timeline / Scroll | High-precision timelines, `ScrollTrigger`, morphing & SVG/DOM animation | https://github.com/greensock/GSAP | Mode 3 |
| **Anime.js (`juliangarnier/anime`)** | Lightweight Engine | Fast, lightweight JS animation engine for CSS, SVG, DOM & JS objects | https://github.com/juliangarnier/anime | Mode 3 |
| **Motion-Primitives (`ibelick/motion-primitives`)** | Motion UI Blocks | Copy-paste animated React blocks & micro-interactions built on Motion + Tailwind | https://github.com/ibelick/motion-primitives | Mode 3 |

### 1B.4 3D, Spatial & Generative Visuals

| Resource | Category | Focus & Key Checks | GitHub / Official URL | JIT Mode |
|---|---|---|---|---|
| **Three.js (`mrdoob/three.js`)** | 3D / WebGL / WebGPU | Industry-standard WebGL/WebGPU 3D scenes, shaders, particles & spatial canvases | https://github.com/mrdoob/three.js | Mode 3 |
| **Spline (`splinetool/spline-viewer`)** | 3D Scene Editor | Interactive 3D web design tool & lightweight embeddable runtime | https://spline.design/ · https://github.com/splinetool/spline-viewer | Mode 3 |
| **react-spline (`splinetool/react-spline`)** | 3D React Wrapper | Official React wrapper (`@splinetool/react-spline`) for embedding interactive Spline scenes *(2D skeletal alt: `esotericsoftware/spine-runtimes`)* | https://github.com/splinetool/react-spline | Mode 3 |
| **Haikei** | SVG Generator | Procedural SVG generator for organic blobs, waves, grids & layered gradients | https://haikei.app/ | Mode 3 |

### 1B.5 Design Inspiration & Pattern Libraries (Active When Required)

| Resource | Category | Focus & Key Checks | URL | Usage |
|---|---|---|---|---|
| **Mobbin** | Product UX Flows | Real-world iOS, Android & web UI screen flows and interaction patterns | https://mobbin.com/ | Active Inspiration (When Required — Stage A) |
| **Dribbble** | Visual Showcase | UI concepts, micro-interaction showcases & visual direction | https://dribbble.com/ | Active Inspiration (When Required — Stage A) |
| **Pinterest** | Moodboards & Grids | Visual moodboards, typography, editorial layouts & color-palette exploration | https://www.pinterest.com/ | Active Inspiration (When Required — Stage A) |

> **Active Inspiration Policy:** Do not treat Mobbin, Dribbble, and Pinterest as passive links only—actively consult them during Stage A / Step 3 whenever UX screen flows, UI concepts, or moodboards are needed, and synthesize patterns cleanly without verbatim asset copying or bypassing auth/CAPTCHAs.

---

## 2. Backend, Email & Production Shipping (Stage B & Stage D)

| Resource | Category | Focus & Key Checks | URL |
|---|---|---|---|
| **103 Things Before Shipping to Production** | Backend | 103 production checks covering databases, reliability, security, deployments, payments, and AI features | https://vikasbuilds.com/resources/103-things-before-shipping-to-production |
| **Professional Email with Forwarding & SMTP** | Tools | Domain email forwarding, SMTP replies, SPF, DKIM, DMARC, and safe DNS delivery testing | https://vikasbuilds.com/resources/free-professional-email-setup |

---

## 3. Security, Auth, Privacy & DPDP Compliance (Stage C)

| Resource | Category | Focus & Key Checks | URL |
|---|---|---|---|
| **App Security: Server Controls & Client Hardening** | Security & Privacy | Server authorization, verified payments, release hardening, tested recovery, client-check limits | https://vikasbuilds.com/resources/application-security-playbook |
| **Complete Website & App Security Checklist** | Security & Privacy | 27 checks for secrets, permissions, sessions, APIs, uploads, payments, and recovery | https://vikasbuilds.com/resources/website-app-security-checklist |
| **Advanced Website & App Security Checklist** | Security & Privacy | 20 advanced risks (TOTP replay, unsafe proxies, database views) with stack audit prompts | https://vikasbuilds.com/resources/advanced-website-app-security-checklist |
| **IDOR and BOLA: Practical Developer Guide** | Security & Privacy | Object-level permissions, scoped queries, PostgreSQL RLS examples, authorization test matrix | https://vikasbuilds.com/resources/idor-bola-developer-guide |
| **Secure 2FA and MFA: 10-Minute Guide** | Security & Privacy | MFA enrollment, verification, replay protection, attempt limits, session & factor-change safety | https://vikasbuilds.com/resources/secure-mfa-developer-guide |
| **Admin 2FA: The 2 Checks Most Tutorials Miss** | Security & Privacy | Atomic TOTP replay protection, session rotation, server permissions, RFC/OWASP references | https://vikasbuilds.com/resources/admin-2fa-security-guide |
| **What 7,778 Suspicious Requests Reveal** | Security & Privacy | Real-world probe patterns (9 patterns), visual diagrams, release checklist, self-audit prompt | https://vikasbuilds.com/resources/what-7778-suspicious-requests-reveal |
| **A More Secure Android Referral System** | App Development | Attribution, authenticated users, server-side eligibility checks, duplicate reward protection | https://vikasbuilds.com/resources/secure-android-referral-system |
| **DPDP Act: Beyond the Basics** | Security & Privacy | Processing grounds, security, user rights, children, oversight, phased timing | https://vikasbuilds.com/resources/dpdp-act-beyond-the-basics |
| **DPDP Rules 2025: All 23 Rules** | Security & Privacy | Plain-English guide to all 23 DPDP Rules with founder examples and commencement schedule | https://vikasbuilds.com/resources/dpdp-rules-2025-founder-guide |
| **WhatsApp Security: Settings, Devices & Recovery** | Security & Privacy | 14 WhatsApp security/privacy settings, linked devices, encrypted backups, business trade-offs | https://vikasbuilds.com/resources/whatsapp-security-guide-2026 |
| **Hidden File Extensions: Safety Guide** | Security & Privacy | Double-extension phishing awareness and safe file-inspection habits (Windows/Mac) | https://vikasbuilds.com/resources/hidden-file-extensions-safety-guide |
| **Homograph Attacks: Spot Fake Links** | Security & Privacy | Look-alike Unicode/Punycode domain detection and safer login habits | https://vikasbuilds.com/resources/homograph-attack-safety-guide |

---

## 4. AI Systems, GEO & AI Citations

| Resource | Category | Focus & Key Checks | URL |
|---|---|---|---|
| **Claude Company OS Blueprint** | AI | 7 working departments, 42 AI capability entries, source repos, installation checks, `CLAUDE.md` example | https://vikasbuilds.com/resources/claude-company-os-blueprint |
| **Hermes Agent (`NousResearch/hermes-agent`)** | AI / Agentic | Open-source self-improving AI agent with skill-learning loop, persistent cross-session memory, multi-platform gateways & fine-tuning trajectories | https://github.com/NousResearch/hermes-agent |
| **SEO and Google AI Visibility (GEO)** | AI | Indexing, useful content, Search Console impressions, and realistic AI citation tracking | https://vikasbuilds.com/resources/beyond-traditional-seo-geo |
| **AI Citations: Research & Honest Outreach** | AI | Repeatable AI citation research log, source verification, and honest editorial outreach | https://vikasbuilds.com/resources/ai-citation-outreach-kit |

---

## 5. App Launch, ASO & Growth

| Resource | Category | Focus & Key Checks | URL |
|---|---|---|---|
| **Google Play Store ASO: Complete Guide** | Play Store | Keyword research, clear descriptions, honest screenshots, app quality, measured experiments | https://vikasbuilds.com/resources/play-store-aso-complete-guide |
| **18 Places to Research for Launch** | App Marketing | 18 app/website launch platforms with audience fit, submission rules, and fee checks | https://vikasbuilds.com/resources/18-best-free-places-to-launch-app-website-nov-2026 |
| **Free Launch Channels: Rules & Checks** | App Marketing | Launch communities and directories for apps/SaaS with audience fit and submission rules | https://vikasbuilds.com/resources/free-places-to-launch-your-app |
| **10 Things to Do After Publishing Website** | Growth | Search Console, sitemaps, useful search terms, mobile usability, analytics, contact paths | https://vikasbuilds.com/resources/website-launch-guide |
| **First 100 App Downloads Case Study** | Growth | Store listings, referrals, launch communities, short videos, measurement limits | https://vikasbuilds.com/resources/how-i-got-100-downloads-for-reelblink |
| **35 Features to Grow Your Mobile Game** | Growth | Retention, rewards, sharing, saved progress ideas with practical limits and examples | https://vikasbuilds.com/resources/35-features-to-grow-your-mobile-game |

---

## Evidence and change control

- **MUST** treat external resource checklists as optional supplementary references (Developer Choice per `docs/skills.md`).
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision.

## Vibe-Code enforcement

- **MUST** verify the latest approved feature spec version before changing implementation.
- **MUST** stop if this document conflicts with approved guidelines; pursue a guideline revision rather than an implicit exception.
