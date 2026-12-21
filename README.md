# LIVING-ART

**Holistic UI/UX art-direction and engineering framework for AI coding agents.**

> **Inhabit the world. Operate with ease.**

Most AI-built interfaces suffer from **The Seam Collapse**: a dramatic hero banner followed immediately by flat dark-mode SaaS cards, stock Chart.js violet/mint palettes, raw operating-system `<select>` menus, mixed border radii, and a Light Mode that throws the entire world away for generic white templates.

**LIVING-ART** turns coding agents (Antigravity, Codex, Claude Code, Gemini CLI, Cursor, Windsurf) into a unified art department and design-engineering team—aligning all **7 vertical strata** from bespoke AI-generated art families down to every chart bar, custom dropdown, sparkline, motion curve, and daylight/night polarity.

<p align="center">
  <img src="assets/showcase/overview-dark.webp" alt="MITNC Pulse Living-Art Edition — Midnight Rain polarity" width="49%" />
  <img src="assets/showcase/overview-light.webp" alt="MITNC Pulse Living-Art Edition — Overcast Daylight polarity" width="49%" />
</p>
<p align="center">
  <em>Flagship transformation of <strong>MITNC Pulse</strong> (live 8,016-repo dataset): Midnight Rain ↔ Overcast Daylight dual-polarity diptych, Zero-Box Bleed hero plates generated with Nano Banana, unified chamfered telemetry rail, zero <code>!important</code> overrides.</em>
</p>

---

## Live Interactive Showcase

Open [**`docs/index.html`**](docs/index.html) offline or visit the live GitHub Pages build at [**`nagisanzenin.github.io/LIVING-ART`**](https://nagisanzenin.github.io/LIVING-ART/) to explore:
- **Dual-Polarity World Switcher (`Midnight Rain ↔ Overcast Daylight`)**: Swaps matched AI-generated hero plates, rain chemistry, surface tones, charts, Sankey flows, and adaptive brand contrast simultaneously.
- **Luminous Temporal Telemetry + Hover-Isolated Bezier Migration Flows**: Full 4-channel breakdown HUD with unobstructed peak callout (`PEAK · 622`) and interactive license filtering.
- **Sub-Page Atmospheric Continuity**: Cropped skyline chapter headers, consistent Barlow Condensed KPIs, inline `starHistory` velocity sparklines, custom `appearance: none` controls, and chamfered `<dialog>` commit inspector.
- **Opt-In Procedural Web Audio + Pre-Tiled GPU Rain**: Zero external audio files, decoupled ambient pause (never breaks hover states), and zero-flicker live scan simulation.

<p align="center">
  <img src="assets/showcase/charts-dark.webp" alt="Adoption Activity 4-channel crosshair HUD and Bezier License Exodus Sankey" width="49%" />
  <img src="assets/showcase/trending-dark.webp" alt="Trending Momentum view with atmospheric chapter banner and velocity sparklines" width="49%" />
</p>

---

## The 7-Strata Holistic Alignment Model

Before writing markup or CSS, the agent locks one immutable **`WORLD_BIBLE`** governing all seven vertical strata at the same craft tier:

| Stratum | Focus | What It Eliminates |
|---|---|---|
| **1. World Premise & Dual Polarity** | Physical medium, atmosphere, and sibling Light/Dark states of the *same* world | Split-personality "cinematic dark hero + white emerald SaaS light mode" |
| **2. Art-Directed AI Asset Family** | Shared Art Bible prompt prefix for Gemini (Nano Banana) & Codex (GPT-Image): Hero with negative-space safe zone, Polarity Diptych, Tileable Substrate, Chapter Veils + **Zero-Box Bleed** | Isolated rectangular hero posters, garbled AI text inside images, blank sub-page voids |
| **3. Chromatic & Material System** | OKLCH tokens sampled directly from the artwork; strict 3–4 semantic data channels; ONE corner grammar | CSS archeology (`!important` piles), Chart.js/Tailwind purple/mint leaks, CTA-data hue collisions, mixed radii |
| **4. Typographic Voice & Rhythm** | At most 3 locked font voices across ALL routes and BOTH themes + universal `tabular-nums` | System-sans KPI drift on sub-pages, hardcoded `12px Arial` in SVG charts, theme-swapping table fonts |
| **5. World-Native Controls & Views** | Custom `<select>`, machined switches, chamfered `<dialog>` drawers, framed monograms, unified table headers | Raw OS dropdowns, browser checkboxes, grey rounded avatar boxes, inconsistent sub-tab tables |
| **6. Living Data Visualization** | Luminous gradient SVG/Canvas glyphs, direct peak annotations, full-breakdown crosshairs, hover-isolated flows, inline sparklines | Generic rainbow charts, aggregate-only tooltips, detached legends, unused time-series data |
| **7. Breathing Motion & Opt-In Audio** | Static zero-CPU SVG grain, pre-tiled GPU ambient loops, unified 3-tier easing, decoupled pause, zero-flicker live diffs, procedural Web Audio | Parallax transition fighting, "Pause rain" breaking hover affordances, polling refreshes restarting counters |

Read the complete treatise in [**`FRAMEWORK.md`**](FRAMEWORK.md) and the 10 documented seam failure modes in [**`FAILURE_MODES.md`**](FAILURE_MODES.md).

---

## 8 Verified Dual-Polarity Living Worlds

[`skills/living-art/assets/worlds.json`](skills/living-art/assets/worlds.json) ships **8 complete, machine-verified dual-polarity worlds** (16 full themes × 10 strict WCAG 2.2 AA contrast invariants each):

1. **`sulfur-nocturne`** — *Midnight Rain ↔ Overcast Daylight* (Industrial Rain Telemetry)
2. **`silver-darkroom`** — *Safelight Darkroom ↔ Contact Sheet Print* (Archival Monograph)
3. **`kyoto-herbarium`** — *Moonlit Cedar ↔ Sunlit Washi* (Botanical Ink Atlas)
4. **`brass-observatory`** — *Midnight Dome ↔ Engraved Star Atlas* (Celestial Telemetry)
5. **`obsidian-instrument`** — *Anodized Carbon ↔ Brushed Aluminum* (Hardware Faceplate)
6. **`porcelain-atelier`** — *Kiln Twilight ↔ Glazed Porcelain* (Daylight Gallery)
7. **`terracotta-folio`** — *Dusk Travertine ↔ Sunlit Travertine* (Architectural Ledger)
8. **`glacial-optics`** — *Polar Night ↔ Glacial Overcast* (Nordic Cryo-Telemetry)

---

## Programmatic Seam & Contrast Auditor

Run the stdlib-only verifier against any HTML/CSS bundle or `worlds.json`:

```bash
# Verify WCAG 2.2 AA contrast across all 8 dual-polarity Living Worlds
python3 skills/living-art/scripts/audit_living_art.py --check-worlds

# Run the 6-Gate Seam Audit on any webpage or directory
python3 skills/living-art/scripts/audit_living_art.py docs/index.html

# Run full test suite (manifests, rules parity, worlds contrast, showcase audit)
python3 -m unittest discover -s tests -v
```

---

## Install (Universal Multi-Platform Plugin & Skill)

| Platform | Command / Setup |
|---|---|
| **Antigravity** | `agy plugin install https://github.com/nagisanzenin/LIVING-ART` |
| **Claude Code** | `claude plugin marketplace add nagisanzenin/LIVING-ART` → `claude plugin install living-art@living-art` |
| **Codex** | `codex plugin marketplace add nagisanzenin/LIVING-ART` → `codex plugin add living-art@living-art` |
| **Gemini CLI** | `gemini extensions install https://github.com/nagisanzenin/LIVING-ART` |
| **Cursor · Windsurf · Cline · Copilot · Kiro** | Copy the scoped file from [`rules/`](rules/) into the platform's rules directory |
| **AGENTS.md hosts (OpenCode, Amp, Goose, Jules)** | Append [`rules/AGENTS.md`](rules/AGENTS.md) |

---

## Repository Map

```text
LIVING-ART/
├── FRAMEWORK.md                           # Full 7-Strata treatise & AI Image-Gen pipeline
├── FAILURE_MODES.md                       # The 10 Seam Collapses + concrete guards
├── plugin.json · gemini-extension.json    # Antigravity & Gemini CLI manifests
├── .claude-plugin/ · .codex-plugin/       # Claude Code & Codex manifests
├── .agents/plugins/marketplace.json       # Universal Agent Marketplace manifest
├── skills/living-art/
│   ├── SKILL.md                           # Lean progressive-disclosure skill
│   ├── agents/openai.yaml                 # Codex skill UI card
│   ├── assets/worlds.json                 # 8 verified dual-polarity Living Worlds
│   ├── references/                        # strata, image-direction, worlds, data-and-controls, motion-and-atmosphere, critique
│   └── scripts/audit_living_art.py        # Automated 6-gate seam & WCAG contrast auditor
├── rules/                                 # Compiled scoped rules (via scripts/build_rules.py)
├── docs/                                  # Standalone & GitHub Pages MITNC Pulse Living-Art showcase
└── tests/test_living_art.py               # Automated verification suite
```

[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE).
