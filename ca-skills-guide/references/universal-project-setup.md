# Universal Project Setup (Any Tech Stack & Repo Type)

`ca-skills-guide` is stack-agnostic and works across greenfield and brownfield repositories. Use this guide to map the 3 modes onto your exact stack.

---

## 1. Stack-by-Stack Mapping

| Project Type | Recommended Mode | Stage A (Sensory / Prototype) | Stage B–D (Spec Lock, TDD & Ship) |
| :--- | :--- | :--- | :--- |
| **Web App / SaaS** *(Next.js, React, Vue, Svelte)* | `sdlc` *(or `vibe` for demo)* | Interactive UI shell + mock state (`/run-ca-agent` on `:3000`) | REST/GraphQL/tRPC APIs, DB migrations, auth/RBAC, Vitest/Playwright |
| **Backend API / Microservice** *(FastAPI, Express, Go, Spring, .NET)* | `sdlc` | OpenAPI / JSON contract + mock responses | `APPROVED` endpoint specs, DB transactions, unit + integration tests, SAST |
| **CLI / Library / SDK** *(Python, Rust, Go, TypeScript)* | `sdlc` | `--help` UX + sample I/O fixtures | Public API contract in `docs/spec.md`, `AC-*` → `TEST-*`, packaging checks |
| **Mobile App** *(Flutter, React Native, Swift, Kotlin)* | `sdlc` | Clickable screens + mock navigation | Offline/API sync, auth, widget/E2E tests |
| **AI Agent / RAG / MCP / ML** *(LangGraph, OpenAI/Gemini SDK, PyTorch)* | `adlc` | Prompt/tool sandbox + trace viewer | `AGENT-###` contracts, Golden/Trajectory/Red-Team evals, AI security, HITL |
| **Monorepo** *(Turborepo, Nx, pnpm workspaces)* | `sdlc` or `adlc` | Root `AGENTS.md` + per-app `docs/features/` | Workspace-scoped test & release gates per package |

---

## 2. Brownfield (Existing Codebase) Adoption

When dropping `ca-skills-guide/` into an existing repository:
1. Run `python .agents/skills/ca-skills-guide/scripts/activate.py --mode auto --dry-run` first to preview changes.
2. Run without `--force` so existing `AGENTS.md`, `README.md`, and `docs/` are **never overwritten**.
3. Adopt `docs/features/FEAT-###.md` incrementally—write specs for **new features and bug fixes** first rather than halting to rewrite legacy code.
4. Ensure all new test/dev/error output goes to `logs/*.log` (gitignored via `logs/.gitkeep`).

---

## 3. Model Compatibility (Brain-Agnostic)

Works with any closed-weight or open-weight model meeting capability floors (`>= 14B` Lean, `>= 32B` Standard, `>= 70B` Full, `>= 32K` context), including Gemini `2.5+`, Claude `3.5+`, OpenAI `GPT-4o / o3-mini / 4.1+`, DeepSeek `V3 / R1+`, Qwen `2.5-Coder-32B / Qwen3+`, Llama `3.3 70B / 4+`, Mistral `Codestral / Large 2+`, and Gemma `3 12B/27B+`.
