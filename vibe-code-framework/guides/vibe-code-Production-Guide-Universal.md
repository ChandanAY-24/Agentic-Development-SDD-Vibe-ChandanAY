# AI-Powered Project Development — Universal Vibe-Code Stage A & Prototype-to-Production Production Guide for Any Project

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code 1-in-2 Single Workflow 3D Stack](../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Framework:** Vibe-Code (1-in-2 Single Workflow: Vibe-Coding Sensory Discovery + SDD-TDD Contract Assurance)  
**Author:** Chandan Adhikary  
**Application Scope:** Universal (SaaS Platforms, Consumer Web Apps, B2B Dashboards, Marketplaces, Enterprise Core, FinTech, HealthTech, AI Interfaces)  
**Reference Example:** EduSphere Multi-Tenant School Management System (SMS)  
**Target IDEs:** Claude Code, Cursor, Windsurf, Antigravity, GitHub Copilot, Codex, Trae, VS Code with AI Agents  

---

## 1. Executive Summary & Guiding Philosophy

**Vibe-Code (1-in-2 Single Workflow)** unifies **Vibe-Coding's** rapid frontend-first sensory prototyping with **Spec-Driven Development (SDD) + Test-Driven Development (TDD)** contract-first engineering. Instead of choosing between speed and rigor, every project moves through one cohesive **4-Phase Hybrid Staged Pipeline**:

1. **Phase 1 — Architecture & Vibe Discovery:** Synthesize domain knowledge, HLD/LLD (`docs/system-architecture.md`), aesthetic tokens (`docs/design.md`), and living prompts (`docs/plan.md`, `docs/prompts.md`).
2. **Phase 2 — Frontend-First Sensory Demo & Living Spec:** Build the frontend UI first (`PROTOTYPE` → `DRAFT` specs in `docs/features/`), launch a live demo (`/run-ca-agent` at `:3000`), and iterate conversationally until design and UX are visually signed off.
3. **Phase 3 — Formal Flat Mode Feature Note & TDD Frontend-First Sensory Demo & Verification:** Lock feature contracts (`IN REVIEW` → `APPROVED` in `docs/features/` & `docs/decision-log.md`), write failing tests (`RED` via `/verify-ca-agent`), implement minimal backend/persistence/auth/logic (`GREEN` via `/implement-ca-agent` and `/implement-ca-agent`), and refactor cleanly.
4. **Phase 4 — Quality Audit & Production Ship:** Execute `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, and `/verify-ca-agent` before release.

```mermaid
%%{init: {'flowchart': {'curve': 'basis', 'padding': 16, 'nodeSpacing': 32, 'rankSpacing': 44}}}%%
flowchart LR
    classDef p1 fill:#0f172a,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc;
    classDef p2 fill:#2e1065,stroke:#c084fc,stroke-width:1.5px,color:#faf5ff;
    classDef p3 fill:#082f49,stroke:#38bdf8,stroke-width:1.5px,color:#f0f9ff;
    classDef p4 fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ecfdf5;

    P1["`**🏛️ Phase 1: Architecture & Vibe**
• Domain + HLD/LLD
• docs/plan.md & design.md
• /plan-ca-agent`"]:::p1
    P2["`**🎨 Phase 2: Frontend Sensory Demo**
• PROTOTYPE → DRAFT UI
• /run-ca-agent (:3000)
• Visual Sign-Off`"]:::p2
    P3["`**🧪 Phase 3: Flat Mode Feature Note & TDD**
• APPROVED Flat Mode Feature Note
• RED (/testing) → GREEN (/tdd)
• Backend, DB & Auth`"]:::p3
    P4["`**🚀 Phase 4: Audit & Ship**
• /review & /verify
• /security-audit
• /verify-ca-agent`"]:::p4

    P1 -->|"Sign-Off"| P2
    P2 ==>|"UI Approved"| P3
    P3 -->|"All Green"| P4
```

### Non-Negotiable Directives
- **Never Code Speculatively:** Inspect `AGENTS.md`, `docs/INDEX.md`, and `docs/constitution.md` before writing code.
- **Pre-Prompting Domain & System Design Synthesis:** Establish domain vocabulary, compliance rules, and HLD/LLD before Prompt 1.
- **Mandatory Development Logging (`logs/`):** Write all sanitized dev, test, server, and error logs to `logs/dev.log`, `logs/test.log`, `logs/server.log`, and `logs/error.log`.
- **Flat Mode Pacing & Universal Spec Format:** Build one `FEAT-###` at a time using Flat (`docs/features/NNN-name.md`) for Tier 1–2, Modular 2.1 (`docs/features/NNN-name/{feature,acceptance,test-plan}.md`), or Modular 2.2 (`docs/features/<module>/NNN-name/{feature,acceptance,test-plan}.md`) for Tier 3.

---

## 2. Universal Variable Substitution Matrix

Replace these placeholders when adapting this guide to any project:

| Placeholder | Meaning | Example (EduSphere SMS) |
|---|---|---|
| `{{PROJECT_NAME}}` | Project workspace folder name (developer choice: `UPPERCASE`, `lowercase`, `CamelCase`, `snake_case`, `kebab-case`, etc.) | `EduSphereSMS` / `edusphere-sms` |
| `{{DOMAIN}}` | Industry & regulatory domain | `K-12 Multi-Tenant EdTech (FERPA)` |
| `{{FRONTEND_STACK}}` | UI framework & styling tokens | `Next.js App Router + Tailwind + Shadcn UI` |
| `{{BACKEND_STACK}}` | API, ORM & database engine | `TypeScript API + Prisma + PostgreSQL RLS` |
| `{{AUTH_MODEL}}` | Authentication & authorization model | `JWT + RBAC (Admin, Teacher, Student, Parent)` |
| `{{TEST_RUNNER}}` | Unit, integration & E2E runner | `Vitest + Playwright` |

---

## 3. Step-by-Step 1-in-2 Production Execution Playbook

### Step 0: Blueprint Setup & Command Verification
1. Copy `vibe-code-framework/` to `{{PROJECT_NAME}}/` and open it at the workspace root.
2. Verify all 9 optional `*-ca-agent` commands appear in the IDE chat `/` dropdown and via `ls .agents/commands/*-ca-agent.md`.
3. Launch the In-IDE Project-Manager-Dashboard (`/dashboard-ca-agent` at `http://127.0.0.1:4400`).

### Phase 1: Architecture & Vibe Discovery (`/plan-ca-agent`, `/plan-ca-agent`)
- Synthesize domain knowledge, `docs/product.md` (`CAP-###`), `docs/prd.md` (`REQ-###`), `docs/system-architecture.md` (HLD/LLD), `docs/design.md` (aesthetic tokens), `docs/plan.md`, and `docs/prompts.md`.
- Initialize `docs/task.md` and `docs/phases.md`. Obtain human sign-off on architecture and visual direction.

### Phase 2: Frontend-First Sensory Demo (`/implement-ca-agent`, `/run-ca-agent`)
- Create a `PROTOTYPE` → `DRAFT` feature spec in `docs/features/001-<feature>.md`.
- Scaffold the interactive frontend UI with realistic mock/client state (no production DB/auth yet).
- Run `/run-ca-agent` (`http://localhost:3000`) and iterate conversationally until layout, responsiveness, and UX are approved.

### Phase 3: Formal Flat Mode Feature Note & Frontend-First Sensory Demo & Verification TDD (`/verify-ca-agent`, `/verify-ca-agent`, `/implement-ca-agent`)
- Promote the feature spec to `IN REVIEW` → `APPROVED` (indexed in `docs/features/`, approval record in `docs/decision-log.md`).
- Run `/verify-ca-agent` to verify `AC-FEAT###-##` Given/When/Then scenarios and `TEST-FEAT###-##` mappings.
- **RED:** Run `/verify-ca-agent` to write and confirm failing tests against each `AC-*`.
- **GREEN & REFACTOR:** Run `/implement-ca-agent` to implement minimal backend APIs, database schemas, RLS/auth guards, and input validation until all tests pass, then refactor cleanly.

### Phase 4: Quality Audit & Production Ship (`/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/verify-ca-agent`)
- Run `python scripts/check_docs.py` and `python scripts/manifest.py --check` (0 errors required).
- Execute `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, and `/verify-ca-agent` to sign off the release.

---

## 4. Custom Feature Lifecycle & Preset Multi-IDE Chat Tabs

> **Pure 1-in-2 SDLC:** Every feature in `vibe-code-framework/` follows the 4-phase 1-in-2 workflow (`/plan-ca-agent` → `/run-ca-agent` → `/implement-ca-agent` → `/verify-ca-agent`) so nothing runs speculatively.

### Preset Multi-IDE Chat Tabs (Claude Code, Antigravity, Cursor, Windsurf, Codex, Copilot)
1. Run `python scripts/sync_ide_adapters.py --ides all` inside `{{PROJECT_NAME}}/`.
2. Every host IDE chat tab now has all `17` `/-ca-agent` commands and `19` SDLC skills preset (`.claude/`, `.agents/workflows/`, `.cursor/`, `.windsurf/`, `.codex/`, `.github/prompts/`).
3. Use dedicated chat tabs per Phase (e.g., Tab 1: `/plan-ca-agent` + `/plan-ca-agent`, Tab 2: `/run-ca-agent`, Tab 3: `/implement-ca-agent`, Tab 4: `/dashboard-ca-agent`) to keep context windows lean.

### External Skill Mapping & Exact Trigger Timing (Max 1–3/Phase, Rank #1 Only)
All external skills require the **5-Point Security Vetting Checklist** ([`docs/skills.md`](../docs/skills.md)) before installation:
- **Core (Always-On):** `anthropics/skills`, `claude-mem`, `serena`, `playwright`, `gitleaks`.
- **Phase 1 (Discovery & Architecture):** `grill-me` (requirement grilling), `find-skill` (verified skill lookup) → `/plan-ca-agent`, `/plan-ca-agent`.
- **Phase 2 (UI Sensory Demo):** `vercel-labs` / `modern-web-guidance` (+ `recharts`, `motion-dev` only if domain requires) → `/implement-ca-agent` + `/run-ca-agent`.
- **Phase 3 (Flat Mode Feature Note & TDD):** `playwright` (E2E) → `/verify-ca-agent` → `/verify-ca-agent` (`RED`) → `/implement-ca-agent` (`GREEN/REFACTOR`).
- **Phase 4 (Security, Audit, Docs & Deploy):** `semgrep`, `trivy`, `trufflehog`, `ppt-master`, `claude-seo` → `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/review-ca-agent`, `/verify-ca-agent`.

### Adding New Custom Features Later or Mid-Development
1. If modifying an already-`PROTOTYPE` / `DRAFT` feature note, run `/plan-ca-agent` (`CR-###`) first.
2. Execute the full Vibe-Code loop for the new feature: `/plan-ca-agent` → `/plan-ca-agent` → `docs/features/NNN-name.md` (`PROTOTYPE`) → `/implement-ca-agent` + `/run-ca-agent` → `/dashboard-ca-agent` → `/verify-ca-agent` (`APPROVED`) → `/verify-ca-agent` → `/implement-ca-agent` → `/review-ca-agent` → `/verify-ca-agent` → `/security-audit-ca-agent`.