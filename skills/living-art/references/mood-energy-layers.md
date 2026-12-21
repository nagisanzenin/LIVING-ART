# Setting the Mood, Directing Energy & The 6-Layer Z-Axis Stack

Technical cleanliness alone produces a sterile mockup. What makes a viewer *feel* an interface in the first 300 milliseconds—long before reading a single label—are three artistic forces borrowed from cinematography, illustration, and spatial installation: **Mood**, **Energy**, and **Layers**.

---

## 1. Setting the MOOD (Emotional Air & Lighting Physics)

Mood is NOT "pick dark mode." Mood is the **emotional temperature, light chemistry, and atmospheric density** that every pixel shares. Lock a **4-Axis Mood Vector** inside your `WORLD_BIBLE`:

| Mood Axis | Spectrum | Concrete UI Translation |
|---|---|---|
| **1. Luminance Drama (Chiaroscuro)** | *High-key archival calm* ↔ *Noir velvet void colliding with radiant key light* | Controls shadow depth (`#040609` vs `#141820`), specular top-edge highlights, and halo bloom tightness around hero numerals. |
| **2. Chromatic Temperature** | *Ice-mineral / wet ozone* ↔ *Warm tungsten / sulfur storm / sunlit limestone* | Governs neutral undertones in OKLCH (every gray panel carries 3–6% of the world's sky tint—never dead `#111111` or `#808080`). |
| **3. Atmospheric Density (Air)** | *Crisp vacuum clarity* ↔ *Rain-soaked mist / coastal fog / emulsion grain* | Drives aerial perspective scrims, static film/paper tooth (`0.03–0.045`), horizon reflections, and distant layer softness. |
| **4. Emotional Posture** | *Defiant / nocturnal / urgent* · *Contemplative / archival / serene* · *Surgical / mechanical* | Governs copy brevity, chrome restraint, soundscape texture (distant storm vs paper silence), and micro-interaction crispness. |

**Mood Failure Guard**: Never let Light Mode default into a washed-out beige/olive inversion of Dark Mode. Give Light Mode its own cinematic lighting condition (e.g., *Silver Overcast Coastal Storm* with crisp obsidian ink `#12161d`, electric sulfur accent slashes, and wet graphite spires—not muddy mustard).

---

## 2. Directing ENERGY (Kinetic Voltage & Pacing)

A flat page has uniform energy (`5/10` everywhere), which feels boring. A chaotic page has `10/10` energy everywhere, which feels exhausting. **LIVING-ART** directs energy along two rules:

### Rule A: Kinetic Geometry & Chromatic Voltage
- **High-Energy Worlds** (*Sulfur Nocturne*, *Obsidian Instrument*): Forward-leaning oblique display type (`italic`, tight leading `0.84`), razor-sharp architectural chamfers (`10–12px`), skewed slash glyphs (`////`), high-voltage chromatic contrast (pure `#F6EE0A` sulfur + blazing `#F01E2C` crimson piercing pitch black), diagonal atmospheric vectors (fine rain threads), and sharp `90–150ms` tactile snaps.
- **Calm / Contemplative Worlds** (*Kyoto Herbarium*, *Porcelain Atelier*, *Silver Darkroom*): Generous stillness (≥ 35% breathing void), poised vertical optical serifs, organic watercolor/paper bleeds, slow `420–560ms` unhurried glide eases, and whisper-quiet signal accents.

### Rule B: The Energy Pacing Curve (Symphonic Tension & Release)
Modulate intensity deliberately as the reader scrolls from fold to fold:

```text
Energy
10 │ ████  1. VOLTAGE IMPACT (Hero) — Monumental typography + close-up dramatic art + zero chrome clutter
 8 │      ████  2. INSTRUMENT FOCUS (KPI Rail) — Tight semantic light-spill beams anchoring the transition
 7 │           ████  3. RHYTHMIC PULSE (Charts & Flows) — Luminous bars, crosshair telemetry, living Bezier rivers
 5 │                ████  4. ANALYTICAL CLARITY (Tables & Ledgers) — Calm, scannable air with instant tactile hover sparks
```

**Energy Leak Anti-Pattern**: Gluing extra boxed pills (`+6,749 / 24h`, boxed `SIMULATE`, opaque `WORLD // PAUSE RAIN` box) onto a high-voltage hero shatters its focal charge. Strip hero chrome to the absolute minimum so the colossal numeral and artwork carry 100% of the shockwave.

---

## 3. Constructing LAYERS (The 6-Layer Z-Axis Spatial Stack)

Flat dashboards flatten every surface onto `z = 0`. Living interfaces build **palpable depth through atmospheric perspective and light spill** across six distinct compositing planes:

| Plane | Z-Index | Role & Material Behavior | Engineering Recipe |
|---|---|---|---|
| **L0 — Deep Void & Sky Spill** | `-3` | Infinite ground canvas + ultra-soft colored ambient pools echoing the hero sky | `body::before` fixed multi-radial OKLCH wash (`<= 12%` opacity, strictly in-world hues) |
| **L1 — Narrative & Horizon Plates** | `-2` | Hero diptych plate + dedicated figure-free architectural sub-page banners + bottom wet reflection veil (`horizon-veil.webp`) | Full-bleed `<img>` / masked layer with **Zero-Box Bleed** (`mask-image` bottom/left fade) + JS-damped micro-parallax (`transition: none`) |
| **L2 — Mid-Air Atmosphere** | `-1` | Far-depth rain mist / soft light haze + localized typography safe-zone scrim creating aerial perspective | Pre-tiled GPU canvas far-layer (`0.7px`, `0.07–0.11` alpha) + soft left-edge scrim (`linear-gradient(90deg, var(--scrim-start) 0%, transparent 66%)`) |
| **L3 — Physical Instrument Substrates** | `1–4` | Machined obsidian / archival stone panels that **catch light from above** | Chamfered container + **1px wet-specular top-edge catchline** (`linear-gradient(90deg, transparent, rgba(255,255,255,0.16), transparent)`) + **directional semantic radial light spill** bleeding downward from each card's accent hairline (`30–55%` vertical fade) |
| **L4 — Focal Signal & Living Data** | `5–10` | Colossal hero numbers, luminous gradient SVG bars with bright top caps, glowing 1px Sankey flow filaments, crisp `tabular-nums` tables | Crisp DOM/SVG typography & geometry floating cleanly above Layer 3 with guaranteed WCAG 2.2 AA / APCA contrast |
| **L5 — Foreground Air, Chrome & Depth Drawers** | `40–90` | Near-field delicate rain threads (**attenuated 75% over text safe zones via CSS mask!**), static `0.035` film grain, translucent frosted top bar, elevated chamfered `<dialog>` drawers | Near rain canvas masked away from left text (`mask-image: linear-gradient(90deg, rgba(0,0,0,0.2) 0%, rgba(0,0,0,0.25) 38%, #000 68%)`); `<dialog>::backdrop` depth blur + `@starting-style` rise |

### CSS Recipe: Wet-Specular Top Edge + Semantic Light Spill (Layer 3)
Transform flat `#0d1219` dashboard boxes into living light-catching instruments without heavy drop shadows:
```css
.instrument-panel {
  position: relative;
  background:
    /* 1. Wet specular catchline along the top chamfered rim */
    linear-gradient(180deg, rgba(255, 255, 255, 0.055) 0%, transparent 28%),
    /* 2. Directional ambient light spill from the panel's semantic accent */
    radial-gradient(280px 120px at 14% 0%, var(--panel-spill, var(--signal-dim)), transparent 72%),
    var(--surface-1);
  border: 1px solid var(--hairline);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.07), var(--shadow-elev);
}
```
Now every panel below the fold feels physically illuminated by the exact sky and signals of the hero world above.
