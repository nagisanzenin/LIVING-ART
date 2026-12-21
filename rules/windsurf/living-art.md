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

## Use examples as references

Start with the user's main action, the real data and the most important screen size. The bundled demos, screenshots and worked examples illustrate the principles. Choose the composition, hierarchy, copy and interaction model for this project independently. Reuse individual assets only where they fit the new composition. Follow a reference closely when the user explicitly asks for that.

Before settling on a layout, consider a second composition with a different focal point or reading order. Compare how quickly a viewer can answer the primary question and reach the next action on desktop and mobile. Keep the stronger composition. Check the result with long names, actual values, empty or delayed data and a returning visitor. Keep simulated events and placeholder metrics out of live views. Every prominent control should lead to a working action and each chart drill-down should preserve its filters and time range.

## Preserve approved direction

For an iteration, record what the user wants to keep. Preserve the approved viewpoint, gaze, landmark, negative space and reading order when adjusting an effect. Apply all theme and asset requirements below only to the modes in scope. A single-theme brief needs one complete world. Keep the existing art when it already serves the composition.

For motion requests, identify what physically changes. Grain changes texture. Electronic interference briefly displaces parts of the actual picture. Music can modulate light while labels and hit targets stay still. Use the [motion guide](skills/living-art/references/motion-and-atmosphere.md) to choose the effect and verify its recovery. Apply a motif only where it supports the focal hierarchy.

## Mandatory Protocol (Follow in Order)

### 1. Author the World Contract (`WORLD_BIBLE`) Before Writing Code
Before emitting markup or CSS, silently lock two sentences and one 7-Strata contract (see [`references/strata.md`](skills/living-art/references/strata.md) and [`assets/worlds.json`](skills/living-art/assets/worlds.json)):
- *World sentence*: What physical medium, atmosphere, light source, and dual polarity (Dark + Light sibling in the **same** world) define this experience?
- *Utility sentence*: What primary question does the reader answer, and how do they inspect evidence in ≤ 2 interactions?

Never design top-down in CSS patches. Every stratum below inherits tokens from this single contract:
1. **World, Mood, Energy & Dual Polarity** — Lock a 4-axis **Mood Vector** (chiaroscuro, temperature, air density, posture), an **Energy Pacing Curve** (*Voltage Impact → Instrument Focus → Rhythmic Pulse → Analytical Clarity*), and sibling Dark/Light weather states of the *same* world (e.g., *Midnight Rain ↔ Silver Overcast Daylight*), never *"cinematic dark hero + drab/clinical SaaS"*. Read [`references/mood-energy-layers.md`](skills/living-art/references/mood-energy-layers.md).
2. **Art-Directed Image Family** — Leverage your model's native image generation (Gemini / Nano Banana, Codex / GPT-Image) as an in-house art department. Lock ONE **Art Bible Prompt Prefix** (medium, lighting, exact palette, forbidden hues, zero text in image) and generate coordinated families: hero plate with explicit negative-space safe zone, matched polarity diptych, tileable micro-texture substrate, and atmospheric chapter veils. Integrate via **Zero-Box Bleed** (`mask-image` feathers + edge-void lock + blend physics) and derive UI OKLCH tokens directly from the artwork. Read [`references/image-direction.md`](skills/living-art/references/image-direction.md).
3. **Chromatic & Material System** — Build on OKLCH (`color-mix()` / relative color tokens) sampled from the art: Void Canvas → Machined/Textured Substrates → 3–4 locked semantic signal channels. Ban off-world hues (rogue Tailwind purples, legacy emerald/mint leftovers, Recharts rainbows). Lock ONE corner grammar (e.g., chamfered telemetry, razor hairlines, or archival folds) across every surface—zero forgotten rounded pills.
4. **Typographic Voice & Rhythm** — At most 3 locked voices (Display / Reading / Telemetry Mono), identical across ALL routes and BOTH themes. Enforce `font-variant-numeric: tabular-nums` on every metric, chart tick, and table cell.
5. **World-Native Controls & Sub-Page Continuity** — Replace raw OS `<select>`, native checkboxes, plain browser dialogs, and unframed avatar squares with world-native controls. Carry atmospheric headers and material substrate onto every sub-view so navigating off the overview never drops the user out of the world.
6. **Living Data Visualization** — Build charts, flows, sparklines, and rankings from the same universe: luminous SVG/Canvas glyphs, direct inline labeling, full-breakdown tooltips, and cross-filtering links. Read [`references/data-and-controls.md`](skills/living-art/references/data-and-controls.md).
7. **6-Layer Z-Axis Depth, Motion & Opt-In Audio** — Compose across 6 spatial planes (Deep Void → Horizon Plates → Mid-Air Atmosphere → Wet-Specular Light-Spill Substrates → Crisp Focal Signal → Foreground Chrome/Attenuated Rain & Film Grain). Enforce ONE unified motion grammar (`animation-timeline: view()`, `linear()` springs, `0–80ms` for frequent actions), zero-flicker live updates, and strictly opt-in Web Audio soundscapes. Read [`references/mood-energy-layers.md`](skills/living-art/references/mood-energy-layers.md) and [`references/motion-and-atmosphere.md`](skills/living-art/references/motion-and-atmosphere.md).

### 2. Never Cut (Hard Invariants)
- **Contrast over art**: WCAG 2.2 AA (`≥ 4.5:1` body, `≥ 3:1` display/UI) and APCA (`Lc ≥ 60` body) enforced via negative-space safe zones or atmospheric scrims.
- **Motion performance**. Prefer transforms and opacity for continuous motion. Keep custom canvas work local and time-limited. Avoid CSS transitions on transforms driven by pointer rAF.
- **Decoupled reduced-motion**: Pausing ambient atmosphere (`prefers-reduced-motion` or pause toggle) MUST NEVER disable `:hover`, `:focus-visible`, or interactive state feedback.
- **Native ergonomics**: Never hijack scroll inertia or `⌘F`; preserve native `<a>` deep-links, keyboard focus rings (in-world hue), and `≥ 44px` touch targets.
- **Zero AI text inside images**: Typography lives exclusively in crisp DOM/SVG over prompted safe zones.

### 3. Verify & Run the Autonomous Critique Loop Before Shipping (Mandatory)
Never ship a first-pass UI on maker's bias alone. Run a closed-loop critique cycle (see [`references/critique-loop.md`](skills/living-art/references/critique-loop.md)):
1. **Static Gate**: Run [`scripts/audit_living_art.py`](skills/living-art/scripts/audit_living_art.py) against your HTML/CSS bundle (add `--single-theme` for an intentionally single-theme project) and fix every `FAIL` before opening the browser.
2. **Spawn Live Browser QA (`seam-qa-verifier`)**: Capture rendered screenshots across each supported desktop theme (`1440×900`), scrolled chart/table folds (`40%`, `85%`), interactive hover/tooltip/drawer states, sub-views, and Mobile (`390×844`).
3. **Spawn Fresh Cold-Eye Critic (`art-director-critic`)**: In an **isolated subagent context** (never self-grade in your own context!), pass ONLY the `WORLD_BIBLE`, screenshots, and any benchmark reference. Collect its structured `CRITIQUE_REPORT` JSON scoring all 7 strata (`1–10`) with anti-inflation ceilings.
4. **Evaluate & Loop**: Run [`scripts/critique_loop.py`](skills/living-art/scripts/critique_loop.py) (`evaluate round-*.json`).
   - **PASS Gate**: Every stratum `≥ 8.0/10`, **Coherence Spread `max − min ≤ 2.0`**, and **0 P0 blockers**.
   - **ITERATE**: Fix ALL P0 blockers and regenerate weak art assets (never patch muddy/zoomed-out hero art with CSS band-aids!) before re-capturing.
   - **Budget Guard**: Default cap `3` rounds (or stop on stagnation `Δmean < 0.4` over 2 rounds) and report honest residual gaps.

---

## Reference Map (Load Only What You Need)
- [`references/strata.md`](skills/living-art/references/strata.md) — The 7-Strata Alignment Model & `WORLD_BIBLE` template.
- [`references/mood-energy-layers.md`](skills/living-art/references/mood-energy-layers.md) — Setting the **Mood** (4-axis Mood Vector), directing **Energy** (Voltage → Clarity pacing), and building the **6-Layer Z-Axis Stack**.
- [`references/image-direction.md`](skills/living-art/references/image-direction.md) — AI Image-Gen Art Direction Playbook (Cinematic Focal Drama, safe zones, diptychs, Zero-Box Bleed, OKLCH extraction).
- [`references/worlds.md`](skills/living-art/references/worlds.md) + [`assets/worlds.json`](skills/living-art/assets/worlds.json) — 8 complete Dual-Polarity Living World directions & remix rules.
- [`references/data-and-controls.md`](skills/living-art/references/data-and-controls.md) — World-native charts, flows, tables, and zero-default control recipes.
- [`references/motion-and-atmosphere.md`](skills/living-art/references/motion-and-atmosphere.md) — Grain, electronic interference, motion timing, beat sync and opt-in audio.
- [`references/critique.md`](skills/living-art/references/critique.md) — 6-Gate Seam Audit checklist & the MITNC Pulse worked transformation.
- [`references/critique-loop.md`](skills/living-art/references/critique-loop.md) — Autonomous Subagent Critique & Improvement Loop protocol (`seam-qa-verifier` + `art-director-critic` + `critique_loop.py`).
