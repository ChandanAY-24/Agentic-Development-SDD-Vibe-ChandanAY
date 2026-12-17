# 2-Step REA Clean-Room & Original Content Prompt Template

> **Purpose:** Copy-pasteable 2-step prompt for running `/reverse-engineering-ca-agent` or Team 2 (REA) with clean-room architecture deliverables and copyright-safe original content generation.

---

## Step 1 — Reverse Engineering Architect (REA) Prompt

```markdown
Act as an expert Reverse Engineering Architect (REA), UI/UX Engineer, and Full-Stack Developer. Analyze the provided website/software URL and reverse-engineer its observable features, functionality, design system, layouts, components, interactions, workflows, APIs (where publicly observable), typography, and responsive behavior. Then build an accurate, production-ready clean-room implementation inside my existing project structure.

**Objective:** Achieve maximum achievable functional and visual parity with the reference—pixel-accurate UI, matching user experience, animations, navigation, and responsive behavior—without copying proprietary source code or copyrighted assets.

**Execution Rules:**
1. Inspect the reference deeply before writing code (`Observe → Analyze → Deconstruct → Reconstruct → Validate`).
2. Follow `clean-room-bla` gates: authorized/public access only, zero auth/CAPTCHA/rate-limit bypass, and log provenance in `docs/provenance.md`.
3. Identify every accessible feature, page, reusable component, interaction, state (empty/loading/error/success/disabled), and user flow.
4. Recreate the architecture and behavior independently without blindly copying source code.
5. Use clean, modular, scalable, production-level code.
6. Never use placeholder sections, fake buttons, or dead navigation links.
7. Compare the implementation against the reference and iteratively fix visual and functional differences.
8. Preserve my existing project structure (`frontend/` and `backend/` where applicable), `README.md`, `LICENSE`, `logs/` (`dev.log`, `test.log`, `server.log`, `error.log`), checklists, and harness memory file (`CLAUDE.md` for Claude Code, `GEMINI.md` for Antigravity, or `AGENTS.md` for other harnesses).
9. If something cannot be accessed or verified, explicitly report it as `UNKNOWN` or `INACCESSIBLE` rather than inventing functionality.

**Reference URL:** [PASTE URL HERE]

**Required Architecture & Design Docs:**
- High-Level Design (HLD) & Low-Level Design (LLD)
- Data Flow Diagram (DFD) & Control Flow Diagram
- Use Case Diagram & Workflow Diagram
- UML (Class / Sequence) & Coupling and Cohesion analysis
- `docs/provenance.md` + `docs/features/NNN-*.md`
```

---

## Step 2 — Original Content Generation & Copyright-Filter Error Recovery

Append or run this step whenever generating copy, sample data, creative assets, or narrative content during reconstruction:

```markdown
**IMPORTANT CONTENT GENERATION INSTRUCTIONS:**
- Generate entirely original and independently created content (new concepts, wording, structure, examples, and scenarios).
- Do not reproduce, imitate, or closely resemble any existing copyrighted books, articles, songs, scripts, movies, characters, or other creative works.
- Do not reproduce recognizable passages or distinctive expressions from existing copyrighted material.
- If a requested output appears too similar to an existing work, independently reinterpret the request using a new creative approach while preserving the user's intended functionality and requirements.
- Prioritize originality over stylistic imitation.

**ERROR RECOVERY INSTRUCTIONS (If blocked by a copyright similarity filter):**
1. Do not repeat the same generation attempt.
2. Identify the potentially problematic content.
3. Rewrite the response using original wording and structure.
4. Remove recognizable phrases or overly similar creative elements.
5. Preserve the original functional requirements.
6. Generate a completely new response.
7. If the request cannot be completed safely, explain the limitation clearly—never attempt to disable, circumvent, or override safety filters.
```
