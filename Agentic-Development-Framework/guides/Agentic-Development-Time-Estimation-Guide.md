# Agentic-Development Time Estimation Guide (ADLC, SDLC & HYBRID)
### Granular Domain-by-Domain Benchmarks for Vibe Coding, SDD, TDD & Agentic Builds

> **Purpose:** Provide realistic, approximate development time ranges for **Solo Developers** and **Parallel Teams** (`Mode: team` / 14-Team Ecosystem) across **Vibe Coding**, **Spec-Driven Development (SDD)**, **Test-Driven Development (TDD)**, and **Agentic / ADLC** tracks, broken down by **Domain**, **Complexity Tier**, and **Lifecycle Phase**.

---

## 1. Quick Summary Matrix (Methodology × Complexity Tier)

| Methodology / Stage | Tier 1 (Small / Easy Feature or Agent) | Tier 2 (Intermediate / Standard MVP) | Tier 3 (Complex / Multi-Agent / Distributed) | Primary Artifact / Gate |
|---|---|---|---|---|
| **Vibe Coding** *(Stage A Frontend Sensory Demo)* | `~1–3 hrs` | `~4–12 hrs` *(0.5–1.5 days)* | `~1.5–4 days` | `PROTOTYPE` → `DRAFT`, `/run-ca-agent` (`:3000`) |
| **SDD** *(Grilling, Architecture, `AGENT-###` / `FEAT-###` Lock)* | `~0.5–1.5 hrs` | `~2–6 hrs` | `~1–3 days` | `docs/spec.md`, `APPROVED` contract, `check_docs.py` |
| **TDD** *(Red-Green-Refactor: Unit, Integration, E2E)* | `~1.5–4 hrs` | `~4–12 hrs` *(0.5–1.5 days)* | `~2–5 days` | `AC-FEAT###-##` → `TEST-FEAT###-##`, `logs/test.log` |
| **Agentic / ADLC** *(Sandbox, `AGENT-###`, Eval Gates, Guardrails)* | `~3–8 hrs` | `~1–3 days` | `~4–12 days` | `AGENT-###`, `EVAL-AGENT###-##`, `ai_security_check.py` |
| **HYBRID** *(Full SDLC App + ADLC Agents)* | `~4–10 hrs` | `~2–5 days` | `~1–3 weeks` | Both `FEAT-###` & `AGENT-###` gates |
| **FDE Overlay** *(Customer-Embedded Field-to-Core)* | `+2–4 hrs` | `+0.5–1.5 days` | `+2–5 days` | `FDE-###` discovery, hardening, upstreaming |

---

## 2. Granular Domain-by-Domain Time Breakdown (`DOMAIN_TRACK_MAP`)

> *Note:* Ranges below show **MVP / Single-Feature** vs. **Production-Grade** effort for a **Solo Developer** (with AI agent assistance). Parallel **Team / 14-Team Ecosystem** execution typically reduces wall-clock time by **`1.5x–2.5x`** with `+10%` review/handoff overhead.

### A. `ADLC` & `HYBRID` AI / ML Domains

| Domain | Recommended Track | Vibe / Prompt & Trajectory Sandbox | SDD (`AGENT-###` / `FEAT-###` Lock) | TDD + ADLC Evals (Golden, Trajectory, Red-Team) | AI Security, MCP Guardrails & AgentOps | Total MVP (Solo) | Total Production (Solo) |
|---|---|---|---|---|---|---|---|
| **AI Agents & AI Automations** *(MCP, RAG, HITL)* | `ADLC` | `4–12 hrs` | `3–8 hrs` | `6–18 hrs` | `4–10 hrs` | `~2–4 days` | `~5–10 days` |
| **LLMs Model Making, Fine-Tuning & Feature Eng.** | `ADLC` / `HYBRID` | `6–16 hrs` | `4–12 hrs` | `10–28 hrs` | `6–16 hrs` | `~3–6 days` | `~1–2.5 weeks` |
| **ML / Deep Learning / Data Science** | `HYBRID` | `6–16 hrs` | `4–10 hrs` | `10–24 hrs` | `4–10 hrs` | `~2.5–5 days` | `~1–2 weeks` |
| **Computer Vision (CV)** | `HYBRID` | `8–20 hrs` | `4–12 hrs` | `12–32 hrs` | `6–14 hrs` | `~3–7 days` | `~1.5–3 weeks` |

### B. `SDLC` & `HYBRID` Product Domains

| Domain | Recommended Track | Vibe / Sandbox (Stage A) | SDD (Plan, Spec & Handoff) | TDD / Evals (Red-Green-Refactor) | Auth, Security, Audit & Deploy | Total MVP (Solo) | Total Production (Solo) |
|---|---|---|---|---|---|---|---|
| **SaaS & Web Apps** | `SDLC` *(or `HYBRID`)* | `4–12 hrs` | `2–6 hrs` | `6–16 hrs` | `3–8 hrs` | `~1.5–3 days` | `~4–8 days` |
| **E-commerce & Brand / Product / Service** | `SDLC` *(or `HYBRID`)* | `6–16 hrs` | `3–8 hrs` | `8–20 hrs` | `4–10 hrs` | `~2–4 days` | `~5–10 days` |
| **Software & Mobile / Desktop Apps** | `SDLC` | `4–12 hrs` | `3–8 hrs` | `8–24 hrs` | `3–8 hrs` | `~2–4 days` | `~5–12 days` |
| **Operating Systems (OS) & Systems** | `SDLC` | `4–10 hrs` *(CLI/sim)* | `6–16 hrs` | `12–36 hrs` | `6–14 hrs` | `~3–6 days` | `~1–3 weeks` |
| **Regulated (FinTech / HealthTech: HIPAA, PCI-DSS, GDPR)** | `SDLC` / `HYBRID` | `6–14 hrs` | `6–16 hrs` | `12–30 hrs` | `8–20 hrs` | `~3–6 days` | `~1.5–3 weeks` |

---

## 3. Phase-by-Phase & Stage-by-Stage Breakdown (Phases 0–4)

| Phase / Stage | Primary Commands | Per-Feature/Agent Approx. Time | Full MVP Approx. Time | Key Exit Gate |
|---|---|---|---|---|
| **Phase 0: Intake & Activation** | `/activate-ca-agent`, `/team-ecosystem-ca-agent` | `~5–10 min` | `~10–15 min` | `check_docs.py`, `manifest.py --check`, `logs/` verified |
| **Phase 1: Discovery, Grilling & Plan** | `/plan-ca-agent` | `~30–90 min` | `~2–6 hrs` | `0` `CRITICAL` ambiguities, format chosen (`Flat` / `Modular 2.1` / `Modular 2.2`), Post-Planning `docs/*.md` Handoff |
| **Phase 2: Trajectory Sandbox / Stage A UI Demo** | `/run-ca-agent`, `/implement-ca-agent` | `~1–4 hrs` | `~0.5–2 days` | Prompt/trajectory sandbox or `:3000` UI signed off |
| **Phase 3: Contract Lock, TDD & Eval Gates** | `/spec-check-ca-agent`, `/testing-ca-agent`, `/tdd-ca-agent`, `/task-ca-agent` | `~2–8 hrs` | `~1.5–4 days` | `APPROVED` contract, `RED → GREEN → REFACTOR` & `EVAL-AGENT###-##` passing |
| **Phase 4: AI Security, Audit, Release & Ship** | `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/release-check-ca-agent` | `~1–3 hrs` | `~0.5–1.5 days` | `ai_security_check.py` clean, `docs/release-checklist.md` signed off |

---

## 4. Complexity Multipliers & Team Scaling

Apply these multipliers to your base domain estimate when planning sprints or `/plan-ca-agent` roadmaps:

| Factor | Time Multiplier | Why |
|---|---|---|
| **Parallel Team / 14-Team Ecosystem** (`Mode: team`) | `0.45x – 0.65x` wall-clock *(`+10%` review overhead)* | Disjoint `Allowed files` & parallel worktrees (`Team 1–14`) run UI, agents, backend, and QA concurrently |
| **Regulated Compliance** *(HIPAA, PCI-DSS, SOC2, GDPR)* | `+25% – +50%` | Extra threat modeling, audit logs, PII redaction, and RBAC/RLS verification |
| **External APIs / Legacy Systems / Custom MCPs** | `+20% – +40%` | Rate limits, schema drift, retry/circuit-breaker testing, and contract mocking |
| **Data Labeling / Golden Eval Curation (`ADLC` / `CV` / `ML`)** | `+20% – +35%` | Curating clean ground-truth datasets (`EVAL-AGENT###-##`) and red-team suites |
| **First-Time Greenfield Setup** | `+2–4 hrs` one-time | CI/CD pipeline, DB provisioning, auth provider, and staging environment |

---

## 5. Copy-Pasteable Time Estimate Block (for `/plan-ca-agent` & `docs/phases.md`)

```markdown
### Approximate Time Budget ([Domain] — [Track: ADLC | SDLC | HYBRID])
- **Mode:** [Solo | Parallel Team] | **Tier:** [Tier 1 | Tier 2 | Tier 3]
- **Phase 0–1 (Intake, Grilling, Plan & Post-Planning Handoff):** ~[X hrs]
- **Phase 2 (Trajectory Sandbox / Stage A Vibe Sensory Demo):** ~[X hrs]
- **Phase 3 (Contract Lock, TDD Red-Green-Refactor / ADLC Evals):** ~[X hrs / days]
- **Phase 4 (AI Security, Review, Release Check & Deploy):** ~[X hrs]
- **Total Estimated Range:** ~[X–Y days] *(includes [multipliers] buffer)*
```
