#!/usr/bin/env python3
"""LIVING-ART Programmatic Seam & Contrast Auditor (Python stdlib only).

Usage:
  python3 audit_living_art.py --check-worlds [path/to/worlds.json]
  python3 audit_living_art.py <path/to/index.html-or-dir> [--single-theme] [--json]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

# Stock chart & generic SaaS leak hexes that indicate an unharmonized default widget
FORBIDDEN_STOCK_HEXES = {
    "#8884d8": "Recharts default purple",
    "#82ca9d": "Recharts default mint",
    "#36a2eb": "Chart.js default sky blue",
    "#ff6384": "Chart.js default pink",
    "#9966ff": "Chart.js default violet",
    "#6366f1": "Generic Tailwind indigo-500",
    "#8b5cf6": "Generic Tailwind violet-500",
    "#6ad9b5": "Legacy Era-1 mint green leak",
    "#87f6ce": "Legacy Era-1 mint focus ring leak",
    "#8364c4": "Off-world Sankey purple leak",
}


def hex_to_rgb(h: str) -> tuple[float, float, float]:
    s = h.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"Invalid hex color: {h}")
    return (int(s[0:2], 16) / 255.0, int(s[2:4], 16) / 255.0, int(s[4:6], 16) / 255.0)


def rel_luminance(rgb: tuple[float, float, float]) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(c1: str, c2: str) -> float:
    l1 = rel_luminance(hex_to_rgb(c1))
    l2 = rel_luminance(hex_to_rgb(c2))
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def check_worlds(worlds_path: pathlib.Path) -> tuple[bool, list[str]]:
    data = json.loads(worlds_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    worlds = data.get("worlds", [])
    if len(worlds) < 4:
        errors.append(f"Expected >= 4 worlds in {worlds_path}, found {len(worlds)}")
    seen_ids: set[str] = set()
    req_tokens = [
        "label", "bg", "surface", "surface_elevated", "ink", "muted",
        "primary", "primary_ink", "signal", "beacon", "secondary", "hairline",
    ]
    for w in worlds:
        wid = w.get("id", "<missing>")
        if wid in seen_ids:
            errors.append(f"Duplicate world id: {wid}")
        seen_ids.add(wid)
        for polarity in ("dark", "light"):
            p = w.get(polarity)
            if not isinstance(p, dict):
                errors.append(f"{wid}: missing {polarity} polarity block")
                continue
            for tok in req_tokens:
                if tok not in p:
                    errors.append(f"{wid}.{polarity}: missing token '{tok}'")
            if all(k in p for k in req_tokens):
                # Enforce WCAG 2.2 AA contrast targets across both bg and surface
                checks = [
                    ("ink", "bg", 7.0),
                    ("ink", "surface", 6.5),
                    ("muted", "bg", 4.5),
                    ("muted", "surface", 4.5),
                    ("primary", "bg", 4.5),
                    ("primary_ink", "primary", 4.5),
                    ("signal", "bg", 4.5),
                    ("signal", "surface", 4.5),
                    ("beacon", "bg", 4.5),
                    ("secondary", "bg", 4.5),
                ]
                for fg, bg, minimum in checks:
                    cr = contrast_ratio(p[fg], p[bg])
                    if cr < minimum:
                        errors.append(
                            f"{wid}.{polarity}: {fg} ({p[fg]}) on {bg} ({p[bg]}) contrast {cr:.2f}:1 < {minimum:.1f}:1"
                        )
    return (len(errors) == 0, errors)


def strip_css_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)


def audit_bundle(target: pathlib.Path, *, single_theme: bool = False) -> dict[str, Any]:
    html_files: list[pathlib.Path] = []
    css_chunks: list[str] = []
    html_chunks: list[str] = []

    if target.is_dir():
        html_files = sorted(target.rglob("*.html"))
        css_files = sorted(target.rglob("*.css"))
        for cf in css_files:
            css_chunks.append(cf.read_text(encoding="utf-8", errors="ignore"))
    else:
        if target.suffix.lower() == ".css":
            css_chunks.append(target.read_text(encoding="utf-8", errors="ignore"))
        else:
            html_files = [target]

    base_dir = target if target.is_dir() else target.parent
    for hf in html_files:
        txt = hf.read_text(encoding="utf-8", errors="ignore")
        html_chunks.append(txt)
        for style_m in re.finditer(r"<style[^>]*>(.*?)</style>", txt, re.DOTALL | re.IGNORECASE):
            css_chunks.append(style_m.group(1))
        for link_m in re.finditer(r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']([^"\']+)["\']', txt, re.IGNORECASE):
            href = link_m.group(1)
            if not href.startswith(("http://", "https://", "//")):
                linked = (hf.parent / href).resolve()
                if linked.exists():
                    css_chunks.append(linked.read_text(encoding="utf-8", errors="ignore"))

    full_html = "\n".join(html_chunks)
    full_css = strip_css_comments("\n".join(css_chunks))

    findings: list[dict[str, str]] = []

    def add(gate: str, severity: str, msg: str) -> None:
        findings.append({"gate": gate, "severity": severity, "message": msg})

    # Gate 1: Palette & CSS Archeology
    important_count = len(re.findall(r"!\s*important", full_css, re.IGNORECASE))
    if important_count > 2:
        add("Gate 1: Palette & Material", "FAIL", f"CSS archeology detected: {important_count} `!important` rules (limit <= 2).")

    lower_css = full_css.lower()
    for bad_hex, label in FORBIDDEN_STOCK_HEXES.items():
        if bad_hex in lower_css:
            add("Gate 1: Palette & Material", "FAIL", f"Off-world stock color {bad_hex} ({label}) found in CSS.")

    # Gate 2: Typography Voice Lock
    if "tabular-nums" not in full_css:
        add("Gate 2: Typography Voice", "FAIL", "Missing `font-variant-numeric: tabular-nums` for metric/table alignment.")
    if re.search(r"font\s*:[^;]*\barial\b|font-family\s*:[^;]*\barial\b", lower_css):
        add("Gate 2: Typography Voice", "WARN", "Raw `Arial` detected in CSS (avoid hardcoded Arial inside SVG charts).")

    # Gate 3: Zero-Default Controls & Corner Grammar
    has_select = bool(re.search(r"<select\b", full_html, re.IGNORECASE))
    has_styled_select = bool(re.search(r"appearance\s*:\s*none", full_css, re.IGNORECASE))
    if has_select and not has_styled_select:
        add("Gate 3: Zero-Default Controls", "FAIL", "Raw `<select>` found without `appearance: none` custom world styling.")

    # Check dual-polarity presence
    has_light_theme = bool(re.search(r'data-theme\s*=\s*["\']?light', full_css, re.IGNORECASE))
    if not single_theme and not has_light_theme:
        add("Gate 4: Dual-Polarity Continuity", "WARN", "No `[data-theme='light']` polarity tokens found in CSS.")

    # Gate 5: Asset integrity (broken local relative images)
    img_refs = re.findall(r'(?:src|srcset|url\()\s*["\']?([^"\'\)\s]+\.(?:webp|png|jpg|jpeg|svg))', full_html + "\n" + full_css, re.IGNORECASE)
    for ref in sorted(set(img_refs)):
        if ref.startswith(("http://", "https://", "data:", "//")):
            continue
        resolved = (base_dir / ref).resolve()
        if not resolved.exists():
            add("Gate 5: Asset Integrity", "FAIL", f"Missing local art asset referenced: {ref}")

    # Gate 6: Motion, Reduced-Motion & Accessibility
    if "prefers-reduced-motion" not in full_css:
        add("Gate 6: Motion & Ergonomics", "FAIL", "Missing `@media (prefers-reduced-motion: reduce)` rule.")
    if "focus-visible" not in full_css:
        add("Gate 6: Motion & Ergonomics", "FAIL", "Missing `:focus-visible` keyboard ring styling.")

    fails = [f for f in findings if f["severity"] == "FAIL"]
    warns = [f for f in findings if f["severity"] == "WARN"]
    return {
        "target": str(target),
        "passed": len(fails) == 0,
        "fail_count": len(fails),
        "warn_count": len(warns),
        "important_count": important_count,
        "findings": findings,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="LIVING-ART Holistic Seam & Contrast Auditor")
    parser.add_argument("target", nargs="?", help="HTML/CSS file or directory to audit")
    parser.add_argument("--check-worlds", action="store_true", help="Validate worlds.json schema and WCAG contrast pairs")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--single-theme", action="store_true", help="Skip the missing light theme warning for intentionally single-theme interfaces")
    args = parser.parse_args(argv)

    script_dir = pathlib.Path(__file__).resolve().parent
    default_worlds = script_dir.parent / "assets" / "worlds.json"

    if args.check_worlds:
        wpath = pathlib.Path(args.target) if args.target else default_worlds
        ok, errs = check_worlds(wpath)
        if args.json:
            print(json.dumps({"worlds_path": str(wpath), "passed": ok, "errors": errs}, indent=2))
        else:
            if ok:
                data = json.loads(wpath.read_text(encoding="utf-8"))
                print(f"OK: {len(data['worlds'])} dual-polarity Living Worlds verified (WCAG AA contrast passed).")
            else:
                print("FAIL: worlds.json verification errors:", file=sys.stderr)
                for e in errs:
                    print(f"  - {e}", file=sys.stderr)
        return 0 if ok else 1

    if not args.target:
        parser.print_help()
        return 2

    report = audit_bundle(pathlib.Path(args.target), single_theme=args.single_theme)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASS" if report["passed"] else "FAIL"
        print(f"LIVING-ART Seam Audit [{status}] — {report['target']}")
        print(f"  !important count: {report['important_count']} | fails: {report['fail_count']} | warns: {report['warn_count']}")
        for f in report["findings"]:
            print(f"  [{f['severity']}] ({f['gate']}) {f['message']}")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
