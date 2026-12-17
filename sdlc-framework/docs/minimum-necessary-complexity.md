# Minimum Necessary Complexity (MNC) & Anti-Overengineering Guide

> **Document class:** Controlled process guideline  
> **Framework:** SDLC  
> **Guideline baseline:** 1.0.0  
> **Status:** Canonical Reference; consult during Phase 1 planning, implementation, and pre-commit review

## Purpose

Prevent AI-generated overengineering across domain-specific universal projects by enforcing the **Minimum Necessary Complexity (MNC)** philosophy—delivering production-quality, secure, maintainable software without speculative abstractions, premature infrastructure, or unnecessary complexity.

## Agent read trigger

**MUST** read or consult this file: During `/plan-ca-agent`, `/implement-ca-agent`, `/tdd-ca-agent`, `/review-ca-agent`, and `/verify-ca-agent`, or whenever proposing a new component, dependency, abstraction layer, or service boundary.

---

## 1. Core Philosophy & Principles

1. **YAGNI (*You Aren't Gonna Need It*):** Do not implement features, abstractions, or infrastructure based on hypothetical future requirements.
2. **KISS (*Keep It Simple, Stupid*):** Prefer the simplest understandable solution that satisfies actual, verified requirements.
3. **DRY (*Don't Repeat Yourself — Pragmatically*):** Avoid harmful duplication, but do not create premature abstractions just to eliminate a few repeated lines.
4. **SOLID — Apply Pragmatically:** Use SOLID principles where they measurably improve maintainability; do not force every class or function into an interface or factory.
5. **Build for Current Requirements:** Design for known requirements and realistic constraints, not imaginary future scale.

> **Guiding Principle:** *Build only what is required. Architect only what is justified. Abstract only what is repeated or genuinely needs abstraction. Optimize only what measurements indicate. Scale only when actual demand requires it.*

---

## 2. Engineering Decision Hierarchy

Before implementing or refactoring any component, evaluate trade-offs strictly in this priority order:

1. **Correctness:** Does it solve the actual requirement accurately?
2. **Simplicity:** Can we solve it with less complexity?
3. **Maintainability:** Can another developer understand and modify it easily?
4. **Performance:** Does it meet measurable performance requirements?
5. **Scalability:** Is there an actual, documented scaling requirement?
6. **Extensibility:** Is future flexibility justified by known use cases?

Do not sacrifice **Simplicity** or **Maintainability** for theoretical **Scalability** or **Extensibility**.

---

## 3. Common AI Engineering Traps & Better Alternatives

| Overengineering Approach | Better Alternative (MNC) |
|---|---|
| Microservices by default | Modular monolith |
| Complex RBAC for 2 roles | Simple role-based authorization |
| Generic reusable everything | Reuse only proven common patterns |
| Multiple state libraries | Native state or one suitable library |
| Custom authentication | Established authentication solution |
| Premature caching | Measure before optimizing |
| Multiple configuration layers | Centralized configuration |
| Unnecessary design patterns | Straightforward functions/modules |
| Excessive folder nesting | Feature-based organization |
| Building for hypothetical users | Build for actual users |

---

## 4. Mandatory 3-Question Rule (Pre-Implementation Gate)

Every time an AI agent proposes a new component, library, service, abstraction, or architectural layer, it **MUST** answer:

1. **Necessity:** Which specific approved requirement (`FEAT-###` / `AC-###`) demands this?
2. **Justification:** What measurable problem does this solve?
3. **Complexity:** Can we achieve the same result with a simpler approach?

If the agent cannot justify all three, **reject the additional complexity** and propose the simpler alternative.

---

## 5. Progressive Engineering Stages

Harmonized with `SDLC 1-in-2` and Staged Web App Development:

1. **Stage 1 — Working Solution:** Implement the minimum functionality that satisfies requirements (Frontend sensory demo / core happy path).
2. **Stage 2 — Production Readiness:** Add validation, error handling, security, logging (`logs/*.log`), testing (Red-Green-Refactor TDD), and reliability appropriate to the domain.
3. **Stage 3 — Optimization (Evidence-Driven):** Optimize only based on actual bottlenecks, profiling measurements, and user feedback.
4. **Stage 4 — Scaling (When Required):** Introduce distributed architecture, caching, queues, microservices, and advanced infrastructure only when actual demand requires it.

---

## 6. Domain-Specific Universal Calibration

MNC never means **underengineering**. Calibrate complexity to the domain's real compliance, safety, and reliability floor:

| Domain Tier | Underengineering (Reject) | Good Engineering — MNC (Target) | Overengineering (Reject) |
|---|---|---|---|
| **Standard SaaS / CRUD / Internal Tool** | No input validation, no auth, no tests | Modular monolith, established auth, feature-based folders, risk-based TDD | Microservices, event bus, custom ORM/auth, 15-layer abstractions |
| **E-Commerce / Consumer App** | Unsafe checkout/state, missing payment webhooks | Single datastore + transactional boundaries, established payment SDK, clean UI state | Distributed saga orchestrator for MVP, multi-region active-active on day 1 |
| **Regulated (Healthcare / Fintech / Legal)** | Missing audit logs, no RBAC/PII redaction, skipped compliance checks | Explicit compliance controls (HIPAA/PCI-DSS/GDPR), encrypted PII, audit trail, simple RBAC | Custom cryptography, speculative multi-tenant federation before first tenant |
| **AI / ML / RAG / Agentic Systems** | Unbounded loops, no evals, prompt injection exposure | Single-orchestrator pipeline, deterministic tool contracts, golden evals, budget caps | Multi-agent swarm for a single-step task, custom vector DB from scratch |

---

## 7. Overengineering Audit (`0/8` Checklist) & Agent Prompt

Before completing any feature, module, or `/review-ca-agent` / `/verify-ca-agent` gate, run this **8-Point Overengineering Audit**:

- [ ] **1/8:** Does every component serve a documented requirement?
- [ ] **2/8:** Are there unnecessary abstractions or architectural layers?
- [ ] **3/8:** Have unnecessary dependencies been introduced?
- [ ] **4/8:** Are there duplicate functions, utilities, or implementations?
- [ ] **5/8:** Is the folder structure unnecessarily deep?
- [ ] **6/8:** Are we solving hypothetical problems?
- [ ] **7/8:** Can the implementation be simplified without compromising quality?
- [ ] **8/8:** Are security, correctness, and required tests preserved?

### Compact Agent Instruction Contract
- **Requirement-First:** Implement only explicitly defined or technically necessary requirements.
- **Architecture & Code Discipline:** Prefer a modular monolith; avoid single-use abstractions, wrappers, and speculative helpers.
- **Technology Discipline:** Prefer existing project libraries; justify any new dependency via the 3-Question Rule.
- **Scope Control:** Do not modify unrelated modules or refactor working code without a clear technical reason.

---

## Evidence and change control

- **MUST** record owner, revision/date, relevant approval reference, and traceable evidence in the applicable project instantiation.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision.

## SDLC enforcement

- **MUST** apply the 3-Question Rule during `/plan-ca-agent` before adding new architectural layers or dependencies.
- **MUST** pass the 8-Point Overengineering Audit (`8/8`) during `/review-ca-agent` and `/verify-ca-agent` without compromising correctness, security, or TDD coverage.
- **Frontend Design Exception (Developer Choice):** In the **Frontend Design phase** (`/frontend-design-ca-agent` / UI/UX design—where visual richness, 3D spatial depth, interaction, motion, and atmosphere naturally introduce complexity), MNC is **not mandatory**. Before applying MNC in Frontend Design, ask the developer—briefly informing them (strictly according to design scope, nothing else) how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design—or apply only when the developer explicitly instructs.
