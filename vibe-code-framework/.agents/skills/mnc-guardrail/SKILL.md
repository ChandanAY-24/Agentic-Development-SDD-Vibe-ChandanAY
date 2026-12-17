---
name: mnc-guardrail
description: "Dedicated Minimum Necessary Complexity (MNC) & Anti-Overengineering guardrail for prototypes: 3-Question Rule, Decision Hierarchy, and 8-Point Overengineering Audit."
---

# Skill: mnc-guardrail

**Purpose:** Provide an explicit, developer-selectable **Minimum Necessary Complexity (MNC)** guardrail backed by `docs/minimum-necessary-complexity.md` to keep Vibe-Code prototypes fast, clean, and free of speculative abstractions or dependency bloat.

## Trigger

- **Developer Choice (Mode 2 — Suggest / Explicit Invoke):** Available on `/plan-ca-agent`, `/implement-ca-agent`, `/review-ca-agent`, and `/verify-ca-agent` alongside Mode-1 skills (`andrej-karpathy-skill`, `code-reviewer`).
- **Frontend Design Exception (Developer Choice — Informed Ask-First):** In `/frontend-design-ca-agent` (UI/UX design), MNC is **not mandatory**. Only invoke in Frontend Design when the developer explicitly instructs, or after asking the developer—first briefly informing them (strictly according to design scope, nothing else) **how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design**.

## Workflow

1. **Apply Decision Hierarchy:** `Correctness > Simplicity > Maintainability` (defer speculative scale).
2. **Enforce 3-Question Rule:** *(1) Necessity*, *(2) Justification*, *(3) Complexity* before adding new libraries, state managers, or wrappers.
3. **Run 8-Point Overengineering Audit (`0/8` -> `8/8`):** Verify requirement traceability, minimal abstractions, no unjustified dependencies, no duplicate utilities, flat/shallow folders, no hypothetical problems, simplest viable code, and preserved core behavior/security hygiene.
