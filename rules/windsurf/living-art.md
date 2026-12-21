---
trigger: model_decision
description: "Holistic UI/UX art-direction and engineering framework for crafting living, breathing, top-tier web experiences where every design stratum—from bespoke AI-generated art plates to surfaces, typography, controls, data visualizations, motion, and dual light/dark polarity—harmonizes at the same craft level. Activate when designing, building, or redesigning web pages, dashboards, interactive stories, or web applications where aesthetic coherence and pleasure to browse matter."
---

<!-- Generated from skills/living-art/SKILL.md via scripts/build_rules.py — do not hand-edit. -->

> Scope: Apply these rules when designing, building, styling, or auditing web UI/UX, dashboards, and interactive pages.

# LIVING-ART

> **Inhabit the world. Operate with ease.**

Two independent pass/fail gates govern every interface:
1. **Inhabit**: Every pixel from the hero art plate down to the deepest `<select>`, chart bar, table row, modal, and light/dark switch belongs to **one indivisible, living artistic world** at the same tier of craft.
2. **Operate**: Every number is inspectable, every reading surface passes perceptual contrast, motion stays 60fps and interruptible, mobile feels native, and reduced-motion never breaks usability.

A gorgeous artwork that lags or hides data fails. A fast, clean SaaS grid bolted beneath a cinematic hero fails even harder (**The Seam Collapse**).

---

## Mandatory Protocol (Follow in Order)

### 1. Author the World Contract (`WORLD_BIBLE`) Before Writing Code
Before emitting markup or CSS, silently lock two sentences and one 7-Strata contract (see [`references/strata.md`](skills/living-art/references/strata.md) and [`assets/worlds.json`](skills/living-art/assets/worlds.json)):
- *World sentence*: What physical medium, atmosphere, light source, and dual polarity (Dark + Light sibling in the **same** world) define this experience?
- *Utility sentence*: What primary question does the reader answer, and how do they inspect evidence in ≤ 2 interactions?

Never design top-down in CSS patches. Every stratum below inherits tokens from this single contract:
1. **World & Dual Polarity** — Dark and Light modes are sibling weather/lighting states of the *same* world (e.g., *Midnight Rain ↔ Overcast Daylight*), never *"cinematic dark hero + clinical white SaaS"*.
2. **Art-Directed Image Family** — Leverage your model's native image generation (Gemini / Nano Banana, Codex / GPT-Image) as an in-house art department. Lock ONE **Art Bible Prompt Prefix** (medium, lighting, exact palette, forbidden hues, zero text in image) and generate coordinated families: hero plate with explicit negative-space safe zone, matched polarity diptych, tileable micro-texture substrate, and atmospheric chapter veils. Integrate via **Zero-Box Bleed** (`mask-image` feathers + edge-void lock + blend physics) and derive UI OKLCH tokens directly from the artwork. Read [`references/image-direction.md`](skills/living-art/references/image-direction.md).
3. **Chromatic & Material System** — Build on OKLCH (`color-mix()` / relative color tokens) sampled from the art: Void Canvas → Machined/Textured Substrates → 3–4 locked semantic signal channels. Ban off-world hues (rogue Tailwind purples, legacy emerald/mint leftovers, Recharts rainbows). Lock ONE corner grammar (e.g., chamfered telemetry, razor hairlines, or archival folds) across every surface—zero forgotten rounded pills.
4. **Typographic Voice & Rhythm** — At most 3 locked voices (Display / Reading / Telemetry Mono), identical across ALL routes and BOTH themes. Enforce `font-variant-numeric: tabular-nums` on every metric, chart tick, and table cell.
5. **World-Native Controls & Sub-Page Continuity** — Replace raw OS `<select>`, native checkboxes, plain browser dialogs, and unframed avatar squares with world-native controls. Carry atmospheric headers and material substrate onto every sub-view so navigating off the overview never drops the user out of the world.
6. **Living Data Visualization** — Build charts, flows, sparklines, and rankings from the same universe: luminous SVG/Canvas glyphs, direct inline labeling, full-breakdown tooltips, and cross-filtering links. Read [`references/data-and-controls.md`](skills/living-art/references/data-and-controls.md).
7. **Breathing Atmosphere, Motion & Opt-In Audio** — Static zero-CPU SVG film grain, GPU-composited ambient drift/rain, ONE unified motion grammar (`animation-timeline: view()`, `linear()` springs, `0–80ms` for frequent actions), zero-flicker live updates, and strictly opt-in Web Audio soundscapes. Read [`references/motion-and-atmosphere.md`](skills/living-art/references/motion-and-atmosphere.md).

### 2. Never Cut (Hard Invariants)
- **Contrast over art**: WCAG 2.2 AA (`≥ 4.5:1` body, `≥ 3:1` display/UI) and APCA (`Lc ≥ 60` body) enforced via negative-space safe zones or atmospheric scrims.
- **Compositor-only motion**: Animate `transform`, `opacity`, and `clip-path` only; never fight `pointermove` rAF with CSS `transition: transform`.
- **Decoupled reduced-motion**: Pausing ambient atmosphere (`prefers-reduced-motion` or pause toggle) MUST NEVER disable `:hover`, `:focus-visible`, or interactive state feedback.
- **Native ergonomics**: Never hijack scroll inertia or `⌘F`; preserve native `<a>` deep-links, keyboard focus rings (in-world hue), and `≥ 44px` touch targets.
- **Zero AI text inside images**: Typography lives exclusively in crisp DOM/SVG over prompted safe zones.

### 3. Verify All 6 Holistic Gates Before Shipping
Run [`scripts/audit_living_art.py`](skills/living-art/scripts/audit_living_art.py) against your HTML/CSS bundle AND visually inspect rendered desktop + mobile + light + dark screenshots across folds (`0%`, `40%`, `85%`, modal/tooltip open) using [`references/critique.md`](skills/living-art/references/critique.md). Fix every seam before presenting to the user.

---

## Reference Map (Load Only What You Need)
- [`references/strata.md`](skills/living-art/references/strata.md) — The 7-Strata Alignment Model & `WORLD_BIBLE` template.
- [`references/image-direction.md`](skills/living-art/references/image-direction.md) — AI Image-Gen Art Direction Playbook (Gemini/Codex prompting, safe zones, diptychs, Zero-Box Bleed, OKLCH extraction).
- [`references/worlds.md`](skills/living-art/references/worlds.md) + [`assets/worlds.json`](skills/living-art/assets/worlds.json) — 8 complete Dual-Polarity Living World directions & remix rules.
- [`references/data-and-controls.md`](skills/living-art/references/data-and-controls.md) — World-native charts, flows, tables, and zero-default control recipes.
- [`references/motion-and-atmosphere.md`](skills/living-art/references/motion-and-atmosphere.md) — 2025–2026 motion choreography, ambient canvases, and procedural Web Audio.
- [`references/critique.md`](skills/living-art/references/critique.md) — 6-Gate Seam Audit checklist & the MITNC Pulse worked transformation.
