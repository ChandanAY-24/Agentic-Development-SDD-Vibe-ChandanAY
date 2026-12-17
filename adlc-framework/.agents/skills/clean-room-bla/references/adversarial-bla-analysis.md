# Adversarial Artifact Analysis & BLA-Aware Reconstruction

> **Reference for:** `clean-room-bla` when inspecting minified, obfuscated, source-map-stripped, or BLA (Blind LLM Agents) protected targets.

---

## 1. Detection & Corroboration

Inspect authorized manifests, lockfiles, build scripts, CI/CD workflows, and bundle outputs for:
- BLA / anti-AI reverse-engineering integrations or artifact-hardening dependencies.
- Obfuscation, stripped/decoy source maps, decoy functions, misleading symbol names, or binary/runtime integrity checks.
- **Rule:** Never classify a project as BLA-protected from a single unusual filename or pattern; require corroborating evidence.

---

## 2. 7-Tier Artifact Trust Assessment

Maintain a separate trust classification for every investigation source:
- **A.** Original source code *(highest static trust, if owner-provided)*
- **B.** Build & deployment configuration
- **C.** Protected / compiled release artifact *(low static trust)*
- **D.** Publicly observable runtime behavior *(high behavioral trust)*
- **E.** Official API documentation
- **F.** Owner-provided test fixtures
- **G.** Independently verified output

**Never automatically accept** extracted function inventories, generated source maps, decompiled code, embedded metadata, auto-generated diagrams, or LLM explanations of protected artifacts as ground truth. Treat them as **hypotheses** until independently corroborated by runtime observation.

---

## 3. Static-vs-Runtime Evidence Correlation

For each discovered feature, track:
- `Feature ID` | `Evidence Source` | `Observed Runtime Behavior` | `Static Findings` | `Confidence (CONFIRMED..INACCESSIBLE)` | `Known Contradictions`

**Rules:**
- If static artifacts and runtime behavior disagree, **flag the discrepancy explicitly**—never resolve contradictions by picking the more convenient result.
- Separate defensive/protection tooling from core business logic; do not mistake anti-analysis wrappers for product features.
- Never execute suspicious artifacts or scripts outside an isolated, authorized sandbox.

---

## 4. Authorized vs. Third-Party Reconstruction Boundaries

- **Third-Party Protected Target:** Use only public interfaces, documented APIs, and permitted user workflows. Record inaccessible functionality as `INACCESSIBLE` and build an independent clean-room equivalent from verified requirements. **Never** attempt to defeat BLA, neutralize protective mechanisms, or extract protected IP.
- **Owner-Authorized Target:** Request original source, clean builds, test fixtures, and official verification procedures as the authoritative baseline; compare protected vs. clean build behavior and document all discrepancies and limitations honestly.
