# Vibe-Code Time Estimation Guide (Vibe-Code Stage A & Prototype-to-Production)
### Granular Domain-by-Domain Benchmarks for Vibe Coding, SDD & TDD Builds

> **Purpose:** Provide realistic, approximate development time ranges across **Vibe Coding (Stage A)**, **Spec-Driven Development (SDD)**, and **Test-Driven Development (TDD — Stage B)**, broken down by **Domain**, **Complexity Tier**, and **Lifecycle Phase**.

---

## 1. Quick Summary Matrix (Methodology × Complexity Tier)

| Methodology / Stage | Tier 1 (Small / Easy Feature) | Tier 2 (Intermediate / Standard MVP) | Tier 3 (Complex / Modular / Multi-Service) | Primary Artifact / Gate |
|---|---|---|---|---|
| **Vibe Coding** *(Stage A Frontend Sensory Demo)* | `~1–3 hrs` | `~4–12 hrs` *(0.5–1.5 days)* | `~1.5–4 days` | `PROTOTYPE` → `DRAFT`, `/run-ca-agent` (`:3000`) |
| **SDD** *(Grilling, Architecture, `FEAT-###` Lock & Handoff)* | `~0.5–1.5 hrs` | `~2–6 hrs` | `~1–3 days` | `docs/features/`, `FEAT-###` (`APPROVED`), `check_docs.py` |
| **TDD** *(Frontend-First Sensory Demo & Verification: Unit, Integration, E2E)* | `~1.5–4 hrs` | `~4–12 hrs` *(0.5–1.5 days)* | `~2–5 days` | `AC-FEAT###-##` → `TEST-FEAT###-##`, `logs/test.log` |

---

## 2. Granular Domain-by-Domain Time Breakdown

> *Note:* Ranges below show **MVP / Flat Mode** vs. **Production-Grade** effort for AI-assisted SDLC development.

| Domain | Vibe / Sandbox (Stage A) | SDD (Plan, Spec & Handoff) | TDD (Frontend-First Sensory Demo & Verification) | Auth, Security, Audit & Deploy | Total MVP | Total Production |
|---|---|---|---|---|---|---|
| **SaaS & Web Apps** | `4–12 hrs` | `2–6 hrs` | `6–16 hrs` | `3–8 hrs` | `~1.5–3 days` | `~4–8 days` |
| **E-commerce & Brand / Product / Service** | `6–16 hrs` | `3–8 hrs` | `8–20 hrs` | `4–10 hrs` | `~2–4 days` | `~5–10 days` |
| **Software & Mobile / Desktop Apps** | `4–12 hrs` | `3–8 hrs` | `8–24 hrs` | `3–8 hrs` | `~2–4 days` | `~5–12 days` |
| **Operating Systems (OS) & Systems** | `4–10 hrs` *(CLI/sim)* | `6–16 hrs` | `12–36 hrs` | `6–14 hrs` | `~3–6 days` | `~1–3 weeks` |
| **Regulated (FinTech / HealthTech: HIPAA, PCI-DSS, GDPR)** | `6–14 hrs` | `6–16 hrs` | `12–30 hrs` | `8–20 hrs` | `~3–6 days` | `~1.5–3 weeks` |

---

## 3. Phase-by-Phase & Stage-by-Stage Breakdown (Phases 0–4)

| Phase / Stage | Primary Commands | Per-Feature Approx. Time | Full MVP Approx. Time | Key Exit Gate |
|---|---|---|---|---|
| **Phase 0: Intake & Activation** | `/activate-ca-agent` | `~5–10 min` | `~10–15 min` | `check_docs.py`, `manifest.py --check`, `logs/` verified |
| **Phase 1: Discovery, Grilling & Plan** | `/plan-ca-agent` | `~30–90 min` | `~2–6 hrs` | `0` `CRITICAL` ambiguities, format chosen (`Flat` / `Modular 2.1` / `Modular 2.2`), Post-Planning `docs/*.md` Handoff |
| **Phase 2: Stage A Frontend Sensory Demo** | `/run-ca-agent`, `/implement-ca-agent` | `~1–4 hrs` | `~0.5–2 days` | Interactive UI at `:3000` signed off |
| **Phase 3: Flat Mode Feature Note & TDD** | `/verify-ca-agent`, `/verify-ca-agent`, `/implement-ca-agent`, `/plan-ca-agent` | `~2–8 hrs` | `~1.5–4 days` | `PROTOTYPE` / `DRAFT` feature note, `RED → GREEN → REFACTOR` passing |
| **Phase 4: Audit, Security, Release & Ship** | `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/verify-ca-agent` | `~1–3 hrs` | `~0.5–1.5 days` | `0` critical leaks/findings, `docs/acceptance-criteria.md` signed off |

---

## 4. Complexity Multipliers

Apply these multipliers to your base domain estimate when planning sprints or `/plan-ca-agent` roadmaps:

| Factor | Time Multiplier | Why |
|---|---|---|
| **Regulated Compliance** *(HIPAA, PCI-DSS, SOC2, GDPR)* | `+25% – +50%` | Extra threat modeling, audit logs, PII redaction, and RBAC/RLS verification |
| **External APIs / Legacy Systems** | `+20% – +40%` | Rate limits, schema drift, retry/circuit-breaker testing, and contract mocking |
| **First-Time Greenfield Setup** | `+2–4 hrs` one-time | CI/CD pipeline, DB provisioning, auth provider, and staging environment |

---

## 5. Copy-Pasteable Time Estimate Block (for `/plan-ca-agent` & `docs/phases.md`)

```markdown
### Approximate Time Budget ([Domain] — Vibe-Code Stage A & Prototype-to-Production)
- **Tier:** [Tier 1 | Tier 2 | Tier 3]
- **Phase 0–1 (Intake, Grilling, Plan & Post-Planning Handoff):** ~[X hrs]
- **Phase 2 (Stage A Vibe Sensory Demo):** ~[X hrs]
- **Phase 3 (Flat Mode Feature Note & TDD Frontend-First Sensory Demo & Verification):** ~[X hrs / days]
- **Phase 4 (Review, Security Audit, Release Check & Deploy):** ~[X hrs]
- **Total Estimated Range:** ~[X–Y days] *(includes [multipliers] buffer)*
```
