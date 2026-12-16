---
description: "Activate Team 3 (Frontend Design & Brand UI/UX) in agentic-team-ecosystem."
argument-hint: "[screen, component, or design system]"
---

# /team-3-ca-agent

<!-- SDD-VIBE-3D-DIAGRAM -->
![14-Team Agentic Ecosystem 3D Topology](../../docs/diagrams/3d-agentic-ecosystem.svg)

**Purpose:** Direct 1:1 invocation of **Team 3: Frontend Design & Brand UI/UX** under Group 2 (`Step 3`, Stage A Sensory Demo).

## Paired Workflow Commands & Best Git Reference
- **Paired Commands:** `/run-ca-agent`
- **Playbook:** `.agents/skills/agentic-team-ecosystem/references/02-discovery-design-dev-teams.md`
- **Best Git Reference (Rank #1 Stars Holder):** [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) (`Tier 1`)

## Procedure
1. **MUST** read `AGENTS.md`, `.agents/skills/agentic-team-ecosystem/SKILL.md`, `docs/design-patterns.md`, and the Team 3 section of `02-discovery-design-dev-teams.md`.
2. **MUST** activate **only Team 3** and run `python scripts/resolve_skills.py --team team-3`.
3. **MUST** invoke `ui-ux-design-expert` first to run Product Discovery + 5-signal diagnosis, resolve all **domain-required surfaces** from `.agents/domain-scopes.json` (`landing`, `home`, `login`, `pricing`, `catalog`, `checkout`, `detail-view`, `settings`, `billing`, `admin`, `search`, `dashboard`, `onboarding`, `notifications`, `error-pages`, `icons` per `docs/design-patterns.md` §14 + `004-design-guide` Part 11), conduct `>= 5` live research examples across the 5 pillars (**using developer-supplied references and external GitHub repos first instead of agent picks whenever provided**, vetted per `004-design-guide` Part 21 §5; disclosing if browsing is unavailable; never fabricating URLs), present **3 genuinely different creative directions** (12 attributes each, 4-Layer Design Stack, Shadow Metaphor, Brand Identity 10 touchpoints + Logo-Removed Test, 8-role Hyper-Color, Non-Repetitive Section Composition, **Part 23 SCSS-first 7-layer vs Tailwind & single-owner animation stack**, **Part 26 Global Loading Experience**, and **single-family Iconography Lock**; no automatic `Inter`/`Roboto`/`Arial` default), and lock `docs/design.md` Section 0 before Stage A UI coding; for **SaaS, CRM, and business-oriented production builds**, consult `.agents/skills/ui-ux-design-expert/references/01-*.md`..`07-*.md` on demand. Run `python scripts/external_skills.py check --domain <scope> --include-icons` and when asking permission to install any external design skill, **brief the developer on *why* it is needed, *where* it will be used, and provide a *source link* (when available) to inspect and recheck the choice**.
4. **MUST** design responsive, accessible UI/UX for the Stage A interactive demo (`ui-fidelity-review` with 13-category `1–10` Design Director Critique screenshot loop + 10-question Part 22 Visual Design Validation + **14-point Cross-Page Visual Consistency** + **Part 24–26 CWV/Lighthouse, Technical SEO/GEO/AEO/AIO, and 8-Category (`A–H`) Final Production Checklist**, `accessibility-auditor` WCAG 2.2 AA) before backend locking.
5. **MUST** surface [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) (`Tier 1`), [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`Tier 2`), [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill), [`heydamir/unslop`](https://github.com/heydamir/unslop), [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable), [`emilkowalski/skills`](https://github.com/emilkowalski/skills), [`Owl-Listener/designer-skills`](https://github.com/Owl-Listener/designer-skills), [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md), [`google-labs-code/design.md`](https://github.com/google-labs-code/design.md), [`alexpate/awesome-design-systems`](https://github.com/alexpate/awesome-design-systems), [`nexu-io/open-design`](https://github.com/nexu-io/open-design), [`enesozturk/dimensional-drawing`](https://github.com/enesozturk/dimensional-drawing), [`penpot/penpot`](https://github.com/penpot/penpot), [Mobbin MCP](https://mobbin.com/griffin), [`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp) (`Tier 1`), [`bergside/awesome-design-skills`](https://github.com/bergside/awesome-design-skills), plus **Component & Icon Libraries** (`shadcn/ui`, `radix-ui/primitives`, `DavidHDev/react-bits`, `magicuidesign/magicui`, `lucide-icons/lucide`, `phosphor-icons/homepage`, `radix-ui/icons`, `tabler/tabler-icons`, `tailwindlabs/heroicons`) as curated UI/UX references (Developer Choice).

## JIT Prompt Suggestion & Reference

- **SHOULD** invoke `.agents/skills/prompt-builder/SKILL.md` (and consult `docs/prompts.md`) when the developer's input is short/ambiguous or long/unstructured:
  - **Scope-Matched:** Pre-fill active `FEAT-###` / `AGENT-###`, `TASK-###`, stack (`docs/tech-stacks.md`), and phase/stage (`docs/phases.md`).
  - **Justified Options (Non-Blocking):** Offer **Option A (Recommended Quick-Fire)**, **Option B (Detailed ChatGPT / Claude XML)** with a 1-line step justification, and **Option C (Your Own Prompt)** so the developer can always run or edit their own prompt.

## Stop conditions
**MUST** stop if backend/auth is attempted before Stage A UI demo verification.
