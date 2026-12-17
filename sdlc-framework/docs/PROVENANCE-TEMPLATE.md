# Provenance & Clean-Room Attribution Ledger Template

> **Document class:** Controlled process template  
> **Framework:** SDLC  
> **Guideline baseline:** 2.0.0  
> **Status:** Active Standard

---

## Purpose

Provide the standard `docs/provenance.md` template for clean-room reverse engineering (`/reverse-engineering-ca-agent`, `clean-room-bla`, `REA`, and `craft-anything`), capturing authorization, license compatibility, artifact trust class (`A–G`), and evidence confidence (`CONFIRMED`..`INACCESSIBLE`).

## Agent read trigger

**MUST** read or consult this file before extracting or reconstructing any external website, repository, or application via `/reverse-engineering-ca-agent` or `clean-room-bla`.

---

## Target Summary

- **Source:** `<URL, repository, or owner-authorized artifact>`
- **Access Method:** `<Public web / Playwright / Authorized sandbox / Cloned OSS repo>`
- **License / ToS:** `<MIT / Apache-2.0 / Proprietary ToS / Owner-authorized>`
- **Clean-Room Boundary:** `<Stage 1 Analyst (docs/features/NNN-*.md) isolated from Stage 2 Builder>`
- **Approver:** `<Developer / Tech Lead name + approval date>`
- **Artifact Trust Class (A–G):** `<A=Original Source | B=Build Config | C=Protected Artifact | D=Public Runtime | E=Official API Docs | F=Owner Fixtures | G=Independently Verified>`

---

## Evidence & Confidence Register

| Feature / Artifact ID | Source & Trust Class (A–G) | Observed Runtime Behavior | Static / Doc Findings | Confidence (`CONFIRMED` / `STRONGLY INFERRED` / `INFERRED` / `UNKNOWN` / `INACCESSIBLE`) | Contradictions / Limitations | Target Spec (`docs/features/`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `FEAT-001` | `<D / E>` | `<Observed behavior>` | `<Static/API note>` | `CONFIRMED` | `None` | `docs/features/001-*.md` |

---

## Evidence and change control

- Copy this template to `docs/provenance.md` when external extraction is used, resolve all entries before moving externally derived specs from `DRAFT` to `APPROVED`, and verify with `python scripts/check_bla.py --json`.

## SDLC enforcement

- **MUST** pass `python scripts/check_bla.py --json` with zero findings and maintain strict Stage 1 (`REA`) / Stage 2 (`craft-anything`) separation before release or handoff.
