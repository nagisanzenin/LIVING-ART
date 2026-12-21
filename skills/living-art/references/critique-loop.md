# Autonomous Critique & Improvement Loop

Single-pass UI generation suffers from **maker's bias**: the authoring agent admires its own code, misses subtle layout collisions, and settles for "passable" hero imagery or semi-aligned below-the-fold panels.

**LIVING-ART** solves this with a mandatory **Built-In Closed-Loop Critique Architecture** where the authoring agent automatically spawns independent subagents to inspect live pixels, score all 7 strata adversarially, and drive iterative improvement until every stratum clears the quality bar.

---

## 1. The Closed-Loop State Machine

```text
  ┌───────────────────┐
  │ 1. AUTHOR / BUILD │◄────────────────────────────────────────────┐
  │  WORLD_BIBLE +    │                                             │
  │  Art Family + UI  │                                             │
  └─────────┬─────────┘                                             │
            ▼                                                       │
  ┌───────────────────┐                                             │
  │ 2. STATIC AUDIT   │  python3 audit_living_art.py <target>       │
  │   (Zero-cost gate)│  Fix any static FAILs before browser QA     │
  └─────────┬─────────┘                                             │
            ▼                                                       │
  ┌───────────────────┐                                             │
  │ 3. SEAM QA AGENT  │  Spawn `seam-qa-verifier` / `browser`       │
  │  (Live Chromium)  │  Capture Dark/Light/Charts/Sub-view/Mobile  │
  └─────────┬─────────┘                                             │
            ▼                                                       │
  ┌───────────────────┐                                             │
  │ 4. ART CRITIC     │  Spawn FRESH `art-director-critic` subagent │
  │  (Cold-eye 7-Str.)│  Scores 7 Strata (1-10) + P0/P1 JSON        │
  └─────────┬─────────┘                                             │
            ▼                                                       │
  ┌───────────────────┐                                             │
  │ 5. GATE EVALUATOR │  python3 critique_loop.py evaluate ...      │
  └────┬─────────┬────┘                                             │
       │         │                                                  │
   [ITERATE]  [PASS / STOP_CAP / STOP_STAGNATION]                   │
       │         ▼                                                  │
       │    SHIP + REPORT                                           │
       └─────────┘  (Fix ALL P0s + regenerate weak art + elevate    │
                     the lowest-scoring stratum first!)             │
```

---

## 2. Hard Pass Gate & Budget Guards

Evaluated deterministically by [`scripts/critique_loop.py`](../scripts/critique_loop.py):

| Invariant | Threshold | Why It Exists |
|---|---|---|
| **Minimum Stratum Floor** | Every stratum `>= 8.0 / 10` | No "5/10 tables hiding under a 9/10 hero." |
| **Coherence Spread Law** | `max(strata) - min(strata) <= 2.0` | Enforces holistic parity across all 7 vertical strata. |
| **Zero Blockers** | `len(p0_blockers) == 0` AND `audit_living_art.py` = `PASS` | Mechanical polish (no clipped mobile CTAs, hidden fills, muddy hero art, or double arrows). |
| **Iteration Budget Cap** | Default `max_rounds = 3` (configurable `2..5`) | Bounds wall-clock time and token/image-gen spend. |
| **Stagnation Guard** | Stop if `mean_delta < 0.4` with zero P0 drop over 2 consecutive rounds | Prevents token-burning thrash; escalates a clear design trade-off to the user. |

---

## 3. Maker ≠ Critic Discipline (Anti-Bias Law)

1. **Fresh Context Only**: Always spawn `art-director-critic` in a **new subagent conversation** so it has ZERO memory of your prompt struggles, tool errors, or compromises.
2. **Pixels First**: Pass the critic ONLY:
   - The `WORLD_BIBLE` contract,
   - The exact screenshot paths from `seam-qa-verifier`,
   - Optional benchmark/reference screenshots (e.g., original site or competitor target that this build MUST beat!).
3. **Fix Weakest Stratum & Image Art First**: If `2_art_image_family` scores `< 8` (e.g., muddy palette, zoomed-out weak subject, flat comic lines vs painterly cinema drama), **regenerate the art asset in the very next loop** rather than trying to hide a weak image behind extra CSS overlays!

---

## 4. Cross-Platform Invocation Recipes

### Google Antigravity
1. Serve locally (or open build URL) and invoke the `browser` subagent (`Model: "flash"`, role: `"Seam QA Verifier"`) using [`agents/seam-qa-verifier.md`](../../../agents/seam-qa-verifier.md) to capture the 6-8 state screenshots.
2. Invoke a fresh `self` (or `art-director-critic`) subagent with [`agents/art-director-critic.md`](../../../agents/art-director-critic.md), passing ONLY the `WORLD_BIBLE`, benchmark image path (if any), and the new screenshot paths.
3. Save its JSON block to `<scratch>/round-N.json` and evaluate:
   ```bash
   python3 skills/living-art/scripts/critique_loop.py evaluate <scratch>/round-*.json --max-rounds 3
   ```
4. If decision is `ITERATE`, execute every `p0_blockers` + highest-impact `p1_elevations` (including spawning `image-generator` to upgrade weak art plates!), then repeat from Step 1.

### Claude Code
1. Use the `Agent` tool with subagent type `living-art:seam-qa-verifier` (Playwright/Chrome DevTools MCP) to capture live screenshots.
2. Spawn a fresh `living-art:art-director-critic` agent with the screenshot paths and `WORLD_BIBLE` to produce `round-N.json`.
3. Run `critique_loop.py evaluate` and loop until `PASS` or `max_rounds`.

### OpenAI Codex
1. Run Playwright screenshot capture in a helper command/subagent (`seam-qa-verifier`).
2. Spawn an isolated critic subagent with the screenshots + `agents/art-director-critic.md` rubric to produce `round-N.json`, evaluate with `critique_loop.py`, regenerate weak plates via native image generation if Stratum 2 `< 8`, and iterate.

### Single-Agent Fallback (No Subagent Tool Available)
If running in an IDE without subagent spawning, run `audit_living_art.py`, capture screenshots via Playwright/DevTools, visually inspect EVERY image with the anti-inflation ceilings from `agents/art-director-critic.md`, write `round-N.json`, and run `critique_loop.py evaluate` to enforce the same objective gates.
