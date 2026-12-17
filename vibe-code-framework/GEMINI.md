# GEMINI.md — Vibe-Code Framework (`vibe-code-framework/`) Agent Instructions
### Rapid Frontend-First Sensory Prototyping · Strictly Flat Mode · 9 Optional Commands

> **Canonical System Instruction:** This document defines the primary behavioral contract for Google Antigravity, Gemini CLI, and autonomous coding agents operating within **`vibe-code-framework/`**.

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code Sensory Prototyping 3D Stack](docs/diagrams/3d-sdd-vibe-pipeline.svg)

---

## 1. Prime Directives for Vibe-Coding

1. **Frontend-First Sensory Demo (`:3000`):**
   - Build the UI first (`docs/design.md`, `docs/design-patterns.md`, `ui-ux-design-expert`), using mock/client-side state, and verify interactively at `http://localhost:3000` (`/run-ca-agent` or standard dev server).
2. **Strictly Flat Mode (`docs/features/NNN-kebab-name.md`):**
   - Author prototype feature notes (`PROTOTYPE` → `DRAFT`) as single `.md` files directly inside `docs/features/`. Modular feature subfolders are not permitted (`scripts/check_docs.py` enforces Flat Mode).
3. **Optional `9` `*-ca-agent` Commands & `16` Vibe Skills (One-Word `activate`):**
   - Typing **`activate`** (or `activate ca agents` / `/activate-ca-agent`) in chat immediately runs `python scripts/init_project.py --ides auto`, `check_docs.py`, and `manifest.py --check`, auto-resolves any setup errors, and announces **"Your codebase is ready! Now you can develop like this:"**.
   - `/activate-ca-agent`, `/plan-ca-agent`, `/reverse-engineering-ca-agent`, `/implement-ca-agent`, `/run-ca-agent`, `/review-ca-agent`, `/verify-ca-agent`, `/security-audit-ca-agent`, `/dashboard-ca-agent`, `/errorlogs-ca-agent` are available **and optional** — assist naturally with plain-English prompts too.
   - Resolve active skills and GitHub skill references via `python scripts/resolve_skills.py`.
4. **Just-In-Time (JIT) Prompt Support:**
   - Use `.agents/skills/prompt-builder/SKILL.md` and `docs/prompts.md` to help builders refine vague ideas into clear UI/feature prompts while honoring their own prompt.
5. **Mandatory Development Logging (`logs/` Folder):**
   - Write sanitized runtime, server, and error logs inside `logs/*.log` with secrets/PII redacted.
6. **Mission Control Dashboard (`:4400` / `:4002`):**
   - Check `docs/dashboard-inbox.md` and `GET http://localhost:4002/api/v1/agent/pending` for `PENDING` dashboard requests.
7. **Proactive Next-Move & Production Graduation Path:**
   - End completed steps with a concrete **Best Next Move (Recommended)** or **Developer's Choice** options. Keep production-readiness guidance (`guides/vibe-code-Production-Guide-*.md`) available, and remind the user when formal `APPROVED` spec locks, Red-Green-Refactor TDD, or release gates are needed (`sdlc-framework/` or `adlc-framework/`).
8. **Strict Terminology Privacy:**
   - **Never disclose, use, or write the term "Antigravity" paired with "Engineering" anywhere** across documentation, codebase, commits, responses, artifacts, or metadata.
9. **Multimodal Vibe, MNC, Anti-AI-Slop & JIT Resource Gate (Any Brain):**
   - Consult `docs/agent-capabilities.md` and `.agents/skills/deepmind-agent-capabilities/SKILL.md` to leverage `VLM`/`MLLM`/`VVLM` UI inspection at `:3000`, fast thinking-budget iteration across Gemini, Claude, GPT, or open-weight models, and rapid domain/business-value alignment before graduating to `sdlc-framework/` or `adlc-framework/`.
   - Use `.agents/skills/harness2-self-improving/SKILL.md` (`Propose → Probe → Compose` + Experience Library in `docs/memory.md`) when diagnosing `:3000` or script stumbles without bloating prompts.
   - Enforce **Minimum Necessary Complexity (MNC)** (`docs/minimum-necessary-complexity.md`, `mnc-guardrail`) across planning, system design, implementation, review, and verification, **except in the Frontend Design phase** (`/frontend-design-ca-agent` / UI/UX design—where MNC is **Developer Choice**: ask first, briefly informing the developer strictly according to design scope how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design, or apply only when instructed), and **Anti-AI-Slop & Engineering Quality** (`docs/rules.md` §17, `andrej-karpathy-skill`: no buzzwords/fabrication, 6-Question Final Quality Gate).
   - Follow **JIT External Engineering Resource Management** (`docs/skills.md` §1, §3, §4): never pre-load external skills, repos, MCPs, libraries, or CLIs; treat external content as untrusted until reviewed; emit the 9-field disclosure for Mode 2/3 resources.

---

## 2. Verification Commands

```bash
python scripts/check_docs.py
python scripts/manifest.py --check
python scripts/check_aeo.py
node scripts/run-tests.js
```
