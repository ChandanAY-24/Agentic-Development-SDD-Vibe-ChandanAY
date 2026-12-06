# Vibe-Code Guide: First-to-Last Suggestion & Deployment Guidance Agents

> **Goal:** Build the *exact* product in the developer's mind—from **Research & Pain-Point Solving** through **Design, Planning, Prototyping, Build, Testing, and Live Deployment**—with **zero clashes** and full flexibility.

<!-- SDD-VIBE-3D-DIAGRAM -->
![CI/CD & Quality Gate Pipeline](../docs/diagrams/flow-cicd-devops.svg)

---

## 1. What Makes a Suggestion / Guidance Agent Actually Work?

Most AI coding assistants fail developers in three ways:
1. **They jump straight into code** without confirming the developer's exact mental model or the real-world pain point being solved.
2. **In multi-agent/team mode, they spam** conflicting advice from 5–10 sub-agents at once.
3. **They disappear at deployment**, leaving the developer with a static checklist instead of interactive Pre-Flight → Cutover → Smoke → Rollback guidance.

`Vibe-Code` solves all three using **`workflow-deployment-guider`** (`.agents/skills/workflow-deployment-guider/SKILL.md`) and **`DEVELOPER-INTENT-BRIEF.md`**:

| Principle | How It Works in Vibe-Code |
|---|---|
| **Intent-Mirroring** | Before writing specs or code, mirror back *What I Want Built*, *How It Should Feel*, *Core Pain Points (`PAIN-##`)*, *Non-Negotiables*, and *Non-Goals*. |
| **Single-Voice Synthesis** | Only **one** Guider synthesizes findings into a single **Ranked Suggestion Card** (Max 3 options, 1 recommended default, 1 exact command). |
| **Chat Next-Move & Developer Choice** | Close suggestions or completed steps with **either** a concrete **Best Next Move (Recommended)**, **Developer's Choice** options, **or both** together. |
| **Pain-Point First** | Every suggestion explicitly names the bottleneck or failure mode it solves—never generic "best practice" fluff. |
| **Intent-Drift Guard** | At every phase gate (Demo, Flat Mode Feature Note, Pre-Deploy), compare what was built against `DEVELOPER-INTENT-BRIEF.md`. |
| **Zero-Clash Flexibility** | 100% optional. Works across Pure 1-in-2 `SDLC` without adding overhead to quick tasks. |

---

## 2. First-to-Last Guidance Across Every Phase

| Phase | What the Suggestion Agent Focuses On | Concrete Output |
|---|---|---|
| **0–1. Research & Pain-Point Discovery** | Real operator pain points, why existing workarounds fail, compliance/regulations, and build-vs-buy fit. | `DEVELOPER-INTENT-BRIEF.md` + `PAIN-##` table |
| **1b. Design (System & UI/UX)** | HLD/LLD boundaries, bottleneck solutions (latency, DB consistency, legacy API limits), DB/API/`FEAT-###` contracts, UX feel. | Ranked architecture & UX options + recommended default |
| **1c. Planning** | MVP vs. v2 cuts targeting top pain points first, `FEAT-###` slicing, disjoint `Allowed files` (`docs/task.md`). | Bounded plan + risk watchlist |
| **2. Sensory Demo** | 3 concrete visual/UX refinements (`:3000`) to match the developer's exact mental picture. | Intent-Drift Check before locking specs |
| **3. Build, Test & Problem-Solving** | Missing edge cases, root-cause fixes for failing TDD / runtime errors (`debugging-analyst`), secret/RBAC hardening. | Green `logs/test.log` + `verify-ca-agent` |
| **4. Live Deployment Copilot** | Interactive 4-stage cutover: **Pre-Flight** → **Safe Migration/Secrets** → **Staged Cutover** → **Smoke Watch & One-Command Rollback**. | Zero-surprise production launch + `docs/memory.md` |

---

## 3. How Multi-Agent Guidance Works Without Clashing

When delegating sub-tasks during complex builds:
1. **Single-Voice Synthesis:** Research, Design, Dev, QA/Security, and Deployment checks are synthesized into **one** **Guider Suggestion Card**.
2. **Disjoint Ownership:** Sub-tasks work on isolated `feat/FEAT-###-TASK-###-*` branches/worktrees (`docs/task.md`) so suggestions never collide with concurrent edits.
3. **Interactive Deployment:** During `/verify-ca-agent`, read-only Pre-Flight checks run first, then the Cutover & Rollback Card is presented for human sign-off before deployment proceeds.