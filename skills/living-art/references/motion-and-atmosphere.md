# Breathing Atmosphere, Motion Physics & Opt-In Audio

A static masterpiece is a poster. **LIVING-ART** feels alive: subtle rain or ambient light drifting at the edge of perception, surfaces responding with physical mass, charts drawing with disciplined energy, and optional procedural soundscapes—while never lagging, nagging, or breaking accessibility.

---

## 1. One Unified Motion Grammar

Never scatter 7 arbitrary `transition: 0.38s ease` strings across CSS. Define **exactly 3 motion tiers** in `:root`:

```css
:root {
  /* Tier 1: Rauno Frequency Law — instant feedback for frequent actions (tabs, filters, hover, keyboard) */
  --t-instant: 90ms;
  --t-fast: 160ms;
  --ease-detent: cubic-bezier(0.16, 1, 0.3, 1);

  /* Tier 2: Spatial choreography — drawers, reveals, chart bars, view switches */
  --t-choreo: 420ms;
  --ease-glide: cubic-bezier(0.22, 1, 0.36, 1);

  /* Tier 3: Expressive spring (Baseline CSS linear()) for hero stamps & active indicators */
  --ease-spring: linear(
    0, 0.009, 0.035 2.1%, 0.141, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%,
    1.017, 1.077, 1.121, 1.149 24.3%, 1.159, 1.163, 1.161, 1.154 29.9%,
    1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991, 0.977 51%, 0.974 53.8%,
    0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1.004 83.8%, 1
  );
}
```

### Hard Motion Engineering Rules
1. **Compositor-Only Loops**: Animate ONLY `transform`, `opacity`, and simple `clip-path`. Never animate `width`, `height`, `top`, `left`, `margin`, `box-shadow`, or `backdrop-filter` blur radius.
2. **Never Fight rAF with CSS Transitions**: If JS updates pointer parallax (`transform: translate3d(...)`) on `pointermove` / `requestAnimationFrame`, interpolate smoothly via damped lerp (`cur += (target - cur) * 0.12`) in JS and set `transition: none` on that transformed element! Adding `transition: transform 0.38s` on top of rAF creates nauseating rubber-band lag.
3. **Zero-Flicker Live Updates**: On periodic data refreshes (e.g., 60s poll), diff incoming records by stable ID (`repoId + sha`) and patch/insert only deltas—NEVER blow away `innerHTML` of the hero or restart KPI count-ups from `0`.
4. **Strict Decoupling of Ambient vs. Interactive Motion**:
   - Pausing ambient atmosphere (`html.ambient-paused` or `@media (prefers-reduced-motion: reduce)`) pauses rain/particles/drift/count-ups ONLY.
   - It MUST NEVER disable `:hover`, `:focus-visible`, active borders, tooltips, or button affordances!

---

## 2. Low-CPU Ambient Micro-Life Patterns

### Pattern A. Film grain for surface texture
Create an inline SVG noise data URI once (`feTurbulence type="fractalNoise" baseFrequency="0.78" numOctaves="3" stitchTiles="stitch"`) and mount it on a fixed `pointer-events: none` overlay at `opacity: 0.035–0.05` (`mix-blend-mode: soft-light` in dark, `multiply` at `0.025` in light). **Never animate the SVG `seed` per frame.**

### Pattern B: Pre-Tiled GPU Rain / Drift Canvas
Instead of redrawing 300 raindrops on `<canvas>` every 16ms:
1. Render 2 depth layers (far fine drizzle + near crisp streaks) ONCE onto offscreen-tiled canvases on init/resize (`280px` & `380px` vertical seamless tiles).
2. Translate the pre-rendered tiles continuously using `Element.animate([{ transform: 'translate3d(0,0,0)' }, { transform: 'translate3d(-dx, dy, 0)' }], { duration, iterations: Infinity })` (100% GPU compositor thread, ~0% CPU!).
3. Auto-pause via `IntersectionObserver` when scrolled off-screen and on `document.visibilitychange`.

### Pattern C: Pointer-Reactive Border Sheen (`pointer: fine` only)
On fine-pointer devices only (`window.matchMedia('(pointer: fine)').matches`), update `--mx` and `--my` relative to a card container to illuminate a subtle `1px` border highlight masked to the border ring (`mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0); mask-composite: exclude;`). Disable cleanly on touch devices (`@media (hover: none)`).

### Pattern D: Baseline Native Scroll & Modal Choreography
- Use `animation-timeline: view()` wrapped in `@supports (animation-timeline: view())` (with clean fallback visibility) for progressive below-the-fold editorial entrance.
- Use `@starting-style` for `<dialog>` / drawer entry transitions so modals materialize seamlessly without JS animation hacks.

---

## 3. Electronic interference and signal loss

Read “static” in context. Film grain changes the surface. Television snow introduces high-frequency speckles. A brief that mentions hacking, digital corruption or broken transmission calls for **recognizable edges that move out of alignment and recover**. If ambiguous, show a single reversible preview on the focal area.

- Start with a visible landmark. Slice a few narrow, uneven horizontal strips from the rendered scene. Offset neighboring strips in opposite directions and separate red and cyan edges within the strips. Keep a sign and its building on the same projection. Recompute the crop after a resize, including mobile background positioning.
- Give one focal number or heading the same timing. Clip decorative, accessibility-hidden copies of its real glyphs. Keep a single readable, selectable source of truth. Update the copies when live data changes. Leave counters alone until they settle. Keep axes, links, tooltips and lower reading surfaces steady.
- Design a short sequence with onset, displacement, partial recovery and complete rest. Use a shared clock, irregular pauses and a cooldown for hover or focus replay. Avoid full-screen flashes. Touch users should reach the action with one tap.
- Cache artwork when decoded and draw only on the few changing frames. Use a local, pointer-transparent overlay. On pause, reduced motion, viewport exit, tab hide or route change, cancel pending work and restore the clean frame. Missing assets or unavailable canvas should leave the ordinary UI usable.

### Worked timing from MITNC Pulse

The approved night skyline and tower share a crop. Seven frames over about 460 ms move strips of the skyline and repository count together, followed by roughly 5–8 seconds of calm. A pointer entering the count replays the effect. The lower cards respond locally. These timings describe one implementation. Choose a quieter cue when the reader needs sustained attention.

### Verify the motion

Capture rest, peak and recovery on desktop and mobile. At peak, trace a real displaced edge and verify the artwork changed along with the text. After recovery, check for stale copies, shifted targets and unexpected layout changes. Interrupt mid-effect with pause, scrolling away and reduced motion. Check that no timer revives it. Verify keyboard focus and navigation with motion off. A hidden canvas can also be a deliberate blank frame, so wait for the sequence to end before asserting cleanup.

## 4. Music and visual rhythm

Give the primary element one restrained pulse of light. Use a smaller change in edge light or color for supporting elements. Keep baselines, cards and controls fixed. A visual beat does not imply a sound effect.

For embedded players, reserve space in the layout and keep controls accessible at narrow widths. Load on opt-in. Check the page with playback active, paused and blocked. Drive a pulse from playback time and a known beat grid when available. Describe BPM-based timing as approximate. Re-align after seeking or buffering. Provide independent control of visual motion and sound.

## 5. Opt-In Procedural Web Audio

Audio transforms an interface into a living space *only* when it is **strictly opt-in, subtle, and immediately stoppable**:
- **Default State**: Always muted (`audioEnabled = false`). Unlock `AudioContext` strictly inside an explicit user click (`Enter with sound` or header audio toggle).
- **Procedural Ambient Bed**: Synthesize rich stereo rain or atmospheric hum directly in Web Audio (e.g., dual-channel leaky-integrator brown + filtered pink/white noise buffer with subtle stereo decorrelation, smoothly ramped via `gain.linearRampToValueAtTime(0.18, now + 1.2)`). Zero external MP3s, zero broken CDN embeds, works 100% offline!
- **Tactile Micro-Clicks (Optional when sound is ON)**: On filter switches, view tabs, and drawer opens, trigger a subtle `24ms` damped sine/bandpass detent (`620Hz -> 90Hz`, peak gain `0.045`) so controls feel like precision hardware switches.
- **Respect & Escape Hatch**: Suspend automatically on `document.hidden` (`visibilitychange`), expose a persistent top-bar mute toggle + `Escape` shortcut, and stop decorative motion under `prefers-reduced-motion: reduce` while keeping audio controls usable.
