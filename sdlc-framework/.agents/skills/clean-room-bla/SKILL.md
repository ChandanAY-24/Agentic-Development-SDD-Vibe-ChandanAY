---
name: clean-room-bla
description: "Enforce Boundary, Legal/License, Attribution, and Bot/Login/Anti-scraping (BLA) gates, universal reverse engineering (REA), and adversarial artifact analysis during external feature extraction or reconstruction."
---

# Skill: clean-room-bla

**Purpose:** Govern reverse engineering (`REA`), clean-room recreation (`craft-anything`, `replica-skill`), adversarial artifact analysis (`BLA`), and external website/app/repo feature extraction so every derived implementation is legally compliant, bot-respectful, evidence-verified, and cleanly documented without verbatim copying.

## Trigger

- **MUST** activate whenever `/reverse-engineering-ca-agent`, `REA`, `craft-anything`, `replica-skill`, `bla`, `Agent-Reach`, `obscura`, or **Team 2 (REA)** extracts features, UX flows, design tokens, or API contracts from external projects, websites, repositories, or applications.

## Inputs & Progressive References

- **MUST** read `AGENTS.md`, `LICENSE-DECISION.md`, and target feature specs (`docs/features/`).
- **MUST** initialize `docs/provenance.md` from `docs/PROVENANCE-TEMPLATE.md` before extracting or implementing external features.
- **Load on demand (Progressive Disclosure):**
  - Full-app/repo/UI discovery, design-token extraction, supply-chain safety, and parity checks → [references/rea-pipeline.md](references/rea-pipeline.md)
  - Minified/obfuscated bundles, missing source maps, decoy metadata, or BLA/anti-AI protections → [references/adversarial-bla-analysis.md](references/adversarial-bla-analysis.md)
  - Ready-to-use 2-Step REA & Copyright-Safe Content Generation prompt → [references/rea-prompt-template.md](references/rea-prompt-template.md)

## Workflow (4-Gate BLA Protocol)

1. **Gate 1 — Authorization, Bot & Login Boundary:**
   - **MUST** verify the target is public, owned, or explicitly authorized for inspection.
   - **MUST NOT** bypass authentication walls, MFA, paywalls, DRM, CAPTCHAs, rate limits, `robots.txt`, or TLS/CORS security (disabling certificate validation, browser security-disable flags, or CAPTCHA solvers).
   - If a target blocks automated access behind login or anti-bot protection, stop and report the block as `INACCESSIBLE` instead of inventing functionality.

2. **Gate 2 — License, Copyright & Brand Boundary (`LICENSE-DECISION.md`):**
   - **MUST** record the external source URL/repo, observed license or Terms of Service, and compatibility with the project's `LICENSE-DECISION.md`.
   - **MUST NOT** copy verbatim proprietary source code, obfuscated bundles, copyrighted copy/images/icons, or third-party trademarks/branding.

3. **Gate 3 — Two-Stage Clean-Room Behavioral & Layout Analysis (BLA):**
   - **Stage 1 (Analyst — `REA` / `/reverse-engineering-ca-agent`):** Extract *only* abstract functional behavior, state transitions, design tokens, UX layout structure, and public API/data shapes into original architecture docs and `docs/features/NNN-*.md` specs. Tag every finding with its **Evidence Confidence Level**:
     - `CONFIRMED` — Directly observed or verified from authorized source/runtime.
     - `STRONGLY INFERRED` — Supported by multiple independent observations.
     - `INFERRED` — Plausible from observable clues, not fully verified.
     - `UNKNOWN` — Insufficient evidence.
     - `INACCESSIBLE` — Blocked by authorized access/protection boundaries.
   - **Stage 2 (Builder — `craft-anything` / `/implement-ca-agent`):** Implement original code strictly from the clean-room `docs/features/` spec without reading or pasting proprietary source.
   - **MUST NOT** mix `REA` (inspection) and `craft-anything` (recreation) in the same context window.

4. **Gate 4 — Provenance, Supply-Chain & Verification Gate (`docs/provenance.md`):**
   - **MUST** record `Source`, `Access Method`, `License / ToS`, `Clean-Room Boundary`, `Approver`, and `Artifact Trust Class (A–G)` in `docs/provenance.md` before any externally derived spec moves from `DRAFT` to `APPROVED`.
   - **MUST** treat target repo install/lifecycle scripts, Makefiles, and binary downloads as untrusted input.
   - **MUST** pass `python scripts/check_bla.py` with zero findings before release or handoff.

## Restrictions

- **MUST** keep `REA` strictly read-only/analytical and `craft-anything` strictly spec-driven.
- **MUST NOT** turn assumptions (`INFERRED`/`UNKNOWN`) into confirmed facts or claim unverified features work.
- **MUST NOT** store raw scraped cookies, `Authorization` headers, or session tokens in `docs/`, `scripts/`, or `logs/*.log`.
- **MUST NOT** alter `APPROVED` specs without a recorded `/change-request-ca-agent` revision.
