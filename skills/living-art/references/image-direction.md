# AI Image-Generation Art Direction Playbook

Modern coding agents—both **Gemini (Nano Banana)** and **Codex (GPT-Image)**—possess native image generation. Used lazily, AI images look like pasted posters sitting awkwardly on top of Bootstrap/Tailwind cards. Used as a **studio art department**, image generation transforms a web page into a living, physical world.

---

## 1. The Shared Art Bible Prompt Prefix

Never prompt images ad-hoc one by one. Lock a reusable **Art Bible Prefix** in your `WORLD_BIBLE` and prepend it to EVERY asset generated for the project:

```text
[MEDIUM & TEXTURE]: Painterly atmospheric concept illustration, subtle 35mm cinema film grain, matte tactile brushwork
[LIGHTING & ATMOSPHERE]: Overcast storm diffusion from upper-right, wet ambient bounce
[LOCKED PALETTE]: Obsidian #06080b, Sulfur #e8d80e, Electric Cyan #3ce8dc, Vermilion #e6243a
[FORBIDDEN HUES]: STRICTLY NO purple, NO violet, NO magenta, NO pastel pink, NO neon lime
[HARD NEGATIVE CONSTRAINTS]: Zero text, zero letters, zero numbers, zero logos, zero UI boxes, zero frames, zero watermarks
```

### Model-Specific Craft Tips
- **Gemini / Nano Banana**: Excels at atmospheric painting, lighting continuity, and multi-asset style locking when you feed the hero plate back as a style reference for sibling plates or daylight diptychs.
- **Codex / GPT-Image**: Excels at strict compositional geometry, clean architectural layouts, and transparent PNG emblems/ornaments when negative-space proportions are specified in percentages.
- **In both models**: Always specify **exact aspect ratio** matching the target CSS container (`16:9`, `21:9`, `4:5`, `1:1`) so `object-fit: cover` never decapitates subjects or clips negative-space zones.

---

## 2. The 5 World-Anchored Asset Classes

Generate a coordinated **Asset Family**, not a solitary hero banner:

| Asset Class | Role in UI | Prompting Invariant |
|---|---|---|
| **1. Hero Anchor Plate** | Primary viewport world anchor | Prompt an explicit **40–48% quiet negative-space safe zone** on the typography side fading cleanly to the exact canvas hex (`#06080b` or `#f1efe8`), plus a bottom 14% fade to the same void hex. |
| **2. Polarity Diptych Plate** | Matching Light/Dark sibling world | Keep the **exact same camera angle, architecture, and subject silhouette**, shifting weather/light (e.g., *Midnight Rain* -> *Overcast Coastal Daylight*). Eliminates broken light mode forever. |
| **3. Seamless Micro-Texture** | Tactile substrate for cards, sidebars, tables | Prompt *"100% flat even overhead diffused studio lighting, seamless tileable surface, zero vignette, zero directional shadow, tight low luminance range"*. Apply at `opacity: 0.08–0.18` or `background-blend-mode: soft-light`. |
| **4. Atmospheric Chapter Veil** | Sub-page headers & mid-page section bridges | Prompt *"ultra-calm low-contrast panoramic horizon mist/reflections; top 35% and bottom 35% fade cleanly to pure canvas void hex; zero people or busy foreground"*. Keeps deep sections inside the world. |
| **5. Diegetic Emblems & Spot Plates** | Empty states, awards, chapter markers, stamps | Pure black or pure white silhouette ground designed for `mix-blend-mode: screen` (dark) or `multiply` (light) so zero rectangular box ever appears. |

---

## 3. Seamless Edge Integration ("Zero-Box Bleed")

Never let an atmospheric generated image terminate in a hard rectangular edge unless it is deliberately framed as a gallery print with caption and mat.

### Technique A: Multi-Directional `mask-image` Feathering
Stop full opacity around `64–72%` to avoid visible gradient banding:
```css
.hero-art {
  -webkit-mask-image:
    linear-gradient(to bottom, #000 0%, #000 70%, transparent 100%),
    linear-gradient(to right, transparent 0%, #000 22%, #000 100%);
  -webkit-mask-composite: source-in;
  mask-image:
    linear-gradient(to bottom, #000 0%, #000 70%, transparent 100%),
    linear-gradient(to right, transparent 0%, #000 22%, #000 100%);
  mask-composite: intersect;
}
```

### Technique B: Physical Blend Modes by Polarity
- **Dark worlds**: `mix-blend-mode: screen` or `lighten` melts dark perimeters seamlessly into obsidian voids; tileable textures at `mix-blend-mode: soft-light` (`opacity: 0.12`) impart real surface grain without crushing contrast.
- **Light / paper worlds**: `mix-blend-mode: multiply` prints ink, watercolor, or overcast mist directly *into* warm rag paper substrates.

### Technique C: Artwork-to-Token Pipeline (OKLCH)
Sample the dominant void, primary accent, and secondary atmospheric accent straight from your generated hero plate, then derive the *entire* DOM surface ramp programmatically in OKLCH:
```css
:root {
  --art-void: #06080b;
  --art-primary: #fcee0a;   /* sulfur sky glow */
  --art-signal: #3ce8dc;    /* rain-reflected transit cyan */
  --art-beacon: #e6243a;    /* spire crimson beacon */

  --surface-0: var(--art-void);
  --surface-1: color-mix(in oklch, var(--art-signal) 5%, #0c1016);
  --surface-2: color-mix(in oklch, var(--art-signal) 9%, #121821);
  --hairline:  color-mix(in oklch, var(--art-signal) 16%, rgba(236, 238, 242, 0.08));
  --glow-soft: color-mix(in oklch, var(--art-signal) 14%, transparent);
}
```
Now every table header, panel border, tooltip, and hover wash shares the exact chromatic DNA of the artwork.

---

## 4. Cinematic Focal Drama & Anti-Muddy Art Law (Critical!)

A technically clean image can still **fail aesthetically** if it looks muddy, zoomed too far out, or emotionally timid. Before accepting any generated hero plate, enforce these four art-director laws:

1. **Close-Up Heroic Scale Over Generic Wide Shots**: Whenever a hero plate features a figure, sculpture, or architectural landmark, frame it with **bold cinematic presence** (e.g., shoulder-up close-up occupying 35–48% of the right frame height) rather than shrinking the subject into a tiny corner figure standing on a generic balcony.
2. **High-Dynamic-Range Chiaroscuro — Zero Muddy Midtones**: Pure electric sky/key light (`#FCEE0A`, crisp sunlit alabaster, incandescent tungsten) MUST collide dramatically with deep velvety jet-black shadows (`#040608`). Reject murky greenish-brown / olive-mustard skies immediately and regenerate with explicit *"high-contrast chiaroscuro, luminous pure key glow, zero muddy brown/olive midtone fog"*.
3. **Visceral Painterly Energy Over Stiff Vector/Game-Asset Renders**: Prompt expressive brushwork, wet specular highlights, wind motion, dramatic silhouettes, and authentic optical lens bloom—never sterile 3D game-level hallways or flat comic-book outlines unless explicitly requested.
4. **Regenerate, Never Band-Aid**: If the independent `art-director-critic` scores Stratum 2 `< 8/10`, **regenerate the image with tightened camera/lighting/chroma direction**. Never hide a weak image behind CSS blur or extra UI boxes.

---

## 5. Visual Inspection & Optimization Gate

1. **Always visually inspect every generated image** (via `read_file` or image viewer) BEFORE wiring it into CSS:
   - Did any garbled AI text or watermark sneak in? → Regenerate immediately.
   - Is the typography safe zone genuinely quiet and high-contrast? → Verify or add a localized linear scrim (`linear-gradient(90deg, var(--surface-0) 0%, color-mix(in srgb, var(--surface-0) 78%, transparent) 42%, transparent 72%)`).
   - Do Dark and Light diptychs feel like the *same place* at different hours? → Confirm silhouette and compositional continuity.
2. **Compress for Web Performance**: Convert raw PNG/JPG outputs to `.webp` (`cwebp -q 82` for heroes, `-q 78` for veils/textures). Keep total page image weight `< 450 KB` and set explicit `width`/`height`, `decoding="async"`, `fetchpriority="high"` on the hero plate only, and `loading="lazy"` on below-the-fold veils.
3. **Resilient Degradation**: If an image-gen endpoint hits temporary capacity limits (`HTTP 503`), never fall back to a flat box—synthesize the secondary veil/texture layer via inline procedural SVG `<feTurbulence>` + multi-stop OKLCH atmospheric gradients anchored to the primary generated plate's exact histogram.
