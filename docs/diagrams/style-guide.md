# SDD-Vibe Diagram Design Style Guide

> **Plugin / Skill Reference:** `diagram-design` (`.agents/skills/diagram-design/SKILL.md`)
> **Scope:** All SVG and HTML diagrams in `docs/diagrams/`, `vibe-code-framework/docs/diagrams/`, `sdlc-framework/docs/diagrams/`, and `adlc-framework/docs/diagrams/`.

---

## 1. Editorial 2D Standard (No 3D Slabs, No Mermaid)

All repository diagrams are generated as **self-contained editorial 2D SVGs** via `diagram-design` rules and `scripts/generate_3d_diagrams.py`:
- **No 3D isometric projections** and **no Mermaid blocks** in Markdown docs.
- **Strict paint order:** `background -> zones -> arrows -> labels -> nodes`.
- **Orthogonal connectors only:** rounded elbows (`r=8`), opaque `fill="#f5f5f5"` label masks, zero shadows.
- **Accessible SVG contract:** `role="img"`, `aria-labelledby`, `<title>`, and `<desc>`.
- **Validation:** Verified with `.agents/skills/diagram-design/scripts/self_check.py --offline` and `verify_geometry.py`.

---

## 2. Color Tokens (Default Light Editorial Skin)

| Semantic Role | Hex / Value | Purpose |
|---|---|---|
| `paper` | `#f5f5f5` | Page background, default node fill |
| `paper-2` | `#ececec` | Zone container fill, store node fill |
| `ink` | `#2d3142` | Primary text and default node border |
| `muted` | `#4f5d75` | Secondary text, default arrow stroke |
| `soft` | `#5a6580` | Sublabels and zone eyebrows |
| `rule-solid` | `#bfc0c0` | Zone dashed borders and hairline rules |
| `accent` | `#bf4520` | Focal highlight (`<= 2` nodes per diagram) |
| `link` | `#2e5aa8` | External / runtime adapter calls |

---

## 3. Dual Output

- **GitHub Markdown:** Standalone `.svg` files in `docs/diagrams/` and `<framework>/docs/diagrams/`.
- **Interactive Editorial Gallery:** `docs/diagrams/gallery.html` embedding all 17 SVGs for local browser inspection and automated `diagram-design` validation.
