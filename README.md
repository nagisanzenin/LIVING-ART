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
  <em>Flagship transformation of <strong>MITNC Pulse</strong> (live 8,016-repo dataset, refined through LIVING-ART's built-in 2-loop adversarial subagent critique): Midnight Rain ↔ Silver Overcast Daylight oil-impasto diptych, 6-Layer Z-axis depth, wet-specular light-spill substrates, zero <code>!important</code> overrides.</em>
</p>

---

## Built-In Autonomous Critique & Improvement Loop (`v1.1.0`)

Single-pass UI generation suffers from **maker's bias**. LIVING-ART ships two bundled subagents ([`agents/seam-qa-verifier.md`](agents/seam-qa-verifier.md) + [`agents/art-director-critic.md`](agents/art-director-critic.md)) and a deterministic gate evaluator ([`skills/living-art/scripts/critique_loop.py`](skills/living-art/scripts/critique_loop.py)):

1. **Static Audit (`audit_living_art.py`)**: Zero-cost check before opening a browser.
2. **Spawn `seam-qa-verifier`**: Captures live Desktop Dark/Light (`1440×900`), scrolled charts & hover readouts, sub-views, drawers, and Mobile (`390×844`).
3. **Spawn Fresh `art-director-critic`**: Isolated context with zero maker bias; inspects rendered screenshots + optional benchmark reference, scores all 7 strata (`1–10`) under strict anti-inflation ceilings, enforces **Coherence Spread (`max − min ≤ 2.0`)**, and outputs machine-readable `CRITIQUE_REPORT` JSON with P0 blockers and image/UI prescriptions.
4. **Loop Gate (`critique_loop.py evaluate round-*.json`)**: Emits `PASS` (all strata `≥ 8.0`, spread `≤ 2.0`, `0` P0 blockers), `ITERATE`, `STOP_CAP` (default 3 rounds), or `STOP_STAGNATION`.

Full protocol & cross-platform subagent recipes (Antigravity, Claude Code, Codex): [`skills/living-art/references/critique-loop.md`](skills/living-art/references/critique-loop.md).

---

## Mood, Energy & 6-Layer Z-Axis Depth

Technical cleanliness without atmosphere feels dead. LIVING-ART codifies three core artistic pillars in [`skills/living-art/references/mood-energy-layers.md`](skills/living-art/references/mood-energy-layers.md):
- **MOOD (4-Axis Mood Vector)**: Chiaroscuro luminance drama, chromatic temperature, atmospheric air density, and emotional posture locked across both Dark and Light polarities.
- **ENERGY (Voltage → Focus → Pulse → Clarity)**: Symphonic pacing from high-voltage hero impact down to calm analytical clarity—never flat everywhere, never cluttered in the hero safe zone.
- **LAYERS (6-Layer Z-Axis Stack)**: Deep Void & Sky Spill (`L0`) → Impasto Horizon Plates & Reflection Veils (`L1`) → Mid-Air Mist & Safe-Zone Scrim (`L2`) → Wet-Specular Light-Spill Substrates (`L3`) → Crisp Data Signal (`L4`) → Attenuated Foreground Rain, Film Grain & Glass Chrome (`L5`).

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
├── FRAMEWORK.md                           # Full 7-Strata + Mood/Energy/Layers + Critique Loop treatise
├── FAILURE_MODES.md                       # The 10 Seam Collapses + concrete guards
├── agents/
│   ├── art-director-critic.md             # Cold-eye 7-Strata adversarial critic subagent
│   └── seam-qa-verifier.md                # Multi-viewport live browser QA subagent
├── plugin.json · gemini-extension.json    # Antigravity & Gemini CLI manifests
├── .claude-plugin/ · .codex-plugin/       # Claude Code & Codex manifests
├── .agents/plugins/marketplace.json       # Universal Agent Marketplace manifest
├── skills/living-art/
│   ├── SKILL.md                           # Lean progressive-disclosure skill with mandatory critique loop
│   ├── agents/openai.yaml                 # Codex skill UI card
│   ├── assets/worlds.json                 # 8 verified dual-polarity Living Worlds
│   ├── references/                        # strata, mood-energy-layers, image-direction, worlds, data-and-controls, motion-and-atmosphere, critique, critique-loop
│   └── scripts/                           # audit_living_art.py + critique_loop.py
├── rules/                                 # Compiled scoped rules (via scripts/build_rules.py)
├── docs/                                  # Standalone & GitHub Pages MITNC Pulse Living-Art showcase
└── tests/test_living_art.py               # Automated verification suite (6/6 checks)
```

[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE).
