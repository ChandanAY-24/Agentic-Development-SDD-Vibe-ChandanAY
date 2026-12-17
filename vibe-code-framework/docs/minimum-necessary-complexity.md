# Minimum Necessary Complexity (MNC) & Anti-Overengineering Guide

> **Document class:** Controlled process guideline  
> **Framework:** Vibe-Code  
> **Guideline baseline:** 1.0.0  
> **Status:** Canonical Reference; consult during prototype planning, UI generation, and review

## Purpose

Prevent AI-generated overengineering in rapid Vibe-Code prototypes and sensory demos by enforcing the **Minimum Necessary Complexity (MNC)** philosophy—keeping prototypes fast, clean, understandable, and free of speculative abstractions or unnecessary dependencies.

## Agent read trigger

**MUST** read or consult this file: During `/plan-ca-agent`, `/implement-ca-agent`, `/review-ca-agent`, and `/verify-ca-agent`, or whenever proposing new components, state libraries, dependencies, or folder structures.

---

## 1. Core Philosophy & Principles

1. **YAGNI (*You Aren't Gonna Need It*):** Do not build features, abstractions, or backend/infra layers for hypothetical future requirements.
2. **KISS (*Keep It Simple, Stupid*):** Prefer the simplest understandable solution that satisfies the current prototype goal.
3. **DRY (*Don't Repeat Yourself — Pragmatically*):** Avoid premature abstractions just to eliminate a few repeated lines.
4. **SOLID — Apply Pragmatically:** Keep modules straightforward; do not force simple UI/prototype code into heavy class hierarchies or factories.
5. **Build for Current Requirements:** Focus on the active user flow and demo experience.

---

## 2. Engineering Decision Hierarchy

1. **Correctness:** Does it solve the actual demo/user flow?
2. **Simplicity:** Can we solve it with less code and fewer files?
3. **Maintainability:** Can the developer easily read and tweak it?
4. **Performance:** Does it feel responsive on screen?
5. **Scalability & Extensibility:** Defer unless explicitly requested.

---

## 3. Common AI Engineering Traps & Better Alternatives

| Overengineering Approach | Better Alternative (MNC) |
|---|---|
| Multiple state libraries | Native state or one suitable library |
| Generic reusable everything | Straightforward components for actual views |
| Excessive folder nesting | Flat or simple feature-based organization |
| Unnecessary wrappers & hooks | Direct, readable functions/components |
| Premature backend/microservices | Client-side/mock state for Stage 1 demo |
| Unnecessary new dependencies | Use existing project libraries first |

---

## 4. Mandatory 3-Question Rule

Before adding any new library, abstraction, wrapper, or architectural layer:
1. **Necessity:** Which specific requirement demands this?
2. **Justification:** What measurable problem does this solve?
3. **Complexity:** Can we achieve the same result with a simpler approach?

If any answer is weak, reject the added complexity.

---

## 5. Overengineering Audit (`0/8` Checklist)

- [ ] **1/8:** Does every component serve a documented requirement?
- [ ] **2/8:** Are there unnecessary abstractions or layers?
- [ ] **3/8:** Have unnecessary dependencies been introduced?
- [ ] **4/8:** Are there duplicate functions or utilities?
- [ ] **5/8:** Is the folder structure unnecessarily deep?
- [ ] **6/8:** Are we solving hypothetical problems?
- [ ] **7/8:** Can the implementation be simplified without compromising quality?
- [ ] **8/8:** Are core behavior, security hygiene, and required checks preserved?

---

## Evidence and change control

- **MUST** record owner, revision/date, and rationale when amending prototype guidelines in `docs/guideline-CHANGELOG.md`.

## Vibe-Code enforcement

- **SHOULD** apply the 3-Question Rule before adding new dependencies or abstractions, and run the 8-Point Overengineering Audit before finishing a prototype milestone.
- **Frontend Design Exception (Developer Choice):** In the **Frontend Design phase** (`/frontend-design-ca-agent` / UI/UX design—where visual richness, 3D spatial depth, interaction, motion, and atmosphere naturally introduce complexity), MNC is **not mandatory**. Before applying MNC in Frontend Design, ask the developer—briefly informing them (strictly according to design scope, nothing else) how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design—or apply only when the developer explicitly instructs.
