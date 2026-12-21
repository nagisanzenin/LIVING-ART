# The LIVING-ART Framework

> **Inhabit the world. Operate with ease.**

Modern AI coding agents can produce a striking hero section in seconds—and then watch the entire experience collapse thirty pixels below the fold. A painted cyberpunk cityscape gives way to flat `#111319` SaaS boxes, Chart.js violet/mint bars, native operating-system `<select>` menus, inconsistent border radii, and a Light Mode that throws the whole world away for white-and-emerald templates.

We call this failure **The Seam Collapse**.

**LIVING-ART** is a multi-level design and engineering framework for AI agents (Antigravity, Codex, Claude Code, Gemini CLI, Cursor, Windsurf) that treats an interface as an **indivisible living organism**—where every level from narrative premise and bespoke AI-generated artwork down to data charts, micro-telemetry, controls, motion, and dual light/dark polarity operates at the **same tier of craft**.

---

## 1. Theoretical Lineage

LIVING-ART stands on five battle-tested disciplines translated into executable web engineering:

1. **Wholeness Across Scales (*Christopher Alexander — The Nature of Order*)**: A living structure has no "filler zones." Every scale—macro viewport, meso panel, micro 1px hairline and tabular numeral—reinforces the same centers. When macro craft is 10/10 and micro craft is 4/10, the viewer feels the seam instantly.
2. **Form Follows Fiction (*Territory Studio, Cyberpunk 2077, NieR:Automata, Death Stranding*)**: Every chrome border, reticle, tab, and readout answers *what physical medium built this interface*—and never falls back to unstyled OS widgets.
3. **Art-Directed Generative Asset Families (*Gemini / Nano Banana & Codex / GPT-Image*)**: Modern coding agents have native image generation. Instead of pasting one isolated hero rectangle, agents direct a cohesive **5-class asset family** from a single Art Bible prefix (Hero Plate with negative-space safe zone, Matching Polarity Diptych, Seamless Surface Substrate, Atmospheric Chapter Veil, Diegetic Emblems) and melt their perimeters into the DOM via **Zero-Box Bleed** (`mask-image`, edge-void lock, OKLCH palette extraction).
4. **Expressive Yet Honest Data (*Giorgia Lupi, Nadieh Bremer, Edward Tufte*)**: Data visualizations are born inside the artwork's universe—using 3–4 OKLCH-locked semantic channels, direct labeling, inline velocity sparklines, and full-breakdown interactive crosshairs—while keeping every single number inspectable and verifiable.
5. **Invisible Interaction Craft (*Rauno Freiberg, Emil Kowalski, Linear, Stripe Press, Teenage Engineering*)**: Quiet, GPU-composited ambient life paired with decisive `0–160ms` UI detents, interruptible motion, strictly opt-in procedural Web Audio, WCAG 2.2 AA / APCA perceptual contrast over art, and true mobile-native ergonomics.

---

## 2. The 7-Strata Holistic Alignment Model

```
┌─────────────────────────────────────────────────────────────────────────┐
│  STRATUM 1  World Premise & Dual Polarity  (Midnight Rain ↔ Daylight)   │
├─────────────────────────────────────────────────────────────────────────┤
│  STRATUM 2  Art-Directed AI Asset Family   (Hero + Diptych + Texture)   │
├─────────────────────────────────────────────────────────────────────────┤
│  STRATUM 3  Chromatic & Material System    (OKLCH + 1 Corner Grammar)   │
├─────────────────────────────────────────────────────────────────────────┤
│  STRATUM 4  Typographic Voice & Rhythm     (≤3 Voices · Both Themes)    │
├─────────────────────────────────────────────────────────────────────────┤
│  STRATUM 5  World-Native Controls & Views  (Zero Raw OS Chrome)         │
├─────────────────────────────────────────────────────────────────────────┤
│  STRATUM 6  Living Data Visualization      (Luminous SVG/Canvas HUD)    │
├─────────────────────────────────────────────────────────────────────────┤
│  STRATUM 7  Breathing Motion & Opt-In Audio(60fps · Decoupled Pause)    │
└─────────────────────────────────────────────────────────────────────────┘
```

All seven strata are locked simultaneously inside a single **`WORLD_BIBLE`** before a line of UI code is written. Detailed engineering specifications live in [`skills/living-art/references/`](skills/living-art/references/):

- [`strata.md`](skills/living-art/references/strata.md) — The 7-Strata Alignment Model & `WORLD_BIBLE` contract.
- [`image-direction.md`](skills/living-art/references/image-direction.md) — AI Image-Gen Art Direction Playbook (Gemini/Nano Banana + Codex/GPT-Image, safe zones, Zero-Box Bleed, OKLCH extraction).
- [`worlds.md`](skills/living-art/references/worlds.md) + [`worlds.json`](skills/living-art/assets/worlds.json) — 8 complete dual-polarity Living World archetypes with verified WCAG/APCA contrast tokens.
- [`data-and-controls.md`](skills/living-art/references/data-and-controls.md) — World-native charts, Sankey flows, sparklines, tables, and custom controls.
- [`motion-and-atmosphere.md`](skills/living-art/references/motion-and-atmosphere.md) — Unified 3-tier motion grammar, pre-tiled GPU atmosphere, Baseline CSS choreography, and zero-asset procedural Web Audio.
- [`critique.md`](skills/living-art/references/critique.md) — The 6-Gate Holistic Audit & MITNC Pulse before/after anatomy.

---

## 3. Why Image Generation Changes Everything for Web Agents

Traditional CSS design systems had only solid fills, linear gradients, and stock icons. Because Gemini and Codex agents can generate bespoke raster art in seconds, LIVING-ART makes **Image Art Direction** Stratum 2 of the stack:

1. **Prompt for Typography First (Negative-Space Safe Zones)**: Never generate a busy full-frame scene and slap a muddy black box behind your headline. Direct 40–48% of the composition to be calm atmospheric void matching `--surface-0` (`#06080b` in night, `#f1efe8` in daylight).
2. **Solve Light Mode with a Polarity Diptych**: Generate a matched *Overcast Daylight* or *Sunlit Print* companion sharing the exact camera angle and silhouette of the dark hero. Toggling theme transforms the entire world's weather—never collapsing into a generic white dashboard.
3. **Zero-Box Bleed**: Dissolve non-framed image edges with multi-directional `mask-image` gradients and edge-void color locks so photography and illustration emerge organically out of the page substrate.
4. **Extract Tokens from the Paint**: Derive `--surface-1`, `--surface-2`, `--hairline`, and `--glow` directly from the artwork's palette in OKLCH so cards, charts, and modals feel illuminated by the same sky.

---

## 4. Verification Over Vibes

Aesthetic claims are tested against two concrete mechanisms:
1. **Programmatic Seam & Contrast Auditor** (`python3 skills/living-art/scripts/audit_living_art.py`): Verifies every palette pair in `worlds.json` meets WCAG 2.2 AA (`≥ 4.5:1` body, `≥ 3:1` UI/accents) and audits HTML/CSS bundles for raw OS `<select>`, rogue Chart.js/Tailwind colors, `!important` archeology, hardcoded chart `Arial`, missing `tabular-nums`, missing `prefers-reduced-motion`, corner-radius drift, and broken image paths.
2. **Multi-Fold Visual Sweep**: Real rendered browser verification across desktop (`1440×900`) and mobile (`390×844`), in BOTH Dark and Light polarities, across scroll folds (`0%`, `40%`, `85%`), sub-views, and open tooltips/drawers.
