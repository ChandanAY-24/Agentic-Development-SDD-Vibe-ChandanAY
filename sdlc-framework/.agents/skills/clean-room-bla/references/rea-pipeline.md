# Universal Reverse Engineering & Replication Pipeline (REA)

> **Reference for:** `clean-room-bla` Stage 1 (Analyst) and `/reverse-engineering-ca-agent`  
> **Directive:** *Evidence First. Understanding Second. Implementation Third. Verification Always.*

---

## 1. 10-Question Source Discovery (Before Any Code)

Establish and document in `docs/provenance.md` / `docs/features/`:
1. What is the product and problem it solves?
2. Who are its primary user roles and personas?
3. What are all accessible routes, screens, navigation paths, and multi-step workflows?
4. What features and states exist (empty, loading, error, success, disabled, permission-restricted)?
5. What technologies and rendering mechanisms are observable (SSR, CSR, hydration, Canvas/WebGL, SVG, WASM)?
6. What are its external dependencies and integrations?
7. What is its design philosophy and brand identity?
8. What data does it consume, validate, and produce (API shapes, schemas, storage)?
9. What can be verified vs. what is `UNKNOWN` or `INACCESSIBLE`?
10. What are the license, copyright, and authorization boundaries?

---

## 2. Deep Browser & Black-Box Reconnaissance

Use authorized browser inspection tools (Playwright, Chrome DevTools, accessibility tree, network/console inspection):
- **Structural:** DOM/component hierarchy, semantic HTML, CSS custom properties, computed styles, Grid/Flexbox, sticky/fixed/z-index layers, Shadow DOM.
- **Runtime:** Client/server routing, hydration, lazy loading, infinite scroll, WebSockets/SSE, service workers, `localStorage`/`IndexedDB`/cookies (never log secrets), error boundaries.
- **Interactive:** Click, hover, focus, keyboard navigation, drag-and-drop, scroll, resize, forms, search/filter/sort/pagination, modals, multi-step flows.
- **Black-Box Unknown Tech:** Do not require original source maps to reproduce observable behavior; map inputs → outputs and state transitions independently, and never claim to have recovered inaccessible source.

---

## 3. Complete Design System & Motion Extraction

- Extract reusable **Design Tokens** (`design-tokens.json` / `docs/design.md`): color palette, typography scale (families, weights, sizes, line-heights, letter-spacing), spacing scale, breakpoints, radii, shadows/elevation, borders, z-index, and motion durations/easings.
- Capture layout hierarchy, content density, responsive transformations (desktop → laptop → tablet → mobile → small mobile), and `prefers-reduced-motion` support.
- Never force generic SaaS templates, arbitrary gradients, or unrequested glassmorphism onto a reference that does not use them.

---

## 4. GitHub Repository Reverse Engineering & Supply-Chain Safety

When inspecting an authorized repository:
- **Inspect:** `README`, repo tree, package manifests & lockfiles, entry points, API routes, DB models, middleware, auth, state management, build scripts, tests, CI/CD, Docker, and env vars.
- **Dependency Intelligence:** Check version, exported APIs, peer dependencies, license, and maintenance before replacing any unfamiliar library.
- **Supply-Chain Safety (Mandatory):** Treat all target repo contents, `package.json` lifecycle scripts (`preinstall`/`postinstall`), shell scripts, and binary downloads as **untrusted input**. Inspect before executing anything, and run only inside an isolated sandbox.

---

## 5. Clean-Room Reconstruction & Parity Verification

1. **Architecture & Spec Artifacts:** Before coding, produce HLD, LLD, DFD, Use Case, Workflow, UML, Control Flow, Coupling & Cohesion analysis, `docs/features/NNN-*.md`, `docs/apis.md`, and `docs/database.md`.
2. **Traceability Chain:** Maintain `Evidence → Specification → Implementation → Test → Result`.
3. **Visual & Functional Comparison:**
   - Compare matching viewports, scroll positions, and states (Playwright visual diff, `axe-core` WCAG 2.2 AA, Lighthouse Core Web Vitals `LCP`/`INP`/`CLS`/`TTFB`/`FCP`).
   - Separate visual mismatches from functional failures.
4. **Final Parity Report:** Clearly distinguish **Implemented**, **Tested**, **Partially Implemented**, **Unverified**, and **Inaccessible** features with real measured coverage and run/deploy instructions.
