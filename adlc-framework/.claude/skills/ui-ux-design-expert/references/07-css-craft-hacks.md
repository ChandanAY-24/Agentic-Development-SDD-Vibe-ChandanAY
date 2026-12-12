# Reference 07: Precision CSS & UI Craft Hacks (10 Production Micro-Rules)

> **Purpose:** Copy-pasteable, high-craft CSS micro-rules for Stage A UI implementation (`ui-ux-design-expert`) and visual QA (`ui-fidelity-review`). Always respect the locked **4-Layer Design Stack** and **Conceptual Metaphor** in `docs/design.md` Section 0.

---

## 1. Alpha Borders (Adaptive Translucent Edges)
**Problem:** Solid hex borders (`#e4e4e7`, `#334155`) look harsh on tinted surfaces, gradients, or images, and require separate dark/light overrides.
**Hack:** Use translucent alpha borders or `outline-offset: -1px` so edges blend naturally with any underlying surface without shifting box dimensions.

```css
/* Card / panel surface border */
.surface-card {
  border: 1px solid var(--border-alpha, rgba(15, 23, 42, 0.10));
}

[data-theme="dark"] .surface-card {
  border-color: var(--border-alpha, rgba(255, 255, 255, 0.10));
}

/* Inset edge on photos/thumbnails (never shifts layout) */
.media-frame {
  outline: 1px solid rgba(0, 0, 0, 0.08);
  outline-offset: -1px;
}
```
- **When NOT to use:** *Neo-Brutalism* or *Hard-Print Poster* styles that intentionally require solid `2px` ink borders (`#09090b`).

---

## 2. Icon Strokes (Optical Weight Pairing)
**Problem:** Default `2px` SVG icon strokes look clunky next to `400`-weight `14px–16px` body text, while thin `1px` strokes disappear on `12px` badges.
**Hack:** Match SVG `stroke-width` to adjacent font size/weight and lock crisp rounded joins.

```css
.icon-ui {
  stroke-width: var(--icon-stroke-width, 1.5px);
  stroke-linecap: round;
  stroke-linejoin: round;
  vector-effect: non-scaling-stroke;
}

.icon-sm { stroke-width: 1.75px; } /* 12px–14px badges/chips */
.icon-lg { stroke-width: 1.25px; } /* 24px–32px feature icons */
```

---

## 3. OKLCH Gradients (Dead-Zone-Free Color Interpolation)
**Problem:** Standard RGB/HSL gradients pass through muddy gray/brown midpoints when blending complementary or saturated hues (e.g., blue to warm amber or cyan to magenta).
**Hack:** Interpolate in `oklch` perceptual space and use `color-mix(in oklch, ...)` for hover/tint states, keeping a hex/sRGB fallback first.

```css
.gradient-surface {
  background: linear-gradient(135deg, #0284c7, #10b981); /* sRGB fallback */
  background: linear-gradient(135deg in oklch, oklch(0.58 0.16 240), oklch(0.68 0.17 160));
}

.accent-tint {
  background-color: color-mix(in oklch, var(--primary-accent) 12%, transparent);
}
```

---

## 4. Object Fit & Focal Positioning (Zero Distortion / Zero Cropped Faces)
**Problem:** Unconstrained images stretch, squash, cause Cumulative Layout Shift (CLS), or crop off people's heads in `1:1` / `16:9` containers.
**Hack:** Always pair explicit `aspect-ratio` with `object-fit` and bias `object-position` upward for portraits.

```css
.media-cover {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  object-position: center;
}

.portrait-cover {
  aspect-ratio: 1 / 1;
  object-fit: cover;
  object-position: 50% 20%; /* Keeps faces centered above geometric middle */
}

.logo-contain {
  object-fit: contain;
  object-position: center;
}
```

---

## 5. Multiply Blend (Knockout Solid Backgrounds on Logos & Cutouts)
**Problem:** Partner logos, product cutouts, or scanned textures with white backgrounds look like pasted rectangles on tinted or off-white surfaces.
**Hack:** Apply `mix-blend-mode: multiply` on light surfaces (`screen` on dark surfaces) and **always** add `isolation: isolate` on the parent wrapper so blending stops at the component boundary.

```css
.logo-strip {
  isolation: isolate; /* Prevents blend bleed into root canvas */
}

.logo-cutout {
  mix-blend-mode: multiply; /* White becomes transparent on light/tinted bg */
}

[data-theme="dark"] .logo-cutout-dark {
  mix-blend-mode: screen; /* Black becomes transparent on dark bg */
}
```

---

## 6. Editorial Underlines (Descender-Safe Link Polish)
**Problem:** Default browser `text-decoration: underline` hugs the baseline, collides with descenders (`g, j, p, q, y`), and renders at full text opacity.
**Hack:** Offset the underline, soften its alpha, and keep `skip-ink` enabled.

```css
a.editorial-link {
  text-decoration: underline;
  text-underline-offset: var(--underline-offset, 0.2em);
  text-decoration-thickness: var(--underline-thickness, 1.5px);
  text-decoration-color: color-mix(in oklch, currentColor 38%, transparent);
  text-decoration-skip-ink: auto;
  transition: text-decoration-color 150ms ease-out;
}

a.editorial-link:hover {
  text-decoration-color: currentColor;
}
```

---

## 7. Dynamic VH (`100dvh` & `100svh` Mobile Viewport Safety)
**Problem:** `height: 100vh` overflows behind mobile Safari/Chrome address bars and toolbars, clipping bottom CTAs or causing jarring scroll jumps when the bar collapses.
**Hack:** Use `100vh` as fallback followed by `100dvh` for full-screen app shells/drawers, and `100svh` for hero sections that must remain stable on initial load.

```css
.app-shell-full {
  min-height: 100vh; /* Legacy fallback */
  min-height: var(--viewport-full, 100dvh);
}

.hero-stable {
  min-height: 100vh;
  min-height: var(--viewport-hero, 100svh);
}
```

---

## 8. Drop Shadows vs. Box Shadows (Silhouette-Aware Depth)
**Problem:** `box-shadow` draws a rectangular box around transparent PNGs, SVGs, or `clip-path` shapes; meanwhile, single-value `box-shadow`s look flat or muddy.
**Hack:** Use `filter: drop-shadow(...)` for transparent/irregular silhouettes, and dual-layer `key + ambient` `box-shadow` (or dark-mode luminance + `--surface-rim-dark`) for rectangular surfaces.

```css
/* Transparent PNG, SVG badge, or irregular cutout */
.cutout-shadow {
  filter: drop-shadow(0 8px 16px rgba(15, 23, 42, var(--drop-shadow-alpha, 0.14)));
}

/* Rectangular card: use --elevation-1..4 tokens from docs/design.md §1.5 */
.card-shadow {
  box-shadow: var(--elevation-1);
}
```

---

## 9. Avatar Rings (Inner Hairline + Canvas-Gap Status Ring)
**Problem:** Avatars with white/bright backgrounds disappear into light canvases, and stacked avatars or online status rings clash without a separating gap.
**Hack:** Combine an `inset` alpha hairline (prevents edge bleed) with a canvas-colored gap ring + outer accent/status ring.

```css
.avatar {
  border-radius: 9999px;
  object-fit: cover;
  object-position: 50% 20%;
  box-shadow: inset 0 0 0 1px var(--avatar-ring-inner, rgba(15, 23, 42, 0.10));
}

.avatar-active {
  box-shadow:
    inset 0 0 0 1px var(--avatar-ring-inner, rgba(15, 23, 42, 0.10)),
    0 0 0 2px var(--avatar-ring-gap, var(--bg-canvas)),
    0 0 0 4px var(--primary-accent);
}
```

---

## 10. Native Accent Color (Zero-Bloat Form Control Tinting)
**Problem:** Custom-built div checkboxes/radios/sliders frequently break keyboard navigation, screen readers, and Windows High Contrast Mode.
**Hack:** Style native HTML form controls in one line using `accent-color` (plus `caret-color` and `::selection`), keeping 100% native accessibility.

```css
:root {
  accent-color: var(--primary-accent);
  caret-color: var(--primary-accent);
}

::selection {
  background-color: color-mix(in oklch, var(--primary-accent) 22%, transparent);
}
```
