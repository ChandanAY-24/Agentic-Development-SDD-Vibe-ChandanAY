---
name: readme-architect
description: "Universal production-grade README.md authoring and audit standard for any project. Enforces codebase inspection, verified commands/paths/env vars, diagram-design SVGs first (Mermaid fallback only), restrained badges, and 4-dimension quality audit."
---

# Skill: `readme-architect` (Universal README.md Architect)

**Purpose:** Create or upgrade a project's `README.md` as its official documentation homepage, developer onboarding experience, and public-facing technical presentation—grounded strictly in verified repository facts.

**Canonical Reference:** `docs/readme-guide.md` (`../../../docs/readme-guide.md`)

---

## Trigger

- **MUST** invoke whenever creating a new `README.md`, updating an existing `README.md`, or syncing documentation during `documentation-sync`, `/handoff-ca-agent`, `/release-check-ca-agent`, or `/verify-ca-agent`.

---

## Workflow

### Step 1: Inspect the Actual Repository (Mandatory Before Writing)
Never generate a generic template or invent features, commands, versions, or paths. Inspect actual files first:
- Manifests & dependencies: `package.json`, `pnpm-lock.yaml`, `package-lock.json`, `yarn.lock`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`
- Config & environment: `.env.example`, `tsconfig.json`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/`
- Source, tests & governance: directory tree, `LICENSE*`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `docs/`

### Step 2: Select Documentation Personality & Structure
Choose a presentation personality matching the project (`minimal professional`, `modern developer tooling`, `enterprise technical`, `open-source community`, `research and engineering`, `developer-first product`) and include **only relevant sections** from the 20-part modular structure (`A`–`T` in `docs/readme-guide.md`):
- **A. Header** (verified logo/banner, name, tagline, restrained verified badges, 1-sentence value prop)
- **B. Project Overview** (what it is, problem solved, target audience)
- **C. Visual Preview** (real screenshots only; never fabricate)
- **D. Key Features** (concrete benefits, scannable)
- **E. Technology Stack** (grouped by Frontend, Backend, DB, Auth, Infra, Testing, Tooling — verified only)
- **F. Project Architecture** (diagram + concise explanation; see Diagram Policy below)
- **G. Project Structure** (inspected real directory tree + brief directory roles)
- **H. Requirements** (verified runtime, tools, OS)
- **I. Installation** (exact commands for the detected package manager)
- **J. Environment Configuration** (`.env.example` as source of truth; never expose secrets)
- **K. Development** (verified scripts from `package.json` / Makefile / CLI)
- **L. Usage** & **M. API Documentation** (real workflows, CLI/API examples; never invent endpoints)
- **N. Testing** & **O. Deployment** (verified test commands/locations and deployment steps)
- **P. Security**, **Q. Contributing**, **R. License**, **S. Acknowledgements**, **T. Support**

### Step 3: Diagram & Visual Policy (Strict)
- **Primary (`diagram-design`):** Always use the `diagram-design` skill (`.agents/skills/diagram-design/SKILL.md` if present) to generate editorial 2D SVGs saved under `docs/diagrams/*.svg` and embedded via `![Alt](docs/diagrams/<name>.svg)`.
- **Fallback (Mermaid):** Use a Mermaid code block **only** if `diagram-design` is unavailable or fails.
- **No Fabrication:** Never invent image paths, screenshots, or illustrative diagrams presented as verified architecture.

### Step 4: Badge & GitHub Rendering Policy
- Verify every badge target and status (`License`, `Version`, `Runtime`, `Build/Test CI` when real).
- **Never** fabricate stars, downloads, contributors, coverage, or release claims.
- Use GitHub-compatible Markdown/HTML only (centered header HTML only where it improves presentation, `<details>`/`<summary>` for collapsible sections, clean tables).

### Step 5: Update-in-Place & 4-Dimension Quality Audit
- When updating an existing `README.md`, **preserve correct existing information** and improve accuracy, structure, and clarity rather than rewriting unnecessarily.
- Before finishing, audit against all 4 dimensions:
  1. **Technical Accuracy:** Commands, versions, env vars, paths, relative links, and architecture match the codebase.
  2. **Visual Quality:** Clean header, clear hierarchy, scannable sections, restrained badges, readable diagrams.
  3. **Developer Experience:** A new developer can install, configure, run, test, understand architecture, and contribute.
  4. **Maintenance:** No outdated claims, no unverified assertions, optional vs. required steps clearly distinguished.
- Never claim to have tested a command, checked a link, or verified rendering unless actually executed.

---

## Restrictions

- **MUST NOT** invent features, commands, endpoints, environment variables, screenshots, or badges.
- **MUST NOT** leave broken relative links or unverified file paths in `README.md`.
- **MUST NOT** dump the entire `docs/` tree into `README.md` for large projects—keep `README.md` as the entry point and link to `docs/`.
