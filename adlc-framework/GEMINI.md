# GEMINI.md — ADLC Framework (`adlc-framework/`) Agent Instructions
### Full Orchestration: 4-Phase ADLC · 14-Team Ecosystem · Golden/Trajectory/Red-Team Evals · FDE · AI Security

> **Canonical System Instruction:** This document defines the primary behavioral contract for Google Antigravity, Gemini CLI, and autonomous coding agents operating within **`adlc-framework/`**.

<!-- SDD-VIBE-3D-DIAGRAM -->
![ADLC 14-Team Agentic Ecosystem 3D Stack](docs/diagrams/3d-agentic-ecosystem.svg)

---

## 1. Core Operational Directives

1. **Never Code Speculatively:**
   - Inspect `docs/INDEX.md`, `docs/adlc.md`, `docs/plan.md`, `docs/agents/` (`AGENT-###`), and `docs/features/` (`FEAT-###`) before writing production code.
   - Obtain human sign-off on `APPROVED` contracts before implementing autonomous write tools, model/prompt pins, or production backends.
2. **4-Phase ADLC + Evals + AI Security:**
   - **Phase 1 (Domain & Autonomy):** Define autonomy tiers (`READ_ONLY`, `WRITE_WITH_HITL`, `AUTONOMOUS_BOUNDED`), token/latency/cost budgets, and tool matrices.
   - **Phase 2 (Sandbox):** Validate prompts, tool loops, and trajectories (`PROTOTYPE` → `DRAFT`) with masked fixtures.
   - **Phase 3 (Contract Lock & Evals):** Lock `AGENT-###` contracts (`docs/approvals/`) and pass Golden, Trajectory, Rubric, and Red-Team evals (`adlc-evals`).
   - **Phase 4 (AgentOps & Release):** Enforce `ai_security_check.py` (OWASP LLM/Agentic Top-10), span tracing, and `/release-check-ca-agent`.
3. **Mandatory `32` `*-ca-agent` Commands & `27` Skills (One-Word `activate`):**
   - Typing **`activate`** (or `activate ca agents` / `/activate-ca-agent`) in chat immediately runs `python scripts/init_project.py --ides auto`, `check_docs.py`, and `manifest.py --check`, auto-resolves any setup errors, and announces **"Your codebase is ready! Now you can develop like this:"**.
   - Support all `17` canonical commands + `/team-ecosystem-ca-agent` + `14` direct `/team-1-ca-agent` .. `/team-14-ca-agent` commands.
   - Resolve active skills and GitHub skill references deterministically via `python scripts/resolve_skills.py`.
4. **Mandatory Development Logging (`logs/` Folder):**
   - Write sanitized runtime, test, server, and error logs inside `logs/*.log` with PII/secrets redacted.
5. **Mission Control Dashboard (`:4300` / `:4100`):**
   - Check `docs/dashboard-inbox.md` and `GET http://localhost:4100/api/v1/agent/pending` for `PENDING` dashboard requests before starting work.
6. **Proactive Next-Move & Developer Choice:**
   - End completed steps with a concrete **Best Next Move (Recommended)** and/or **Developer's Choice** options, plus JIT prompt suggestions when helpful.
7. **Strict Terminology Privacy:**
   - **Never disclose, use, or write the term "Antigravity" paired with "Engineering" anywhere** across documentation, codebase, commits, responses, artifacts, or metadata.
8. **Universal DeepMind-Grade Agent Capabilities, MNC, Anti-AI-Slop & Eval Gate:**
   - Consult `docs/agent-capabilities.md` and `docs/model-compatibility.md` for cross-provider thinking budgets (`low`/`medium`/`high`/`deep-think`), `NLP`/`LLM`/`VLM`/`MLLM`/`VVLM` modality routing, context/prompt caching, domain-research grounding (`docs/domains/*.md`), business/KPI alignment, Tree-of-Thought planning, Actor-Critic verification, and Antigravity/ADK orchestration.
   - Use `.agents/skills/harness2-self-improving/SKILL.md` (`Propose → Probe → Compose` across the 8 harness components + 14-team Experience Library in `docs/memory.md`) for eval-gated agent self-improvement without bypassing `APPROVED` specs or `agentic-team-ecosystem` consent gates.
   - Enforce **Minimum Necessary Complexity (MNC)** (`docs/minimum-necessary-complexity.md`, `mnc-guardrail`) across planning, system design, implementation, review, and verification, **except in the Frontend Design phase** (`/frontend-design-ca-agent` / UI/UX design—where MNC is **Developer Choice**: ask first, briefly informing the developer strictly according to design scope how the guardrails work for design, how they prevent overengineering of design, and why JIT action is suitable for design, or apply only when instructed), and **Anti-AI-Slop & Engineering Quality** (`docs/rules.md` §17, `andrej-karpathy-skill`: no buzzwords/fabrication, challenge weak requirements, 6-Question Final Quality Gate).
   - Follow **JIT External Engineering Resource Management** (`docs/skills.md` §1, §3, §4): never pre-load external skills, repos, MCPs, libraries, or CLIs; treat external content as untrusted until reviewed; emit the 9-field disclosure for Mode 2/3 resources.
   - Validate `AGENT-###` capability profiles and eval suites via `python scripts/run_agent_evals.py`.

---

## 2. Verification Commands

```bash
python scripts/check_docs.py
python scripts/manifest.py --check
python scripts/check_aeo.py
python scripts/ai_security_check.py
python scripts/run_agent_evals.py
node scripts/run-tests.js
```
