---
description: "Dedicated Frontend Design & Research Team phase: Golden Rules of Design, multi-concept exploration, Public Landing/Home/Login/Dashboard blueprints, and seed-data prototype."
argument-hint: "[surface or FEAT-### scope]"
---

# /frontend-design-ca-agent

**Purpose:** Run the dedicated Frontend Design & UI/UX Research Team **after** System Design confirmation (Gate #2) to produce award-winning, production-grade UI blueprints using Golden Rules of Design and external design skills, followed by a seed-data Stage A prototype.

## Pre-Flight JIT Gate

1. **MUST** run `python scripts/resolve_skills.py --command /frontend-design-ca-agent --auto`.
2. **MUST** run `python scripts/route_model.py --command /frontend-design-ca-agent --job ui-prototype` (and `ui-visual-qa` for screenshot/DOM inspection).
3. **MUST** verify Gate #2: `python scripts/task_tracker.py check-gate --next-step FrontendDesign --strict` (in Vibe mode without System Design tasks, confirm project topic & plan first).
4. **MUST** check external design skills: `python scripts/external_skills.py check --surface landing,home,login,dashboard`. For any missing recommended skill (`vercel-agent-skills`, `astryx`, `21st-dev`, `claude-frontend-design`, `modern-web-guidance`, `awesome-design-skills`, `ui-ux-pro-max`, `impeccable`, `emil-design-eng`), **ask developer permission** via `python scripts/external_skills.py request-install --skill <id>` before installing.

## Procedure

1. **Product Discovery, Adaptive Strategy & 5-Pillar Live Research:**
   - Invoke `.agents/skills/ui-ux-design-expert/SKILL.md` (and ADLC `team-3-ca-agent` if in ADLC mode), selecting the appropriate **Execution Mode (`MODE A–H`)** and **Non-Designer Translation Protocol** when needed.
   - Apply **Golden Rules of Design**: Rule of Thirds, Golden Ratio (`1.618`), 60-30-10 Color Balance, Visual Hierarchy (F-Pattern / Z-Pattern), 8pt Spacing Grid, Fluid `clamp()` Typography (never default automatically to `Inter`, `Roboto`, or `Arial`), Fitts's Law (`>= 44px` touch targets), Hick's Law, and WCAG 2.2 AA contrast (`>= 4.5:1`).
   - Conduct **5-Pillar Live Design Research** (`>= 5` real examples across Awwwards, Recent, SiteInspire, Land-book, One Page Love, Lapa Ninja, CSS Design Awards, Behance, Dribbble, Mobbin, Refero, Page Flows, SaaS Landing Page, The Component Gallery, Typewolf, Fonts In Use, Brand New, Emil Kowalski, Motion, GSAP, Lottie), inspecting the 11 dimensions, recording actual URLs + rationale, and **never inventing references** (disclose explicitly if browsing is unavailable).
2. **Explore 3 Genuinely Different Creative Directions Before Locking:**
   - Propose **THREE genuinely different creative directions** (distinct visual philosophies—not color swaps—each with all 12 attributes, 4-Layer Design Stack, Shadow Metaphor, and trade-offs) plus **Brand Identity** (10 touchpoints + Logo-Removed Recognizability Test), **8-Role Hyper-Color Architecture**, **Non-Repetitive Section Composition**, and **5-Category Visual Effects** (`docs/design-patterns.md` §11).
   - Explicitly cover **Public Landing Page**, **Home Page**, **Login / Auth Page**, and **Core App / Dashboard** views across all **6 device tiers** (`375px`, `768px`, `1280px`, `1920px+`) without simply shrinking desktop layouts, including `empty`, `loading`, `error`, and `success` states and the **4-Question Screen Clarity Check**.
3. **Hard Stop Gate #3 (Design Verification):**
   - Lock the chosen direction and motion storyboard (`CSS -> Motion -> GSAP -> Lenis` minimal ladder) in `docs/design.md` and `.agents/templates/FRONTEND-DESIGN-BLUEPRINT.md`.
   - Ask the developer to **manually verify and confirm** the frontend design before coding the prototype.
4. **Stage A Seed-Data Prototype & Design Director Critique:**
   - After Gate #3 confirmation, build the interactive frontend prototype using **mock/seed data** and realistic copy (zero Lorem Ipsum; no backend/database mutations yet), then verify live via `/run-ca-agent` + `.agents/skills/ui-fidelity-review/SKILL.md` (**13-category `1–10` Design Director Critique** screenshot loop + 12-item Anti-Generic check + 8-question Originality Audit) + `.agents/skills/accessibility-auditor/SKILL.md` against the **12-Point Final Acceptance Criteria**.
5. **Hard Stop Gate #4 (Prototype Approval):**
   - Ask the developer to inspect and approve the working seed-data Frontend Prototype before proceeding to `/backend-design-ca-agent`.

## Stop Conditions

**MUST** stop if Gate #2 is unconfirmed, if external skills are installed without developer permission, or if backend/BaaS code is requested before Gate #4 prototype approval.
