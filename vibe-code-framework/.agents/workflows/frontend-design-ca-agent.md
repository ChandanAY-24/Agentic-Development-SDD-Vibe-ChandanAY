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

1. **Design Research & Golden Rules:**
   - Invoke `.agents/skills/ui-ux-design-expert/SKILL.md` (and ADLC `team-3-ca-agent` if in ADLC mode).
   - Apply **Golden Rules of Design**: Rule of Thirds, Golden Ratio (`1.618`), 60-30-10 Color Balance, Visual Hierarchy (F-Pattern / Z-Pattern), 8pt Spacing Grid, Fluid `clamp()` Typography, Fitts's Law (`>= 44px` touch targets), Hick's Law, and WCAG AA contrast (`>= 4.5:1`).
   - Actively inspect award-winning references (**MotionSites.ai**, **Mobbin**, **Pinterest**, **Awwwards**, **Dribbble**, **Godly**, **Land-book**, plus 3D/animation references like `Three.js`, `GSAP`, `motion`) without verbatim copying.
2. **Explore Multiple Directions Before Locking:**
   - Propose **2–3 distinct, production-grade design directions** (with 4-Layer Design Stack, Shadow Metaphor, and trade-offs).
   - Explicitly cover **Public Landing Page**, **Home Page**, **Login / Auth Page**, and **Core App / Dashboard** views across `375px`, `768px`, `1280px`, and `1920px+` viewports, including `empty`, `loading`, `error`, and `success` states.
3. **Hard Stop Gate #3 (Design Verification):**
   - Lock the chosen direction in `docs/design.md` and `.agents/templates/FRONTEND-DESIGN-BLUEPRINT.md`.
   - Ask the developer to **manually verify and confirm** the frontend design before coding the prototype.
4. **Stage A Seed-Data Prototype:**
   - After Gate #3 confirmation, build the interactive frontend prototype using **mock/seed data** only (no backend/database mutations yet) and verify live via `/run-ca-agent` + `.agents/skills/ui-fidelity-review/SKILL.md` + `.agents/skills/accessibility-auditor/SKILL.md`.
5. **Hard Stop Gate #4 (Prototype Approval):**
   - Ask the developer to inspect and approve the working seed-data Frontend Prototype before proceeding to `/backend-design-ca-agent`.

## Stop Conditions

**MUST** stop if Gate #2 is unconfirmed, if external skills are installed without developer permission, or if backend/BaaS code is requested before Gate #4 prototype approval.
