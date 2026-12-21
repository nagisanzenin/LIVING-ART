# The 6-Gate Holistic Seam Audit & Worked Case Study

Never assume a page is cohesive because the hero looks impressive. Run both the **programmatic seam auditor** (`python3 skills/living-art/scripts/audit_living_art.py <path>`) and the **visual multi-fold sweep** before shipping.

---

## The 6 Pass/Fail Holistic Gates

| Gate | Automated Check (`audit_living_art.py`) | Visual / Browser Verification |
|---|---|---|
| **1. Palette & Tonal Lock** | Flags rogue off-world hexes (Chart.js/Recharts defaults `#8884d8`, `#82ca9d`, `#36a2eb`, `#ff6384`, Tailwind indigo/violet leaks), excessive `!important` (> 2), and checks WCAG/APCA contrast ratios in `worlds.json`. | Verify hero art perimeter melts into background (`Zero-Box Bleed`) with no harsh edge rectangle; inspect both Dark and Light polarities. |
| **2. Typography Voice Lock** | Checks `tabular-nums` presence, flags hardcoded `Arial` inside chart SVG CSS, and limits distinct `font-family` declarations (`<= 3` roles). | Verify loaded web fonts (`document.fonts.ready`), identical font voice across Overview, Trending, Rankings, and Light/Dark toggle. |
| **3. Zero-Default Controls & Corner Grammar** | Flags unstyled `<select>` without `appearance: none`, raw checkboxes, and contradictory mixed border-radius families (`14px`/`24px` SaaS pills mixed into sharp/chamfered worlds). | Inspect every dropdown, search box, switch, modal dialog, and avatar frame in desktop + mobile screenshots. |
| **4. Cross-Fold & Sub-Page Continuity** | Confirms shared CSS custom-property token architecture across views and no inline style hardcoding of chart colors. | Capture & inspect screenshots at `0%` (Hero), `35%` (KPIs + Charts), `75%` (Tables + Flows), `100%` (Footer), plus 2 sub-views and 1 open drawer/tooltip. |
| **5. Contrast & Readability Over Art** | Verifies all token pairs pass WCAG AA (`>= 4.5:1` body, `>= 3:1` UI/display) and APCA (`Lc >= 60`). | Check text over hero negative-space safe zones, chart labels, pill badges, and Light-mode logo/header contrast. |
| **6. Motion, Perf & Responsive Ergonomics** | Checks `@media (prefers-reduced-motion: reduce)` presence, flags CSS `transition: transform` colliding with parallax hooks, checks lazy/async image attributes, and verifies zero broken local asset refs. | Verify `scrollWidth <= innerWidth` at `390×844` (mobile) and `1440×900` (desktop); toggle "Pause atmosphere" and verify hover states still work; verify zero console errors. |

---

## MITNC Pulse in production

The approved dark-only design kept the distant skyline, the character’s gaze toward the tower and the existing palette. It used short bursts of signal interference, steady reading surfaces and an inline opt-in player. See the [motion guide](./motion-and-atmosphere.md) for timing and QA.

## Earlier MITNC Pulse concept study

This alternative explores a paired day and night design. Its assets, palette and audio choices are examples.

A surgical before/after audit of `mitncpulse.dev` (real snapshot: `8,016` active repos, `135,658` stars, `4,582` migrated, `117` born):

| Seam Detected in Original `mitnc-pulse` | Root Cause | LIVING-ART Resolution (`Sulfur Nocturne`) |
|---|---|---|
| **1. Hero-to-SaaS Cliff** | Painterly `skyline.webp` hero stopped at a hard bar; flat `#111319` boxes & plain tables sat below. | Generated a **4-asset family** from one Art Bible: `hero-night` + `hero-day` + `horizon-veil` + `substrate-dark` tileable basalt grain; dissolved hero edges with `mask-image` bleed and carried subtle horizon reflections + basalt substrate into every panel and sub-page header. |
| **2. Palette Leakage & Abandoned Crimson** | `style.css` + `night.css` accumulated 4 layers (14 `!important`); purple `#8364c4` & legacy mint `#6ad9b5`/`#87f6ce` leaked into charts, Sankey, focus rings, modal backdrop, and share cards; hero crimson was abandoned; `#fcee0a` collided across CTA + `Born` (1.5%). | Single clean OKLCH token system with **zero `!important`**: Sulfur Yellow (`#fcee0a`) reserved strictly for primary chrome/hero totals; Electric Cyan (`#3ce8dc`) = Migrated; **Reclaimed Vermilion Crimson (`#e6243a`)** = Born MITNC; Cool Slate-Ice (`#638db2`) = Added; Ash = Unknown. |
| **3. Broken Light Mode** | Toggling light mode kept the pitch-black cyberpunk night hero over a white/emerald SaaS dashboard (`1.1:1` yellow logo on white). | Generated a matching **Overcast Daylight Diptych (`hero-day`)** with pale alabaster mist `#f1efe8`, graphite ink, weathered ochre-brass `#8c7300`, oxidized teal `#0c6e6e`, and vermilion ink—turning Light Mode into the same city by misty daylight with full `>= 7:1` legibility. |
| **4. Typography Fragmentation** | 4 mixed stacks (`barlow.woff2`, system sans on Trending KPIs, dual monospace, `12px Arial` in SVG charts); `th` changed fonts between light/dark. | Locked 3 consistent voices across EVERY route and BOTH themes: `Barlow Condensed` (Display/KPIs), `Space Grotesk` (Reading), `JetBrains Mono` (Telemetry/Headers/Ticks, `tabular-nums`). |
| **5. Raw Native Controls & Mixed Corners** | Unstyled `<select>` dropdowns, raw checkboxes, emerald modal backdrop, mixed `2px`/`6px`/`7px`/`24px` radii. | Custom world-native selects (`appearance: none` + cyan chevron), machined toggle switches, chamfered inspection drawer (`@starting-style`), unified `10px` chamfered frames + `2px` data cells, framed chamfer avatars. |
| **6. Flat Data Viz & Unused Momentum** | Aggregate-only yellow tooltip, off-palette Sankey, plain Trending table ignoring `starHistory`. | Luminous vertical-gradient SVG bar chart with laser crosshair, full per-category breakdown HUD, direct peak annotation; interactive hover-isolated Bezier migration flow ribbons; inline `starHistory` velocity sparklines in Trending. |
| **7. Conflicting Motion & Frozen Hovers** | CSS `transition: transform 0.38s` fought rAF parallax; `Pause rain` broke all table/card hovers; 60s poll reset counters. | Unified 3-tier motion tokens, smooth JS damped parallax with zero CSS transform fight, decoupled ambient pause (hovers always live), and opt-in procedural Web Audio rain + subtle tactile switch detents. |
