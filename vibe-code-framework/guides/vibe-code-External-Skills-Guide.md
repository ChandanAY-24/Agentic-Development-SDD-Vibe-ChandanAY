# Vibe-Code External Skills Reference & Phase Guide
### Complete Parameter Matrix, Rank #1 Critical Selection, Multi-Use Tiers & SDLC Phase Mapping

<!-- SDD-VIBE-3D-DIAGRAM -->
![Vibe-Code 1-in-2 Single Workflow 3D Stack](../docs/diagrams/3d-sdd-vibe-pipeline.svg)

<div align="center">

[![Policy](https://img.shields.io/badge/Policy-Developer's_Choice_(Opt--In)-blue?style=for-the-badge)](../docs/skills.md)
[![Selection](https://img.shields.io/badge/Default_Criteria-Rank_%231_Only-indigo?style=for-the-badge)](.)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE.md)

**Engineering Lead:** Chandan Adhikary · **Release:** Vibe-Code 2.0.0 Universal  
**Canonical Registry:** [docs/skills.md](../docs/skills.md) · **Policy:** [docs/skills.md](../docs/skills.md)

</div>

---

## 1. Selection Criteria & Developer-Suggestion Protocol

All external skills in Vibe-Code are **100% optional (Developer's Choice)**—never pre-bundled, never loaded randomly, and never installed from unverified forks. Every external skill is evaluated across **all 6 operational parameters** before an agent uses or suggests it:

| Parameter | How It Works in Vibe-Code | Critical Rule |
| :--- | :--- | :--- |
| **1. Rank (`#1` Critical)** | Ordered within each sub-category by **Trust Tier → Cross-Harness Portability → Token Efficiency**. | **Always pick Rank `#1` by default.** Only fall back to `#2`/`#3` if `#1` lacks a required capability. Never load two overlapping skills in the same sub-category. |
| **2. Trust Tier** | `Tier 1` (Official vendor org), `Tier 2` (Established OSS), `Tier 3` (Community), `Reference` (Read-only). | **Tier 3** skills require the **5-Point Security Vetting Checklist** + sandbox dry-run before use. |
| **3. Multiple-Times Use** | `Every-Project Core` (reused across multiple projects & steps), `Phase-Gate` (at specific gates), `Domain-Intuition` (only when domain demands it). | Prioritize **Every-Project Core** skills for repeatable ROI; keep `Domain-Intuition` skills dormant until needed. |
| **4. Developer's Choice** | External skills are never forced or hardcoded into `.agents/`. | Core `.agents/skills/` + `*-ca-agent` commands always run first; external skills are strictly opt-in. |
| **5. Suggest to Developer/User** | **Mode 1:** Auto-Active (stack-native). **Mode 2:** Suggest **at most 1 Rank `#1`** skill at a matching gate and wait for `"yes"`. **Mode 3:** **Never auto-suggest**; developer-instructed only. | Always emit the **Transparent Skill Disclosure** before enabling:<br>`Skill: <name> \| Ecosystem: <Core/Antigravity/Vercel/Claude/GitHub> \| Why Now: <phase & feature> \| Mode: <Mode 1 / Mode 2 (awaiting "yes") / Mode 3>` |
| **6. SDLC Phase / Gate** | Maps each skill to its matching SDLC phase (`Phase 0–4`). | Only activate or suggest external skills at their designated SDLC gate. |

### 5-Point Security Vetting Checklist (Before Installing Any External Skill)
1. **Verified Source:** Confirm official GitHub org / npm / vendor publisher (never unverified forks).
2. **Script & Prompt Inspection:** Read `SKILL.md`, `scripts/`, and hooks before execution.
3. **Least-Privilege Scope:** Run in sandboxed / least-privilege mode; never expose production secrets.
4. **No Spec Override:** External skills **MUST NOT** modify `PROTOTYPE` / `DRAFT` feature notes or `docs/decision-log.md`.
5. **Clean Removal:** Revoke any granted tokens and clear cached data if uninstalled.

---

## 2. Rank #1 Critical Skills & Multi-Use Quick Table

Use this quick-reference table to see every **Rank `#1`** default external skill, its **Tag** (`Skill`, `Plugin`, `MCP`), **GitHub Stars** *(late-2026 snapshot)*, whether it qualifies for **Multiple-Times Use**, how it is **suggested to the developer/user**, and which **SDLC Phase / Gate** it maps to:

| Category | Rank | Tag | Rank #1 Skill (Source) | GitHub Stars | Trust Tier | Multiple-Times Use | Developer's Choice & Suggest Policy | SDLC Phase / Gate | Primary Working Role |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **A. Baseline Workflow** | **#1** | `Skill` | `anthropics/skills` | ~201.8k | Tier 1 | **Yes** (`Every-Project Core`) | **Mode 1/2** — Auto-active baseline or suggest at Step 0 | **Phase 0–1 (Plan & Arch)** | Official cross-IDE baseline skill patterns |
| **A. Grilling & Scoping** | **#1** | `Skill` | `grill-me` | Community | Tier 3 | Gate-based (`Phase-Gate`) | **Mode 2** — Suggest 1 at Step 1 if deep grilling needed | **Phase 0–1 (Plan & Arch)** | Relentless requirement & design-decision grilling |
| **A. Claude Code Setup** | **#1** | `Plugin` | `claude-code-setup` (`anthropics/claude-plugins-official`) | Official Dir | Tier 1 | Gate-based (`Phase-Gate`) | **Mode 2** — Suggest at Step 0 for Claude Code setups | **Phase 0–1 (Plan & Arch)** | Analyzes codebase to recommend hooks, skills & MCPs |
| **A. Skill Discovery** | **#1** | `CLI / Skill` | `vercel-labs/skills` (`skills.sh`) / `find-skill` | ~40.6k | Tier 1/3 | Gate-based (`Phase-Gate`) | **Mode 2** — Suggest at Step 2 when specialized skill needed | **Phase 0–1 (Plan & Arch)** | Discovers & installs Agent Skills (`npx skills add`) |
| **A. Visual Plan Review** | **#1** | `Plugin / Skill` | `plannotator` (`backnotprop/plannotator`) | ~14.1k–15.4k | Tier 2 | **Yes** (Steps 2 & 6) | **Mode 2** — Suggest at Step 2 & Step 6 review gates | **Phase 0–1 (Plan & Arch)** | Local-first visual plan, spec & diff annotation UI |
| **A. Architecture Diagrams** | **#1** | `Skill` | `diagram-design` (`cathrynlavery/diagram-design`) | ~73.7k | Tier 3 | **Yes** (Steps 2 & 7) | **Mode 2** — Suggest when editorial HTML+SVG diagrams needed | **Phase 4 (Audit & Ship)** | 52+ editorial HTML+SVG diagrams (HLD/LLD/ER/UML) |
| **A. Agent Control Plane** | **#1** | `Platform / Plugin` | `paperclip` (`paperclipai/paperclip`) | ~117.6k | Tier 2 | Domain (`Domain-Intuition`) | **Mode 3** — Developer-instructed multi-agent org/budget plane | **Phase 0–1 (Plan & Arch)** | Virtual org charts, BYOA adapters, token budgets & approvals |
| **B. Persistent Memory** | **#1** | `Plugin / MCP` | `claude-mem` *(Cross-Harness)* | ~120k | Tier 3 | **Yes** (`Every-Project Core`) | **Mode 2** — Suggest on large multi-session repos | **Phase 0–1 (Plan & Arch)** | Persistent cross-session memory paired with `docs/memory.md` |
| **B. Code Intelligence** | **#1** | `MCP` | `serena` (`oraios/serena`) | ~31.8k | Tier 2 | **Yes** (`Every-Project Core`) | **Mode 2** — Suggest on large multi-module codebases | **Phase 3 (Spec & TDD)** | Semantic symbol-level code retrieval & editing |
| **B. Live Library Docs** | **#1** | `MCP` | `Context7` (`upstash/context7`) | ~65.6k | Tier 1 | **Yes** (`Every-Project Core`) | **Mode 2** — Suggest for live version-specific API/SDK docs | **Phase 3 (Spec & TDD)** | Live library doc lookup (`resolve-library-id`, `query-docs`) |
| **B. Reverse Engineering** | **#1** | `Skill` | `REA` *(Reverse Engineering Anything)* | Community | Tier 3 | Domain (`Domain-Intuition`) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Reverse-engineers legacy apps, APIs, or binaries |
| **B. AI Agent Pipelines** | **#1** | `Platform / Skill` | `dify` / `openhands` | ~162k / ~94.5k | Tier 2 | Domain (`Domain-Intuition`) | **Mode 2/3** — Suggest only on AI/LLM agent builds | **Phase 3 (Spec & TDD)** | Builds LLM agent pipelines & autonomous workflows |
| **C. Web / React Craft** | **#1** | `Skill` | `vercel-labs/agent-skills` | ~35.1k | Tier 1 | **Yes** (`Every-Project Core`) | **Mode 1/2** — Auto-active on React/Next.js/Vercel stacks | **Phase 2 (Sensory Demo)** | Official React/Next.js performance & UI best practices |
| **C. UI Component Kit** | **#1** | `MCP / Skill` | `21st` MCP (`21st-dev/magic-mcp`) / `mantine` | ~6.6k / ~32k | Tier 2/3 | Domain (`Domain-Intuition`) | **Mode 2** — Suggest at Step 3 if UI kit accelerates demo | **Phase 2 (Sensory Demo)** | Unified 21st MCP UI blocks (`@21st-dev/magic`) or `mantine` suite |
| **C. Motion & Spring UI** | **#1** | `Skill / Lib` | `motion-dev` / `motion-primitives` | ~6.9k+ | Tier 2 | Domain (`Domain-Intuition`) | **Mode 3** — Developer-instructed for micro-interactions | **Phase 2 (Sensory Demo)** | Spring physics (`motion`) & accessible Tailwind motion |
| **C. Color & Typography** | **#1** | `Skill / Web` | `Realtime-color` (`juxtopposed/realtimecolors`) | ~930 | Tier 2 | Gate-based (`Phase-Gate`) | **Mode 2** — Suggest at Step 3 visual token setup | **Phase 2 (Sensory Demo)** | Live palette/typography preview & CSS/Tailwind token export |
| **C. Data Visualization** | **#1** | `Lib / Skill` | `recharts` (`recharts/recharts`) | ~28k | Tier 2 | Domain (`Domain-Intuition`) | **Mode 2** — Suggest when building analytics/BI dashboards | **Phase 2 (Sensory Demo)** | Responsive React charts for SaaS, ML & BI metrics |
| **C. 3D Hero Scenes** | **#1** | `Lib / Skill` | `react-spline` (`splinetool/react-spline`) | ~1.4k | Tier 3 | Domain (`Domain-Intuition`) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Interactive 3D hero scenes (only when 3D adds value) |
| **D. E2E Browser Testing** | **#1** | `Skill / MCP` | `playwright` (`microsoft/playwright`) | ~101k | Tier 1 | **Yes** (`Every-Project Core`) | **Mode 2** — Suggest at Step 5–6 for E2E verification | **Phase 4 (Audit & Ship)** | Deterministic E2E, cross-browser & visual regression tests |
| **E. Secret Leak Scan** | **#1** | `CLI / Skill` | `gitleaks` (`gitleaks/gitleaks`) | ~31k–31.4k | Tier 1 | **Yes** (`Every-Project Core`) | **Mode 2** — Suggest at pre-commit & Step 6 security gate | **Phase 4 (Audit & Ship)** | Fast pre-commit & repo-wide secret leak detection |
| **E. SAST Security Scan** | **#1** | `CLI / Skill` | `semgrep` (`semgrep/semgrep`) | ~18k | Tier 1 | Gate-based (`Phase-Gate`) | **Mode 2** — Suggest at Step 6 (`/security-audit-ca-agent`) | **Phase 4 (Audit & Ship)** | OWASP Top 10 & injection static analysis (SAST) |
| **F. Pitch & Arch Decks** | **#1** | `Skill` | `ppt-master` | Community | Tier 3 | Gate-based (`Phase-Gate`) | **Mode 2** — Suggest at Step 7 for executive/client decks | **Phase 4 (Audit & Ship)** | Client pitch decks, architecture slides & executive PPTs |
| **F. Technical SEO / GEO / AIO / SXO** | **#1** | `Skill` | `claude-seo` | Community | Tier 3 | Domain (`Domain-Intuition`) | **Mode 3** — Developer-instructed for SaaS/E-commerce GTM | **Phase 0–1 (Plan & Arch)** | Technical SEO, AEO, GEO, AIO & SXO (`llms.txt`) audits |
| **F. WhatsApp Gateway** | **#1** | `MCP / Tool` | `OpenWA` (`rmyndharis/OpenWA` / `open-wa`) | ~14.3k | Tier 2/3 | Domain (`Domain-Intuition`) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 3 (Spec & TDD)** | Self-hosted WhatsApp REST/webhook gateway (human-approved sends) |

---

## 3. Master External Skills Catalog (All Parameters Viewed)

### Category A — Discovery, Grilling, Planning & Meta-Workflow

| Sub-Category | Rank | Tag | External Skill (Source) | GitHub Stars | Trust Tier | Multiple-Times Use | Developer's Choice & Suggest Policy | SDLC Phase / Gate | Brief Working Details |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Baseline Workflow** | **#1** | `Skill` | `anthropics/skills` *(Official)* | ~201.8k | Tier 1 | **Every-Project Core** (Multi-use) | **Mode 1 / 2** — Auto-active baseline or suggest at Step 0 | **Phase 3 (Spec & TDD)** | Provides portable baseline skill patterns across Claude, Codex, Antigravity, and Cursor. |
| **Baseline Workflow** | **#2** | `Skill` | `superpowers` (`obra/superpowers`) | ~328k | Tier 2 | **Every-Project Core** (Multi-use) | **Mode 2** — Fallback only if `#1` lacks structured TDD flow | **Phase 4 (Audit & Ship)** | Enforces structured brainstorming, planning, and TDD discipline. |
| **Baseline Workflow** | **#3** | `Skill` | `andrej-karpathy` skill | Community | Tier 2 | `Domain-Intuition` | **Mode 3** — Developer-instructed only | **Phase 4 (Audit & Ship)** | Applies minimal-complexity coding and strict verification discipline. |
| **Grilling & Scoping** | **#1** | `Skill` | `grill-me` | Community | Tier 3 | `Phase-Gate` (Step 1) | **Mode 2** — Suggest 1 at Step 1 (`/plan-ca-agent`) | **Phase 0–1 (Plan & Arch)** | Relentlessly grills requirements and design decisions before any code is written. |
| **Grilling & Scoping** | **#2** | `Skill` | `ai-weekend-build` / `gstack` (`garrytan/gstack`) | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — Fallback for rapid founder-mode sprints (Never mix with `get-shit-done`, `BMAD-METHOD`, `agency-agents`) | **Phase 4 (Audit & Ship)** | Rapid MVP scoping, `/office-hours`, `/review`, `/qa`, and time-boxed founder sprints. |
| **Composable Engineering** | **#2** | `Skill` | `mattpocock/skills` | Community | Tier 2 | `Phase-Gate` (Steps 1–5) | **Mode 2** — Suggest when lightweight composable skills fit | **Phase 4 (Audit & Ship)** | Lightweight composable `/grill-me`, `/to-spec`, `/to-tickets`, and `/tdd` skills. |
| **Agency Persona Suite** | **#3** | `Skill / Bundle` | `agency-agents` (`msitarzewski/agency-agents`) | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Role-based AI agency personas with specialized deliverables (never mix with `BMAD-METHOD`, `gstack`, `get-shit-done`). |
| **Context-Isolated SDD** | **#3** | `Skill / Meta` | `get-shit-done` (`gsd-build/get-shit-done`) | Community | Tier 2/3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 3 (Spec & TDD)** | Fresh-context sub-agent execution to prevent context rot (never mix with `BMAD-METHOD`, `gstack`, `agency-agents`). |
| **Agile AI Workflow** | **#3** | `Skill / Meta` | `BMAD-METHOD` (`bmad-code-org/BMAD-METHOD`, `bmad-labs/skills`) | Community | Tier 2 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 4 (Audit & Ship)** | Structured agile ideation-to-testing orchestrator & domain modules (never mix with `get-shit-done`, `gstack`, `agency-agents`). |
| **Multi-Agent Workspace** | **#2** | `Platform / Skill` | `multica` (`multica-ai/multica`, `multica-cli`) | Community | Tier 2 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Self-hostable shared human+agent task board & `SKILL.md` workspace (never mix with `paperclip`). |
| **Multi-Repo Skill Sync** | **#3** | `CLI / Skill` | `equipe` (`equipez/agent_skills_z`) | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Syncs shared agent instructions and skills across multi-repo workspaces. |
| **Skill Discovery** | **#1** | `CLI / Skill` | `vercel-labs/skills` (`skills.sh`) / `find-skill` | ~40.6k | Tier 1/3 | `Phase-Gate` (Step 2) | **Mode 2** — Suggest at Step 2 when niche capability needed | **Phase 0–1 (Plan & Arch)** | Open Agent Skills standard (`SKILL.md`) & CLI (`npx skills add` / `npx skills find`). |
| **Claude Code Setup** | **#1** | `Plugin` | `claude-code-setup` (`anthropics/claude-plugins-official`) | Official Dir | Tier 1 | `Phase-Gate` (Step 0) | **Mode 2** — Suggest at Step 0 for Claude Code setups | **Phase 0–1 (Plan & Arch)** | Analyzes codebases to recommend tailored Claude Code hooks, skills, and MCP servers. |
| **Skill Discovery** | **#2** | `Skill` | `awesome-skills` / `skillopt` | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — Fallback for skill discovery & token audit | **Phase 0–1 (Plan & Arch)** | Curates external skills and audits prompt/token efficiency. |
| **Visual Plan Review** | **#1** | `Plugin / Skill` | `plannotator` (`backnotprop/plannotator`) | ~14.1k–15.4k | Tier 2 | `Phase-Gate` (Steps 2 & 6) | **Mode 2** — Suggest at Step 2 plan & Step 6 review gates | **Phase 4 (Audit & Ship)** | Local-first visual plan, spec, and diff annotation UI with structured feedback loops. |
| **Adversarial Spec Review** | **#2** | `Plugin / Skill` | `elephant-goldfish-model` (`google/elephant-goldfish-model`) | ~10.7k–23.5k | Tier 1 | `Phase-Gate` (Step 2) | **Mode 2** — Suggest at Step 2 for adversarial spec audit | **Phase 4 (Audit & Ship)** | Long-horizon `Elephant` spec drafter + zero-context `Goldfish` adversarial reviewer to prevent context-rot. |
| **Architecture Diagrams** | **#1** | `Skill` | `diagram-design` (`cathrynlavery/diagram-design`) | ~73.7k | Tier 3 | `Phase-Gate` (Steps 2 & 7) | **Mode 2** — Suggest when editorial HTML+SVG visuals needed | **Phase 4 (Audit & Ship)** | Generates 52+ zero-dependency editorial HTML+SVG diagrams (HLD/LLD/DFD/UML/ER/Sankey). |
| **Verification Ledger** | **#2** | `Skill / CLI` | `100x-engineer-skill` (`DeadInternetStudios/100x-engineer-skill`) | ~400–1.5k+ | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 4 (Audit & Ship)** | Enforces formal state/invariant mapping (`verify/ledger.tsv`) and multi-model review rounds. |
| **Agent Control Plane** | **#1** | `Platform / Plugin` | `paperclip` (`paperclipai/paperclip`) | ~117.6k | Tier 2 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Open-source multi-agent control plane (org charts, BYOA adapters, token budgets, heartbeats, approvals). |
| **Meta-Orchestration** | **#3** | `Skill / Plugin` | `ponytail` / `i-have-adhd` / `bla` / `hallmark` / `godmod` / `openclaw` / `ruflo` / `claude-octopus` | Multi-repo | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Specialized meta-workflow helpers; must adapt to `.agents/` contracts and `clean-room-bla` gates. |

---

### Category B — Cross-Harness Memory, Code Intelligence & Reverse Engineering

| Sub-Category | Rank | Tag | External Skill (Source) | GitHub Stars | Trust Tier | Multiple-Times Use | Developer's Choice & Suggest Policy | SDLC Phase / Gate | Brief Working Details |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Persistent Memory** | **#1** | `Plugin / MCP` | `claude-mem` (`thedotmack/claude-mem`) | ~120k | Tier 3 | **Every-Project Core** (Multi-use) | **Mode 2** — Suggest on large multi-session repositories | **Phase 3 (Spec & TDD)** | Persists session memory across harnesses when paired with `docs/memory.md` and `logs/`. |
| **Code Intelligence** | **#1** | `MCP` | `serena` (`oraios/serena`) | ~31.8k | Tier 2 | **Every-Project Core** (Multi-use) | **Mode 2** — Suggest on large multi-module codebases | **Phase 3 (Spec & TDD)** | Performs semantic, symbol-level code retrieval and precise refactoring edits. |
| **Live Library Docs** | **#1** | `MCP` | `Context7` (`upstash/context7`) | ~65.6k | Tier 1 | **Every-Project Core** (Multi-use) | **Mode 2** — Suggest for live version-specific API/SDK docs | **Phase 3 (Spec & TDD)** | Fetches real-time, version-specific library docs & examples (`resolve-library-id`, `query-docs`). |
| **Code Intelligence** | **#2** | `Skill / MCP` | `graphify` | Community | Tier 2 | `Domain-Intuition` | **Mode 2/3** — Fallback for visual dependency graphs | **Phase 0–1 (Plan & Arch)** | Builds knowledge and dependency graphs for architectural mapping. |
| **Reverse Engineering** | **#1** | `Skill` | `REA` *(Reverse Engineering Anything)* | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Reverse-engineers legacy codebases, undocumented APIs, or binaries into clean-room specs via `clean-room-bla` (never mix with `craft-anything`). |
| **CLI Wrapping** | **#2** | `Skill / CLI` | `cli-anything` / `EEC` | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — Developer-instructed only | **Phase 3 (Spec & TDD)** | Wraps repetitive workflows or APIs into deterministic CLI commands. |
| **AI Agent Pipelines** | **#1** | `Platform / Skill` | `dify` / `openhands` (`langgenius/dify`, `All-Hands-AI/OpenHands`) | ~162k / ~94.5k | Tier 2 | `Domain-Intuition` (Step 5) | **Mode 2** — Suggest only when building AI/LLM agent apps | **Phase 3 (Spec & TDD)** | Scaffolds and orchestrates LLM agent pipelines and autonomous workflows. |
| **General AI Agent** | **#2** | `Platform / Agent` | `OpenManus` (`FoundationAgents/OpenManus`) | ~59k+ | Tier 2 | `Domain-Intuition` (Step 5) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 3 (Spec & TDD)** | Open-source general AI agent framework for autonomous multi-step task execution & tool use. |
| **Agent Blueprints** | **#3** | `Blueprints / Repo` | `agentic-ai-starters` (`cporter202/agentic-ai-starters`) | ~300–350+ | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 3 (Spec & TDD)** | Plug-and-play starter blueprints for autonomous AI apps, API stacks, SEO/lead-gen & MCP toolchains. |
| **Agent Workspaces** | **#2** | `MCP / Skill` | `OpenBot` (`CopilotKit/OpenBot` / `nightly-labs/openbot`) | ~13.9k | Tier 2/3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 3 (Spec & TDD)** | Self-hostable MCP agent workspace (`CopilotKit`) or local-first persistent task runner (`nightly-labs`). |
| **Multi-Agent Sim** | **#3** | `Skill` | `Mirofish` | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — Developer-instructed only | **Phase 3 (Spec & TDD)** | Runs multi-agent simulation and scenario modeling for complex systems. |
| **Web/Social Research** | **#3** | `Skill / MCP` | `Agent-Reach` (`Panniantong/Agent-Reach`) | ~114.7k–115.2k | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Zero-API-key multi-platform web/social search & scrape skill + MCP (never bypass auth/CAPTCHAs). |
| **AST Code Intelligence** | **#2** | `MCP` | `treesitter-mcp` (`pwno-io/treesitter-mcp`, `wrale/mcp-server-tree-sitter`) | Community | Tier 2 | `Domain-Intuition` | **Mode 2** — Suggest if AST/call-graph needed (Never mix with `serena`) | **Phase 3 (Spec & TDD)** | Incremental Tree-sitter AST, call-graph, and symbol-definition queries via MCP. |
| **Learning Harness** | **#3** | `Harness` | `learnharness` (`amosblomqvist/learnharness`) | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Structured agent harness for learning difficult technical subjects. |
| **Repo Comprehension** | **#3** | `Skill` | `understand-anything` | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `graphify`) | **Phase 4 (Audit & Ship)** | Deep codebase exploration and architectural comprehension. |
| **Clean-Room Rebuild** | **#3** | `Skill` | `craft-anything` | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `REA`) | **Phase 3 (Spec & TDD)** | Clean-room software recreation from approved `docs/features/` + `docs/provenance.md` via `clean-room-bla`. |

> **BLA Clean-Room Gate (`clean-room-bla` + `scripts/check_bla.py`):** External feature extraction via `REA`, `craft-anything`, `bla`, `Agent-Reach`, or `obscura` MUST respect auth/CAPTCHA/`robots.txt` boundaries, verify `LICENSE-DECISION.md` compatibility with zero verbatim copying, maintain a two-stage clean-room spec barrier, and log provenance in `docs/provenance.md`.
| **Deep AI Research** | **#3** | `Skill Bundle` | `AI-Research-SKILLs` (`Orchestra-Research/AI-Research-SKILLs`) | Community | Tier 2/3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | 98+ research skills for literature surveys, hypotheses, and experiments. |
| **30-Day Social Pulse** | **#3** | `Skill` | `last30days` (`mvanhorn/last30days-skill`) | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `Agent-Reach`) | **Phase 0–1 (Plan & Arch)** | Parallel 30-day engagement-ranked research across Reddit, X, YouTube, HN, and GitHub. |
| **Career Automation** | **#3** | `Skill / Agent` | `career-ops` (`santifer/career-ops`) | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; personal opt-in | **Personal / Opt-in** | Local AI job-search scoring, tailored ATS resume, and interview prep agent. |

---

### Category C — Frontend Design, UI Kits, Motion & Data Visualization

| Sub-Category | Rank | Tag | External Skill (Source) | GitHub Stars | Trust Tier | Multiple-Times Use | Developer's Choice & Suggest Policy | SDLC Phase / Gate | Brief Working Details |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Web / React Craft** | **#1** | `Skill` | `vercel-labs/agent-skills` | ~35.1k | Tier 1 | **Every-Project Core** (Multi-use) | **Mode 1 / 2** — Auto-active on React/Next.js/Vercel stacks | **Phase 2 (Sensory Demo)** | Official React/Next.js performance, routing, and UI engineering best practices. |
| **Stitch MCP UI Skills** | **#1** | `Skill / MCP` | [`google-labs-code/stitch-skills`](https://github.com/google-labs-code/stitch-skills) | Official Google Labs | Tier 1 | `Domain-Intuition` (Step 3) | **Mode 2** — Suggest when Stitch MCP server is used for UI generation | **Phase 2 (Sensory Demo)** | Library of Agent Skills (open standard) for the Stitch MCP server; compatible with Antigravity, Gemini CLI, Claude Code, and Cursor. |
| **Web / React Craft** | **#2** | `Skill` | [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) / [`impeccable`](https://github.com/pbakaus/impeccable) | Community | Tier 2/3 | `Domain-Intuition` | **Mode 2** — Fallback when `#1` needs extra UI polish rules | **Phase 2 (Sensory Demo)** | High-craft UI/UX design system (`ui-ux-pro-max-skill`), heuristic `critique`/`audit`, and `polish` rules (`pbakaus/impeccable`). |
| **Web / React Craft** | **#3** | `Skill` | [`emilkowalski/skills`](https://github.com/emilkowalski/skills) / [`awesome-design-skills`](https://github.com/bergside/awesome-design-skills) | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — Developer-instructed for tactile micro-UX | **Phase 2 (Sensory Demo)** | Curated `DESIGN.md` patterns (`bergside/awesome-design-skills`) and tactile micro-interaction / easing craft (`emil-design-eng`, `animate`). |
| **UI De-Slop Review** | **#3** | `Skill / Plugin` | `unslop` (`heydamir/unslop`) | ~22.9k | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Redline UI & copy review scrubbing generic "AI slop" from vibecoded interfaces. |
| **UI Aesthetic Taste** | **#3** | `Skill` | `taste-skill` (`Leonxlnx/taste-skill`) | Community | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `unslop`) | **Phase 2 (Sensory Demo)** | Injects modern aesthetic taste, visual hierarchy, and anti-generic UI guardrails. |
| **Interactive Arch Diagrams** | **#2** | `Skill` | `archify` (`tt-a1i/archify`) | Community | Tier 3 | `Phase-Gate` (Steps 2 & 7) | **Mode 2** — Suggest when interactive HTML arch needed (Never mix with `diagram-design`) | **Phase 4 (Audit & Ship)** | Schema-validated interactive HTML architecture diagrams & PR walkthroughs. |
| **Programmatic Video** | **#2** | `Framework / Skill` | `hyperframes` (`heygen-com/hyperframes`) | Community | Tier 2 | `Domain-Intuition` (Step 7) | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `openmontage`) | **Phase 4 (Audit & Ship)** | Programmatic HTML/CSS-to-MP4 frame-accurate video rendering via Chrome + FFmpeg. |
| **Agentic Video Studio** | **#3** | `Platform / Skill` | `openmontage` (`OpenMontageInc/OpenMontage`) | Community | Tier 3 | `Domain-Intuition` (Step 7) | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `hyperframes` or `lemo-opuscar`) | **Phase 4 (Audit & Ship)** | Agentic video studio for scripting, stock asset retrieval, and timeline editing. |
| **Film Styles in Code** | **#3** | `Skill / Toolbox` | `lemo-opuscar` (`lemomo-ai/lemo-opuscar`) | Community | Tier 3 | `Domain-Intuition` (Steps 3 & 7) | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `hyperframes` or `openmontage`) | **Phase 4 (Audit & Ship)** | 99 film styles made entirely in code (style prompts + code-rendered demo films, no video model). |
| **Landing Page Design** | **#3** | `Skill` | `ai-design-skills` (`elayadesign/ai-design-skills`) | ~16.7k | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Structured `landing-page-design` checklist (CTA intake, section architecture, spacing, typography, a11y). |
| **UI Component Kits** | **#1** | `MCP / Skill` | `21st` MCP (`21st-dev/magic-mcp`) / `mantine` (`mantinedev/mantine`) | ~6.6k / ~32k | Tier 2/3 | `Domain-Intuition` (Step 3) | **Mode 2** — Suggest at Step 3 (`21st` MCP hero/UI, `mantine` full app) | **Phase 2 (Sensory Demo)** | Unified 21st.dev MCP (`@21st-dev/magic`) & production React/Tailwind component libraries. |
| **UI Component Kits** | **#2** | `Skill / Lib` | `glass-ui` (`AndreyBegma/glass-ui` / `alexburlis/glassyui`) | Niche OSS | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Frosted/Liquid Glass React+Tailwind primitives (never mix with flat/brutalist kits). |
| **UI Component Kits** | **#3** | `Skill / Lib` | `kokonut-ui` / `bklit-ui` | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — Developer-instructed only | **Phase 2 (Sensory Demo)** | Lightweight animated React/Tailwind UI primitives. |
| **UI Component Kits** | **#3** | `Registry / UI` | `Watermelon UI` (`ui.watermelon.sh` / `WatermelonCorp/watermelon-platform`) | ~239 *(reg: ~104)* | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Shadcn-compatible UI component registry, blocks, and templates. |
| **Motion & Physics** | **#1** | `Lib / Skill` | `motion-dev` / `motion-primitives` (`ibelick/motion-primitives`) | ~6.9k+ | Tier 2 | `Domain-Intuition` (Step 3) | **Mode 3** — Developer-instructed for motion-rich UIs | **Phase 2 (Sensory Demo)** | Spring physics, layout animations, and copy-paste accessible React micro-interactions. |
| **Motion & Physics** | **#2** | `Lib / Skill` | `anime.js` (`juliangarnier/anime`) / `reanimate` | ~75.2k | Tier 2/3 | `Domain-Intuition` | **Mode 3** — Developer-instructed for SVG/video motion | **Phase 2 (Sensory Demo)** | Timeline/SVG choreography (`anime.js`) or programmatic video (`reanimate`). |
| **Color & Typography** | **#1** | `Skill / Web` | `Realtime-color` (`juxtopposed/realtimecolors`) | ~930 | Tier 2 | `Phase-Gate` (Step 3) | **Mode 2** — Suggest at Step 3 visual token setup | **Phase 2 (Sensory Demo)** | Live palette/typography playground exporting CSS & Tailwind tokens for `docs/design.md`. |
| **Data Visualization** | **#1** | `Lib / Skill` | `recharts` (`recharts/recharts`) | ~28k | Tier 2 | `Domain-Intuition` (Steps 3 & 9) | **Mode 2** — Suggest when building analytics/BI dashboards | **Phase 2 (Sensory Demo)** | Composable React charts for SaaS analytics, ML metrics, and BI dashboards. |
| **3D Hero Scenes** | **#1** | `Lib / Skill` | `react-spline` (`splinetool/react-spline`) | ~1.4k | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Embeds interactive 3D Spline scenes (only when 3D adds clear product value). |
| **Brand & Logo SVG** | **#2** | `Skill` | `logo-design` (`kaankiziltug/logo-design-skill`) | ~7.9k | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Structured SVG logo design (1,400+ offline SVG refs, geometric construction, optical/squint/pixel tests). |
| **Pixel VFX & Sprites** | **#3** | `Skill` | `pixelfx` (`patch-gg/pixelfx`) | ~9.7k | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | Code-driven pixel-art VFX & sprite sheet generator for Godot, Unity, Phaser, and HTML5 Canvas. |
| **3D Blender Pipeline** | **#3** | `Skill / MCP` | `blender-skills` (`arjun988/blender-skills`) | Community | Tier 3 | `Domain-Intuition` (Steps 3 & 7) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 2 (Sensory Demo)** | 94 specialist Blender skills for Cursor, Claude Code, Kiro & Codex (MCP-powered pipeline from blockout to engine export). |
| **Sound Effects in Code** | **#3** | `Skill / CLI` | `earshot` (`Leonxlnx/earshot`) | Community | Tier 3 | `Domain-Intuition` (Steps 3 & 7) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 4 (Audit & Ship)** | CPU-only, open-source sound effects generator for coding agents — renders SFX in code from plain words (no audio model). |
| **SVG Backgrounds** | `Ref` | `Web Ref` | `Haikei` (`haikei.app`) | N/A (Web) | Reference | `Domain-Intuition` (Steps 3 & 7) | **Mode 2** — Reference when custom SVG waves/blobs needed | **Phase 2 (Sensory Demo)** | Generates organic SVG waves, blobs, and gradient backgrounds for web & brand pages. |
| **UI Benchmarking** | `Ref` | `Web Ref` | `Mobbin` / `Dribbble` | N/A (Web) | Reference | `Phase-Gate` (Step 3) | **Mode 2** — Read-only visual pattern research | **Phase 2 (Sensory Demo)** | Visual pattern benchmarking and layout inspiration before Step 3 UI build. |

---

### Category D — Browser Automation & Testing

| Sub-Category | Rank | Tag | External Skill (Source) | GitHub Stars | Trust Tier | Multiple-Times Use | Developer's Choice & Suggest Policy | SDLC Phase / Gate | Brief Working Details |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **E2E Browser Testing** | **#1** | `Skill / MCP` | `playwright` ([`microsoft/playwright`](https://github.com/microsoft/playwright) / [`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp)) | ~101k | Tier 1 | **Every-Project Core** (Multi-use) | **Mode 2** — Suggest at Step 5–6 for E2E & live accessibility-tree inspection | **Phase 4 (Audit & Ship)** | Deterministic cross-browser E2E tests, live MCP accessibility-tree inspection, screenshots, and visual regression (`logs/test.log`). |
| **Headless Recon** | **#2** | `MCP / Plugin` | `obscura` (`h4ckf0r0day/obscura`, `obscura-mcp`) | ~37.9k | Tier 3 | `Domain-Intuition` (Steps 1, 5, 6) | **Mode 3** — **Never auto-suggest**; owned targets only | **Phase 4 (Audit & Ship)** | Lightweight Rust/V8 CDP headless browser (~30MB RAM); never use to bypass auth/CAPTCHAs. |
| **UI Demo Inspection** | **#3** | `CLI / Skill` | `agent-browser` (`vercel-labs/agent-browser`) | ~51k+ | Tier 3 | `Domain-Intuition` (Step 3) | **Mode 2** — Fallback for lightweight Step 3 UI checks | **Phase 4 (Audit & Ship)** | Lightweight agent-driven browser inspection during Phase 2 sensory demo. |
| **Test Generation** | **#4** | `Skill` | `test-skill` | Community | Tier 3 | `Domain-Intuition` | **Mode 3** — Fallback when framework defaults are insufficient | **Phase 4 (Audit & Ship)** | Generates supplementary edge-case tests when standard harnesses need coverage boost. |

---

### Category E — Security Testing, SAST & Secrets Scanning

| Sub-Category | Rank | Tag | External Skill (Source) | GitHub Stars | Trust Tier | Multiple-Times Use | Developer's Choice & Suggest Policy | SDLC Phase / Gate | Brief Working Details |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Secret Scanning** | **#1** | `CLI / Skill` | `gitleaks` (`gitleaks/gitleaks`) | ~31k–31.4k | Tier 1 | **Every-Project Core** (Multi-use) | **Mode 2** — Suggest at pre-commit & Step 6 security gate | **Phase 4 (Audit & Ship)** | Fast pre-commit and repo-wide secret/API-key leak detection. |
| **Secret Scanning** | **#2** | `CLI / Skill` | `trufflehog` (`trufflesecurity/trufflehog`) | ~29.6k–29.8k | Tier 1 | `Phase-Gate` (Step 6) | **Mode 2** — Fallback/companion for deep git history | **Phase 4 (Audit & Ship)** | Deep git-history scanning with live credential verification. |
| **SAST Analysis** | **#1** | `CLI / Skill` | `semgrep` (`semgrep/semgrep`) | ~18k | Tier 1 | `Phase-Gate` (Step 6) | **Mode 2** — Suggest at Step 6 (`/security-audit-ca-agent`) | **Phase 4 (Audit & Ship)** | Static analysis (SAST) for OWASP Top 10, SQLi, XSS, and auth flaws. |
| **CVE & Container Scan** | **#2** | `CLI / Skill` | `trivy` (`aquasecurity/trivy`) | ~25k+ | Tier 1 | `Phase-Gate` (Step 6) | **Mode 2** — Suggest alongside `semgrep` for containers/deps | **Phase 4 (Audit & Ship)** | Scans Docker images, OS packages, and dependency lockfiles for CVEs. |
| **AI Code Review** | **#2** | `CLI / Skill` | `open-code-review` (`alibaba/open-code-review`) | ~57k | Tier 2 | `Phase-Gate` (Step 6) | **Mode 2** — Suggest at Step 6 (`/review-ca-agent`) | **Phase 4 (Audit & Ship)** | Hybrid deterministic + LLM line-level code review (`ocr` CLI) for NPEs, thread-safety, XSS & SQLi. |
| **AI Security Review** | **#3** | `Skill` | `security-audit-skill` / `strix` / `sigma` / `awesome-security` | Multi-repo | Tier 3 | `Domain-Intuition` | **Mode 3** — Developer-instructed only | **Phase 4 (Audit & Ship)** | AI-assisted security review and detection ruleset augmentation. |
| **Authorized Red-Team** | **#3** | `Skill / Bundle` | `Claude-BugHunter` (`elementalsouls/Claude-BugHunter`) | ~24k+ | Tier 3 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; owned/authorized targets only | **Phase 4 (Audit & Ship)** | 85 skills, 16 commands, 681 disclosed-report patterns across 24 vuln classes + identity/infra matrices (no auth/CAPTCHA bypass). |
| **Defensive Wordlists** | `Ref` | `Ref / Data` | `SecLists` (`danielmiessler/SecLists`) / `PayloadsAllTheThings` (`swisskyrepo/PayloadsAllTheThings`) | ~69k–70k / ~82.9k | Tier 2 | `Domain-Intuition` | **Mode 3** — **Never auto-suggest**; owned staging only | **Phase 4 (Audit & Ship)** | Authorized defensive fuzzing/security testing reference against owned staging targets. |

---

### Category F — Documentation, SEO, Growth & Distribution

| Sub-Category | Rank | Tag | External Skill (Source) | GitHub Stars | Trust Tier | Multiple-Times Use | Developer's Choice & Suggest Policy | SDLC Phase / Gate | Brief Working Details |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Pitch & Arch Decks** | **#1** | `Skill` | `ppt-master` / `ppt-maker` | Community | Tier 3 | `Phase-Gate` (Step 7) | **Mode 2** — Suggest at Step 7 (pair with `diagram-design`; pick 1 PPT skill) | **Phase 4 (Audit & Ship)** | Generates client pitch decks, architecture slides, and executive PPTs. |
| **Repo Presentation** | **#2** | `Skill / Web` | `github-profile-readme-maker` (`rahuldkjain/github-profile-readme-maker`) | ~24.5k | Tier 3 | `Domain-Intuition` | **Mode 3** — Developer-instructed only | **Phase 4 (Audit & Ship)** | Polishes repository and organization `README.md` presentation. |
| **Technical SEO / GEO / AIO / SXO** | **#1** | `Skill` | `claude-seo` | Community | Tier 3 | `Domain-Intuition` (Steps 7 & 9) | **Mode 3** — Developer-instructed for SaaS/E-commerce GTM (Never mix with `open-seo`) | **Phase 0–1 (Plan & Arch)** | Audits technical SEO, AEO, GEO, AIO, and SXO (`llms.txt`) readiness. |
| **Open SEO MCP** | **#2** | `MCP / Skill` | `open-seo` (`every-app/open-seo`, `Ryze-AI-Adgent/open-seo-mcp-skills`) | Community | Tier 3 | `Domain-Intuition` (Steps 7 & 9) | **Mode 3** — **Never auto-suggest**; developer-instructed (Never mix with `claude-seo`) | **Phase 0–1 (Plan & Arch)** | Open-source SEO MCP, GEO, AIO & SXO skills for keyword research, rank tracking, and audits. |
| **GEO Readiness Audit** | **#1** | `CLI / MCP` | `geo-optimizer` (`Auriti-Labs/geo-optimizer-skill`) | Community | Tier 3 | `Phase-Gate` (Steps 7 & 9) | **Mode 2** — Suggest at Step 7/9 for AI answer-engine visibility | **Phase 0–1 (Plan & Arch)** | Generative Engine Optimization (GEO) 0–100 AI-answer readiness audit CLI & MCP. |
| **Search Console MCP** | **#2** | `MCP` | `search-console-mcp` (`saurabhsharma2u/search-console-mcp`, `FlorianBruniaux/google-search-console-mcp`) | Community | Tier 3 | `Domain-Intuition` (Step 9) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Google Search Console, Bing, GA4 & CrUX diagnostics via MCP. |
| **Copy Humanizer** | **#2** | `Skill` | `humanizer` (`skills/humanizer/SKILL.md`) | Community | Tier 3 | `Phase-Gate` (Step 7) | **Mode 2** — Suggest at Step 7 for customer-facing copy & docs | **Phase 4 (Audit & Ship)** | Strips AI writing clichés and enforces authentic human voice profiles. |
| **Marketing Toolkit** | **#3** | `Skill Bundle` | `marketing-skills` | Community | Tier 3 | `Domain-Intuition` (Steps 7 & 9) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Modular `SKILL.md` toolkit for copywriting, positioning, and GTM campaigns. |
| **WhatsApp Gateway** | **#1** | `MCP / Tool` | `OpenWA` (`rmyndharis/OpenWA` / `open-wa`) | ~14.3k | Tier 2/3 | `Domain-Intuition` (Steps 5, 7, 9) | **Mode 3** — **Never auto-suggest**; human-approved sends only | **Phase 3 (Spec & TDD)** | Self-hosted WhatsApp REST/webhook gateway with strict Team 6 session isolation. |
| **Social Distribution** | **#2** | `Platform / Skill` | `postiz-app` (`gitroomhq/postiz-app`) | ~42.5k | Tier 3 | `Domain-Intuition` (Step 9) | **Mode 3** — **Never auto-suggest**; developer-instructed | **Phase 0–1 (Plan & Arch)** | Schedules social distribution (LinkedIn/IG/FB) after explicit human approval. |

---

## 4. Phase-by-Phase SDLC External Skills Summary (Phases 0–4)

> *Note:* For 14-team ownership (`Team 1–14`), see [`../../adlc-framework/guides/adlc-External-Skills-Guide.md`](../../adlc-framework/guides/adlc-External-Skills-Guide.md).

| SDLC Phase | Rank #1 Primary External Skill(s) | Suggest-to-User Timing |
| :--- | :--- | :--- |
| **Phase 0–1 (Intake, Grilling & Architecture)** | `anthropics/skills`, `claude-code-setup`, `vercel-labs/skills`, `Context7` MCP, `grill-me`, `find-skill`, `plannotator`, `diagram-design`, `claude-mem`, `serena` | Discovery, grilling, and architecture gates (**Mode 2**) |
| **Phase 2 (Frontend Sensory Demo)** | `vercel-labs/agent-skills`, `google-labs-code/stitch-skills`, `21st` MCP/`mantine`, `motion-dev`/`motion-primitives`, `Realtime-color`, `recharts` | Stage A Frontend Sensory Demo (`vercel-labs` **Mode 1/2**; visual kits **Mode 2/3**) |
| **Phase 3 (Flat Mode Feature Note & TDD)** | `playwright`, `Context7` MCP, `claude-mem`, `serena` | TDD, API contract, and E2E test suites (**Mode 1/2**) |
| **Phase 4 (Audit, Security, Docs & Release)** | `gitleaks`, `semgrep`, `trufflehog`, `trivy`, `plannotator`, `diagram-design`, `ppt-master` | Pre-commit, SAST/secret/CVE audit, handoff docs, and release gate (**Mode 2**) |
