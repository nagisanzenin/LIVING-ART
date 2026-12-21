#!/usr/bin/env python3
"""LIVING-ART Autonomous Critique Loop Gate Evaluator (Python stdlib only).

Evaluates one or more round-N.json CRITIQUE_REPORT files emitted by the
independent `art-director-critic` subagent and returns an objective loop
decision: PASS, ITERATE, STOP_CAP, or STOP_STAGNATION.

Usage:
  python3 critique_loop.py evaluate round-1.json [round-2.json ...] [--min-score 8.0] [--max-spread 2.0] [--max-rounds 3] [--json]
  python3 critique_loop.py extract-json raw_critic_output.md -o round-1.json
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

REQUIRED_STRATA = (
    "1_world_polarity",
    "2_art_image_family",
    "3_chromatic_material",
    "4_typography_hierarchy",
    "5_controls_subpages",
    "6_living_data_viz",
    "7_motion_atmosphere",
)


def extract_json_block(text: str) -> dict[str, Any]:
    """Extract the first valid JSON object from markdown fenced block or raw text."""
    fenced = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, flags=re.DOTALL | re.IGNORECASE)
    candidates = fenced if fenced else [text.strip()]
    for raw in candidates:
        try:
            obj = json.loads(raw)
            if isinstance(obj, dict) and "strata" in obj:
                return obj
        except json.JSONDecodeError:
            continue
    # Fallback: locate outermost braces
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end > start:
        return json.loads(text[start : end + 1])
    raise ValueError("No valid CRITIQUE_REPORT JSON object found")


def validate_report(report: dict[str, Any], source: str = "<input>") -> list[str]:
    errs: list[str] = []
    if not isinstance(report.get("strata"), dict):
        return [f"{source}: missing 'strata' object"]
    for key in REQUIRED_STRATA:
        entry = report["strata"].get(key)
        if not isinstance(entry, dict) or "score" not in entry:
            errs.append(f"{source}: missing score for stratum '{key}'")
            continue
        score = entry["score"]
        if not isinstance(score, (int, float)) or not (0 <= float(score) <= 10):
            errs.append(f"{source}: invalid score {score!r} for '{key}' (must be 0..10)")
    if not isinstance(report.get("p0_blockers"), list):
        errs.append(f"{source}: missing 'p0_blockers' list")
    return errs


def summarize_round(report: dict[str, Any]) -> dict[str, Any]:
    scores = {k: float(report["strata"][k]["score"]) for k in REQUIRED_STRATA}
    vals = list(scores.values())
    min_k = min(scores, key=scores.__getitem__)
    max_k = max(scores, key=scores.__getitem__)
    mean_score = sum(vals) / len(vals)
    spread = scores[max_k] - scores[min_k]
    p0s = report.get("p0_blockers", [])
    p1s = report.get("p1_elevations", [])
    return {
        "round": report.get("round"),
        "scores": scores,
        "mean": round(mean_score, 2),
        "min_stratum": min_k,
        "min_score": round(scores[min_k], 2),
        "max_stratum": max_k,
        "max_score": round(scores[max_k], 2),
        "spread": round(spread, 2),
        "p0_count": len(p0s),
        "p1_count": len(p1s),
        "p0_blockers": p0s,
        "top_priority_next_loop": report.get("top_priority_next_loop", ""),
    }


def evaluate_history(
    reports: list[dict[str, Any]],
    *,
    min_score: float = 8.0,
    max_spread: float = 2.0,
    max_rounds: int = 3,
    stagnation_delta: float = 0.4,
) -> dict[str, Any]:
    if not reports:
        raise ValueError("At least one critique round report is required")

    summaries = [summarize_round(r) for r in reports]
    latest = summaries[-1]
    round_num = len(summaries)

    failing_strata = [k for k, v in latest["scores"].items() if v < min_score]
    spread_ok = latest["spread"] <= max_spread
    p0_ok = latest["p0_count"] == 0
    passed = (len(failing_strata) == 0) and spread_ok and p0_ok

    delta_mean: float | None = None
    delta_p0: int | None = None
    if len(summaries) >= 2:
        prev = summaries[-2]
        delta_mean = round(latest["mean"] - prev["mean"], 2)
        delta_p0 = latest["p0_count"] - prev["p0_count"]

    if passed:
        decision = "PASS"
        reason = f"All 7 strata >= {min_score:.1f}, spread {latest['spread']:.1f} <= {max_spread:.1f}, 0 P0 blockers."
    elif round_num >= max_rounds:
        decision = "STOP_CAP"
        reason = f"Reached max_rounds={max_rounds} with {latest['p0_count']} P0 blockers and weakest stratum {latest['min_stratum']}={latest['min_score']}."
    elif len(summaries) >= 3:
        prev2 = summaries[-3]
        prev1 = summaries[-2]
        d1 = prev1["mean"] - prev2["mean"]
        d2 = latest["mean"] - prev1["mean"]
        if d1 < stagnation_delta and d2 < stagnation_delta and latest["p0_count"] >= prev1["p0_count"]:
            decision = "STOP_STAGNATION"
            reason = f"Diminishing returns across 2 rounds (Δ={d1:+.2f}, {d2:+.2f} < {stagnation_delta}); escalate trade-off to user."
        else:
            decision = "ITERATE"
            reason = _iterate_reason(latest, failing_strata, min_score, max_spread)
    else:
        decision = "ITERATE"
        reason = _iterate_reason(latest, failing_strata, min_score, max_spread)

    return {
        "decision": decision,
        "reason": reason,
        "rounds_completed": round_num,
        "max_rounds": max_rounds,
        "latest": latest,
        "delta_mean": delta_mean,
        "delta_p0": delta_p0,
        "failing_strata": failing_strata,
        "trajectory": [
            {"round": i + 1, "mean": s["mean"], "min": s["min_score"], "spread": s["spread"], "p0": s["p0_count"]}
            for i, s in enumerate(summaries)
        ],
    }


def _iterate_reason(latest: dict[str, Any], failing_strata: list[str], min_score: float, max_spread: float) -> str:
    parts: list[str] = []
    if latest["p0_count"] > 0:
        parts.append(f"{latest['p0_count']} P0 blocker(s)")
    if failing_strata:
        parts.append(f"{len(failing_strata)} stratum(a) < {min_score:.1f} (weakest: {latest['min_stratum']}={latest['min_score']})")
    if latest["spread"] > max_spread:
        parts.append(f"coherence spread {latest['spread']:.1f} > {max_spread:.1f}")
    return "Continue loop — fix: " + "; ".join(parts) + "."


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="LIVING-ART Autonomous Critique Loop Gate Evaluator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_eval = sub.add_parser("evaluate", help="Evaluate critique round JSON file(s)")
    p_eval.add_argument("files", nargs="+", help="Ordered round-1.json round-2.json ...")
    p_eval.add_argument("--min-score", type=float, default=8.0)
    p_eval.add_argument("--max-spread", type=float, default=2.0)
    p_eval.add_argument("--max-rounds", type=int, default=3)
    p_eval.add_argument("--json", action="store_true")

    p_ext = sub.add_parser("extract-json", help="Extract CRITIQUE_REPORT JSON from raw critic markdown")
    p_ext.add_argument("input_file")
    p_ext.add_argument("-o", "--output", required=True)

    args = parser.parse_args(argv)

    if args.cmd == "extract-json":
        raw = pathlib.Path(args.input_file).read_text(encoding="utf-8")
        obj = extract_json_block(raw)
        errs = validate_report(obj, args.input_file)
        if errs:
            for e in errs:
                print(f"ERROR: {e}", file=sys.stderr)
            return 1
        out_path = pathlib.Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
        print(f"Extracted valid CRITIQUE_REPORT to {out_path}")
        return 0

    reports: list[dict[str, Any]] = []
    for f in args.files:
        p = pathlib.Path(f)
        obj = json.loads(p.read_text(encoding="utf-8"))
        errs = validate_report(obj, str(p))
        if errs:
            for e in errs:
                print(f"ERROR: {e}", file=sys.stderr)
            return 1
        reports.append(obj)

    res = evaluate_history(
        reports,
        min_score=args.min_score,
        max_spread=args.max_spread,
        max_rounds=args.max_rounds,
    )
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        lat = res["latest"]
        print(f"LIVING-ART Critique Loop [{res['decision']}] — Round {res['rounds_completed']}/{res['max_rounds']}")
        print(f"  Mean: {lat['mean']:.2f}/10 | Min: {lat['min_stratum']}={lat['min_score']:.1f} | Spread: {lat['spread']:.1f} | P0: {lat['p0_count']}")
        if res["delta_mean"] is not None:
            print(f"  Delta vs prev round: mean {res['delta_mean']:+.2f}, P0 {res['delta_p0']:+d}")
        print(f"  Verdict: {res['reason']}")
        if lat["top_priority_next_loop"]:
            print(f"  Next priority: {lat['top_priority_next_loop']}")
    return 0 if res["decision"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
