# World-Native Data Visualization & Zero-Default Controls

The single most common seam in modern web apps is the **Component Cliff**: a hand-crafted hero followed by default Chart.js graphs, raw macOS `<select>` menus, unstyled checkboxes, and flat SaaS tables.

Every control and every data mark must look like it was **machined in the exact same studio** as the hero artwork.

---

## 1. Zero-Default Control Craft

### Custom World-Native `<select>` (Zero OS Chrome)
Never ship a raw browser dropdown. Either wrap a custom menu OR style `<select>` with `appearance: none`, a custom inline SVG chevron using the world's signal color, crisp world border/chamfer, and matching typography:
```css
.la-select-wrap {
  position: relative;
  display: inline-flex;
  align-items: center;
}
.la-select {
  appearance: none;
  -webkit-appearance: none;
  font: 500 0.78rem/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--ink);
  background: var(--surface-2);
  border: 1px solid var(--hairline-strong);
  padding: 0.58rem 2.1rem 0.58rem 0.85rem;
  border-radius: var(--radius-control);
  cursor: pointer;
  transition: border-color var(--t-fast) var(--ease-detent), background var(--t-fast) var(--ease-detent);
}
.la-select:hover { border-color: var(--signal); }
.la-select:focus-visible { outline: 2px solid var(--signal); outline-offset: 2px; }
.la-select-wrap::after {
  content: "";
  position: absolute;
  right: 0.75rem;
  width: 7px;
  height: 7px;
  border-right: 1.5px solid var(--signal);
  border-bottom: 1.5px solid var(--signal);
  transform: translateY(-2px) rotate(45deg);
  pointer-events: none;
}
```

### Custom Tactile Toggle / Checkbox
Replace native checkboxes with machined pill/chamfer switches (`role="switch"` or styled `<input type="checkbox">` with `appearance: none`) featuring a glowing/inked active pip and crisp keyboard focus.

### World-Native Search Input & `<dialog>` Drawers
- Embed an in-world search reticle SVG inside the input wrapper + live result counter (`8,016 MATCHING`) in `tabular-nums` mono.
- Style `<dialog>` as an **instrument inspection drawer** with world-tinted backdrop (`color-mix(in oklch, var(--surface-0) 78%, transparent)` + `backdrop-filter: blur(8px)`), `@starting-style` entrance, matching chamfer/hairline frame, and an explicit labeled close button (`ESC ×`).

### Framed Avatars & Identity Chips
Never slap raw rounded squares onto a dark/editorial grid. Give avatars a unified geometric mask matching the world's corner grammar (`2px` or `clip-path` chamfer), a subtle `1px` inner hairline ring, and deterministic monochrome/monogram fallbacks when offline or loading.

---

## 2. World-Native Data Visualization Laws

### Law A: Lock Semantic Signal Roles (Zero Rainbow Charts)
Map at most **4 semantic channels** strictly from the `WORLD_BIBLE`, and NEVER collide the primary chrome/CTA color with a tiny data category:
- **Primary Chrome / Headline / CTA**: World Primary (e.g., Sulfur Yellow `#fcee0a` in dark / Deep Ochre `#8c7300` in light).
- **Channel 1 (Dominant Event / Flow)**: World Signal (e.g., Electric Cyan `#3ce8dc` / Oxidized Teal `#0c6e6e`).
- **Channel 2 (High-Significance Origin / Alert)**: World Beacon (e.g., Vermilion `#e6243a` / `#b82330`).
- **Channel 3 (Secondary Volume)**: Harmonious Cool Steel (`#5b84a8` / `#476682`) — NEVER unmotivated purple or neon green.
- **Channel 4 (Unknown / Residual)**: Muted Substrate Ash (`#5d6875` / `#858b94`).

### Law B: Luminous SVG / Canvas Craft Without Clutter
- **Stacked / Temporal Bar Telemetry**:
  - Give vertical bars subtle vertical gradient luminance (slightly denser glow at the top cap, grounding cleanly to the baseline) + hairline dashed horizontal reference rules (`opacity: 0.14`) + crisp `tabular-nums` mono ticks.
  - On peak bucket, add a direct inline **Peak Callout** (`PEAK · 622 / 02:00 UTC`) rather than forcing hover discovery.
  - Interactive hover illuminates a **vertical laser crosshair** + full **breakdown HUD tooltip** showing total AND exact per-channel counts (`Migrated: 508 · Added: 103 · Unknown: 7 · Born: 4`) + click-to-filter hint.
- **Migration Flow / Sankey Ribbons**:
  - Draw smooth cubic Bézier SVG ribbons with horizontal `<linearGradient>` flowing from source channel tint into the target MITNC beacon rail, with direct right-aligned numeric counts (`3,983 · 86.9%`), interactive hover isolation (dim non-hovered streams to `opacity: 0.22`), and zero hardcoded off-palette hexes!
- **Velocity Sparklines in Tables (`Trending` / `Rankings`)**:
  - When time-series history exists (e.g., `starHistory`), render a crisp inline `72×22px` SVG sparkline with area fade gradient + live terminal node dot so momentum is visible at a single glance.
- **Direct Labeling & Dual-Encoding**:
  - Pair every color encoding with shape/marker + text label (accessible to color-blind readers and legible in print/grayscale).
  - Keep a visible accessible summary or ARIA label on every `<svg>`/`<canvas>` chart.

### Law C: Sub-Page & Table Continuity
- Every route (`Overview`, `Activity`, `Trending`, `Rankings`, `Data`, `About`) shares a cohesive **Atmospheric Chapter Header** (subtle cropped/masked horizon veil + oblique display title + mono telemetry eyebrow + live scan status badge) so switching tabs never feels like leaving an art museum for a spreadsheet.
- Every table across all views (`Repositories`, `Owners`, `Trending`, `Activity`) uses ONE unified header bar (mono tracked uppercase, `1px` world hairline, consistent sort arrows, identical row hover accent bar, identical tabular right-aligned numbers).
