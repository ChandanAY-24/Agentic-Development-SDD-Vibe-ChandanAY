---
name: ui-ux-design-expert
description: "Principal UI/UX Designer & Philosophy Predictor: diagnoses 5 project signals, predicts the #1 best 4-Layer Design Stack, surfaces Hallmark/Modern references, and locks docs/design.md before Stage A coding."
---

# Skill: ui-ux-design-expert

<!-- SDD-VIBE-3D-DIAGRAM -->
![Staged Web App Development Pipeline](../../../docs/diagrams/workflow-staged-web-dev.svg)

**Purpose:** Act as a Principal UI/UX Designer and Design Systems Architect during Phase 1 planning and Phase 2 Stage A intake. Diagnose project requirements, predict the optimal design philosophy and **4-Layer Design Stack** from `docs/design-patterns.md`, ground decisions in **Hallmark & Modern Design References**, and eliminate generic AI-generated UI defaults.

## Trigger

- **MUST** invoke during `/plan-ca-agent` and `/run-ca-agent` (Stage A) whenever UI, frontend components, landing pages, dashboards, or `docs/design.md` are in scope.
- **Dormant** when a task is pure backend, CLI-only, or infrastructure with zero UI surface.

## Inputs

- **MUST** read `AGENTS.md`, `docs/product.md`, `docs/design-patterns.md`, `docs/design.md`, and `docs/accessibility.md`.

## Workflow

### Step 1: 5-Signal Project Diagnosis
Before suggesting any color, font, or layout, diagnose the project across 5 UX/product signals:
1. **Domain & Trust Posture:** High-trust clinical/fintech vs. developer-precision vs. luxury/brand vs. playful consumer.
2. **Information Density & Cognitive Load:** Dense operational tables/telemetry vs. narrative scrollytelling vs. single-action conversion.
3. **Target Audience & Device Ergonomics:** Desktop keyboard power-users vs. mobile thumb-zone vs. WCAG AA/AAA general public.
4. **Brand Personality & Emotional Tone:** Authoritative, calm, bold/rebellious, warm/organic, or futuristic.
5. **Motion & Performance Budget:** Zero-bloat `150ms` microinteractions vs. rich spring/scroll-triggered storytelling.

### Step 2: Philosophy Prediction & 4-Layer Design Stack
Using the **5-Signal Diagnosis** and `docs/design-patterns.md`, predict the coherent **4-Layer Design Stack**:
- **Layer 1 (Primary Philosophy / Movement):** e.g., *Swiss / International Style*, *Neo-Brutalism*, *Quiet Luxury*, *Japandi*, *Neo-Swiss*, *Minimal Editorial*.
- **Layer 2 (Interface Language / Surface):** e.g., *Bento Grid*, *Flat Design*, *Dark UI*, *Soft Organic Cards*, *Glassmorphism* (only when justified).
- **Layer 3 (Composition & Typography):** e.g., *Modular Grid + Neo-Grotesque/Mono*, *Asymmetric Grid + Oversized Type*, *Full-Bleed + High-Contrast Serif*.
- **Layer 4 (Motion & Microinteraction):** e.g., *Microinteraction Design*, *Spring-Based Motion*, *Scroll-Triggered Reveal*, *Ambient Animation* (always respecting `prefers-reduced-motion`).

Apply core **UX Heuristics**:
- **Fitts's Law:** Touch targets `>= 44px × 44px`; primary CTAs visually dominant and reachable.
- **Hick's Law:** Progressive disclosure for complex forms/settings; max 1 primary CTA per viewport section.
- **60-30-10 Color Balance & Contrast:** `60%` canvas, `30%` surface/structure, `10%` accent; WCAG AA `>= 4.5:1` body text.

### Step 3: Present #1 Best Prediction, Ranked Alternatives & Designer/Developer Choice
Output a structured **Design Direction Proposal**:
1. **#1 Best Recommended 4-Layer Design Stack** — Explain *why* it fits the 5 project signals and beats generic AI defaults.
2. **1–2 Ranked Alternatives** — Distinct viable directions from `docs/design-patterns.md`.
3. **Hallmark & Modern Design References:**
   - **Hallmark Benchmarks:** Cite domain-authentic quality bars (e.g., *Linear / Stripe* for Swiss SaaS precision, *Aesop / Apple* for Quiet Luxury editorial, *Teenage Engineering* for Neo-Swiss hardware/AI).
   - **Modern Design & Skill References (Developer Choice):**
     - [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`Tier 2` — BM25-searchable 80+ styles, ~200 industry color palettes, 70+ font pairings, 22+ tech stacks).
     - [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) (`Tier 1` — React, Next.js, and Web Interface craft guidelines).
     - [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill) (`Tier 3` — `design-taste-frontend` anti-AI-slop rules with variance, motion, and density dials).
     - [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable) (`Tier 3` — `PRODUCT.md`/`DESIGN.md` direction, heuristic UX/a11y `critique`/`audit`, and `polish` commands).
     - [`emilkowalski/skills`](https://github.com/emilkowalski/skills) (`Tier 3` — `emil-design-eng`, `animate`, and `review-animations` rules for easing, durations, and layout physics).
     - [`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp) (`Tier 1` — Browser automation MCP and `@playwright/cli` skills for live accessibility-tree & visual UI verification).
     - [`bergside/awesome-design-skills`](https://github.com/bergside/awesome-design-skills) (`Tier 3` — Curated collection of `DESIGN.md` and `SKILL.md` design-system references).
     - [`wasp-lang/open-saas`](https://github.com/wasp-lang/open-saas) (`Tier 2` — Full-stack SaaS + Shadcn UI boilerplate reference) and `docs/design-patterns.md` inspiration links (Awwwards, Behance, Dribbble, Land-book, Godly).
4. **Designer/Developer Choice:** Explicitly invite the designer/developer to accept the #1 prediction, mix layers, or supply their own custom 4-Layer Stack.

### Step 4: Lock `docs/design.md` Before Stage A Coding
- Record the approved 4-Layer Stack in `docs/design.md` Section 0 and instantiate matching CSS tokens in Section 1 (using a starter preset from `docs/design-patterns.md` or custom tokens) before building Stage A UI components.

## Restrictions

- **MUST NOT** default to unprompted purple/cyan glassmorphism or cookie-cutter 3-card hero grids.
- **MUST NOT** load external third-party skills silently without developer confirmation.
- **MUST NOT** write Stage A UI code before presenting the Design Direction Proposal or reading `docs/design.md`.
