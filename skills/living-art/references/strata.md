# The 7-Strata Holistic Alignment Model

Every interface fails or succeeds across **vertical coherence**. Most AI-generated web pages pour 80% of their craft into Stratum 1–2 (a dramatic hero banner) and let Strata 3–7 collapse into generic framework defaults (`rounded-xl`, stock Recharts rainbow hues, native OS `<select>`, flat SaaS tables).

LIVING-ART eliminates **The Seam Collapse** by locking all seven vertical strata to one immutable **World Contract (`WORLD_BIBLE`)** before writing markup or CSS.

---

## The 7 Vertical Strata

| Stratum | Question It Answers | Failure Symptom When Unaligned |
|---|---|---|
| **1. World Premise & Dual Polarity** | What physical medium, atmosphere, and light source govern this experience in *both* Dark and Light modes? | Pitch-black cinematic hero paired with a clinical white/emerald SaaS light mode. |
| **2. Art-Directed Image Family** | What coordinated set of generated plates, textures, and veils anchor the world—and how do their edges dissolve into the DOM? | One isolated hero rectangle floating above a void; zero art presence on sub-pages or dividers. |
| **3. Chromatic & Material System** | How do Void, Substrate, Hairline, and 3–4 Semantic Signal channels derive from the artwork in OKLCH—and what single corner/edge grammar governs all boxes? | Rogue Tailwind purples, legacy green focus rings, mixed `2px`/`6px`/`14px`/`24px` radii, flat `#111` rectangles. |
| **4. Typographic Voice & Rhythm** | Which ≤ 3 font voices (Display / Reading / Telemetry Mono) speak consistently across *every* route and *both* themes? | KPI numbers using Display Italic on Overview but system sans on Trending; `th` switching fonts between dark and light mode. |
| **5. World-Native Controls & Sub-Page Continuity** | How do selects, checkboxes, search bars, dialogs, avatars, and sub-page headers embody the world's physical craft? | Raw OS dropdown arrows, default browser checkboxes, unstyled modal backdrops, sub-pages dropping into plain black voids. |
| **6. Living Data Visualization** | How do charts, flows, sparklines, and rankings emerge from the exact same instrument panel as the hero? | Default Chart.js/Recharts palettes, detached legends, aggregate-only tooltips hiding category breakdowns. |
| **7. Breathing Atmosphere, Motion & Opt-In Audio** | What single physics curve, low-CPU ambient life, and optional tactile sound make the page feel alive without hurting 60fps or ergonomics? | 7 clashing easing curves, parallax CSS transition fighting rAF, "Pause ambient" breaking hover states, polling refreshes restarting counters. |

---

## Mandatory Pre-Code Artifact: The `WORLD_BIBLE`

Write this concise contract (in your planning notes or top CSS comment block) before generating assets or writing code:

```yaml
world_bible:
  name: "Sulfur Nocturne"
  premise: "Rain-drenched industrial telemetry observatory carved from matte basalt and lit by sulfur storm light"
  dual_polarity:
    dark: "Midnight Rain — obsidian void (#06080b), sulfur-yellow primary (#fcee0a), rain-cyan signal (#3ce8dc), vermilion beacon (#e6243a)"
    light: "Overcast Daylight — warm alabaster mist (#f1efe8), deep graphite ink (#12161d), weathered ochre brass (#947d00), oxidized teal (#0c6e6e), vermilion ink (#b82330)"
  art_bible_prefix: "Painterly atmospheric concept art, subtle 35mm film grain, matte dark steel & mist, locked sulfur/cyan/vermilion triad, ZERO purple/magenta/mint, ZERO text or UI chrome"
  asset_family:
    - "hero-night (16:9, left 44% quiet #06080b safe zone)"
    - "hero-day (16:9, left 44% quiet #f1efe8 safe zone)"
    - "horizon-veil (16:9, top & bottom 35% fade to #06080b)"
    - "substrate-dark (1:1 tileable anodized basalt micro-grain)"
  corner_grammar: "Chamfered 8px-12px architectural bevel on primary containers/CTAs; crisp 2px technical edges on dense cells; zero soft 12px+ SaaS pills"
  typography:
    display: "Barlow Condensed ExtraBold Italic (headlines, hero counts, KPIs, section titles)"
    reading: "Space Grotesk / system geometric sans (prose, repo names, body)"
    telemetry: "JetBrains Mono / IBM Plex Mono (eyebrows, units, ticks, table headers, badges — BOTH themes)"
  semantic_channels:
    primary_chrome: "sulfur / deep ochre (hero total, active nav, primary CTA ONLY — never reused for minor chart categories)"
    signal_a_migrated: "electric cyan / oxidized teal"
    signal_b_born: "vermilion crimson (reclaiming the hero's signature crimson accent)"
    signal_c_added: "steel slate-ice (harmonious cool companion, zero violet)"
    signal_d_unknown: "muted ash"
  motion_grammar:
    detent: "cubic-bezier(0.16, 1, 0.3, 1) — 160ms UI response, 0-60ms frequent toggles"
    reveal: "cubic-bezier(0.22, 1, 0.36, 1) — 420ms scroll/view choreography"
    ambient: "compositor-only GPU rain/drift; strictly decoupled from interactive :hover/:focus"
    audio: "muted by default; opt-in procedural rain + 25ms tactile micro-clicks"
```

---

## Horizontal Alignment Check: Christopher Alexander's Scale Principle

A living interface has **no dead scale**. Inspect the page at three zoom levels:
1. **Macro (Viewport — 100%)**: Does the eye read one unmistakable focal hierarchy (`Hero Count -> KPI Telemetry -> Living Visualizations -> Inspectable Feed`) with deliberate breathing void?
2. **Meso (Component — 400px)**: Does a single card, chart panel, filter bar, or modal carry the exact same lighting polarity, substrate texture, border hairline, and chamfer geometry as the hero?
3. **Micro (Detail — 24px)**: Do focus rings, arrow icons (`->` internal vs `↗` external), `tabular-nums`, status pips, custom `<select>` chevrons, and scrollbars feel forged in the same studio?

If Macro is 10/10 and Micro is 4/10, the viewer experiences the whole interface as 5/10. Raise every stratum together or simplify the premise until all seven match.
