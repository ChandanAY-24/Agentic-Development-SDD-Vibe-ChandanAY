# Universal `README.md` Written Guide

> **Document class:** Controlled process guideline  
> **Framework:** ADLC  
> **Guideline baseline:** 1.0.0  
> **Status:** Canonical Reference; consult when creating or updating `README.md`

## Purpose

Establish a universal, production-grade standard for authoring and auditing `README.md` files across any software or AI/agentic project—ensuring every README serves as an accurate, scannable, visually structured documentation homepage and developer onboarding guide.

## Agent read trigger

**MUST** read or consult this file (and invoke `.agents/skills/readme-architect/SKILL.md`): Whenever creating a new `README.md`, updating an existing `README.md`, running `documentation-sync`, or executing `/handoff-ca-agent`, `/release-check-ca-agent`, or `/review-ca-agent`.

---

## 1. Design Philosophy

Every `README.md` must be **professional, visually structured, easy to scan, technically accurate, consistent with the project identity, GitHub-renderer compatible, and maintainable**.

**Avoid:** Excessive emoji, unnecessary badges, giant walls of text, repetitive sections, fake statistics/downloads/screenshots, broken links, unverified claims, decorative elements without purpose, and generic AI-generated descriptions. Prioritize clarity over decoration.

---

## 2. Mandatory Repository Inspection (Before Writing)

Before drafting or updating `README.md`, inspect the actual project files:
- Package & dependency manifests (`package.json`, `pnpm-lock.yaml`, `package-lock.json`, `yarn.lock`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`).
- Config & environment files (`.env.example`, `tsconfig.json`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/`).
- Real directory structure, source/test directories, `LICENSE*`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, and `docs/`.

Only include information supported by the actual codebase. Never invent features, commands, versions, environment variables, endpoints, or compatibility claims.

---

## 3. Visual Identity & Modular Structure (`A`–`T`)

Choose an appropriate documentation personality (`minimal professional`, `modern developer tooling`, `enterprise technical`, `open-source community`, `research and engineering`, `developer-first product`) and include **only sections relevant to the project**:

| Section | Focus & Content |
|---|---|
| **A. Header** | Verified logo/banner, project name, concise tagline, restrained verified badges, 1-sentence value proposition |
| **B. Project Overview** | What the project is, why it exists, problem solved, target audience |
| **C. Visual Preview** | Real screenshots with descriptive captions (never fabricate) |
| **D. Key Features** | Scannable, concrete benefits grouped logically |
| **E. Technology Stack** | Verified technologies grouped by Frontend, Backend, Database, Auth, Infra, Testing, Tooling |
| **F. Project Architecture** | System architecture explanation + `diagram-design` SVG (see §4) |
| **G. Project Structure** | Inspected real directory tree with brief directory explanations |
| **H. Requirements** | Verified runtime, tools, external services, OS requirements |
| **I. Installation** | Exact clone/install commands matching the detected package manager |
| **J. Environment Config** | `.env.example` as source of truth; explain each variable; never expose secrets |
| **K. Development** | Verified dev, build, start, and lint commands |
| **L. Usage** & **M. API Docs** | Realistic workflows, CLI/API examples, verified endpoints only |
| **N. Testing** & **O. Deployment** | Verified test commands/locations and deployment steps |
| **P. Security** & **Q. Contributing** | Secret management, vulnerability reporting, contribution workflow |
| **R. License**, **S. Acknowledgements**, **T. Support** | Verified license, genuine credits, real issue/support links |

---

## 4. Diagram, Badge & GitHub Rendering Policy

- **Diagrams (`diagram-design` First):** Always use `.agents/skills/diagram-design/SKILL.md` (when available) to generate editorial 2D SVGs saved in `docs/diagrams/*.svg` and embedded via `![Alt](docs/diagrams/<name>.svg)`. Use Mermaid **only** as a fallback if `diagram-design` fails or is unavailable.
- **Badge Policy:** Use only relevant, verified badges (`License`, `Version`, `Runtime`, `Build/Test CI` when real). Never fabricate stars, downloads, contributors, coverage, or release claims.
- **GitHub Compatibility:** Use GitHub-compatible Markdown/HTML (`<div align="center">` only where it improves header layout, `<details>`/`<summary>`, clean tables).
- **Documentation Architecture:** For larger projects, keep `README.md` as the main entry point and link to focused files under `docs/`.

---

## 5. Update-in-Place & 4-Dimension Quality Audit

- When updating an existing `README.md`, **preserve correct existing information** and improve accuracy and clarity rather than rewriting everything unnecessarily.
- Before delivery, audit against:
  1. **Technical Accuracy:** Commands, versions, env vars, paths, relative links, and architecture match the codebase.
  2. **Visual Quality:** Clean header, clear hierarchy, scannable layout, restrained badges, readable diagrams.
  3. **Developer Experience:** New developers can install, configure, run, test, understand architecture, and contribute.
  4. **Maintenance:** No outdated claims, optional vs. required steps distinguished, matches current codebase.

---

## Evidence and change control

- **MUST** record owner, revision/date, relevant approval reference, and traceable evidence in the applicable project instantiation.
- **MUST** route changes to process rules through `docs/guideline-CHANGELOG.md` and formal baseline revision.

## ADLC enforcement

- **MUST** invoke `.agents/skills/readme-architect/SKILL.md` whenever creating or updating `README.md`, and pass the 4-dimension quality audit during `/handoff-ca-agent` and `/release-check-ca-agent`.
