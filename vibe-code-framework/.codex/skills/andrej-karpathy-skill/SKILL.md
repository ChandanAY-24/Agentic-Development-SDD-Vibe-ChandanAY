---
name: andrej-karpathy-skill
description: "Essential coding discipline: think before coding, simplicity first, surgical changes, and goal-driven verification."
---

# Skill: andrej-karpathy-skill

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Sensory Prototyping 3D Stack](../../../docs/diagrams/3d-sdd-vibe-pipeline.svg)

**Purpose:** Enforce minimal-complexity, high-signal engineering across all coding tasks—eliminating speculative assumptions, over-abstraction, collateral edits, and unverified claims.

## Trigger

- **Essential Core Skill (Mode 1 — Auto-Active):** Triggered on `/plan-ca-agent`, `/implement-ca-agent`, `/review-ca-agent`, `/verify-ca-agent`, and code/feature edits.

## Core Principles

1. **Think Before Coding:**
   - State assumptions explicitly; never guess silently. If multiple interpretations exist, surface them and ask before writing code.
   - If a simpler approach exists, propose it. Push back when complexity is unwarranted.
2. **Simplicity First:**
   - Write the minimum code that solves the problem cleanly. No speculative abstractions, no single-use helpers, no premature configurability for hypothetical future requirements.
3. **Surgical Changes:**
   - Touch only what the task requires. Never "improve" adjacent code, comments, or formatting unrelated to the request.
   - Remove only dead code/imports that your own changes made unused; report pre-existing unused code without deleting it unasked.
4. **Goal-Driven Execution & Verification:**
   - Define verifiable success criteria first (failing test, reproducible check, or observable UI/API state) and loop until verified green.
   - Never claim completion without directly observed command/test output.
5. **Minimum Necessary Complexity (MNC — `docs/minimum-necessary-complexity.md`):**
   - Follow the Decision Hierarchy (`Correctness > Simplicity > Maintainability`), apply the **3-Question Rule** before adding dependencies or wrappers, and run the **8-Point Overengineering Audit** before finishing.
6. **Anti-AI-Slop & Engineering Quality (`docs/rules.md` §17):**
   - Prioritize substance over presentation: zero generic intros/conclusions, filler, buzzwords, or fabricated benchmarks/APIs/references.
   - Challenge weak requirements or questionable assumptions directly; distinguish prototype/MVP vs. production trade-offs.
   - Pass the **6-Question Final Quality Gate** before delivering any response (answers the problem, justified recommendations, no fluff, no unjustified complexity, practitioner-usable, explicit uncertainty/trade-offs).
