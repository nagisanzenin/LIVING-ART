"""Verification test suite for LIVING-ART plugin, worlds, rules, and flagship showcase."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "living-art" / "scripts"))

import audit_living_art  # noqa: E402
import critique_loop  # noqa: E402


def _make_report(round_num: int, scores: list[float], p0: int = 0) -> dict:
    return {
        "round": round_num,
        "strata": {k: {"score": s, "verdict": "test"} for k, s in zip(critique_loop.REQUIRED_STRATA, scores)},
        "p0_blockers": [{"id": f"P0-{i}", "stratum": "2_art_image_family", "defect": "d", "prescription": "p"} for i in range(p0)],
        "p1_elevations": [],
        "top_priority_next_loop": "upgrade",
    }


class LivingArtTests(unittest.TestCase):
    def test_multi_platform_manifests_valid(self) -> None:
        manifest_paths = [
            ROOT / "plugin.json",
            ROOT / "gemini-extension.json",
            ROOT / ".claude-plugin" / "plugin.json",
            ROOT / ".claude-plugin" / "marketplace.json",
            ROOT / ".codex-plugin" / "plugin.json",
            ROOT / ".agents" / "plugins" / "marketplace.json",
        ]
        for mp in manifest_paths:
            self.assertTrue(mp.exists(), f"Missing manifest: {mp}")
            data = json.loads(mp.read_text(encoding="utf-8"))
            self.assertEqual(data.get("name"), "living-art", f"Unexpected name in {mp}")

        # Verify Antigravity plugin.json only uses documented top-level keys
        agy = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        allowed = {
            "name", "displayName", "description", "version", "author",
            "homepage", "repository", "logo", "suggestedPrompts", "disabled",
        }
        self.assertTrue(set(agy.keys()).issubset(allowed), f"Unknown keys in plugin.json: {set(agy.keys()) - allowed}")
        self.assertTrue((ROOT / agy["logo"]).exists(), "plugin.json logo file does not exist")

    def test_worlds_contrast_and_schema(self) -> None:
        ok, errs = audit_living_art.check_worlds(ROOT / "skills" / "living-art" / "assets" / "worlds.json")
        self.assertTrue(ok, f"worlds.json errors:\n" + "\n".join(errs))

    def test_rules_in_sync_with_skill(self) -> None:
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "build_rules.py"), "--check"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, res.stderr or res.stdout)

    def test_showcase_passes_living_art_seam_audit(self) -> None:
        showcase = ROOT / "docs" / "index.html"
        self.assertTrue(showcase.exists(), "Missing docs/index.html showcase")
        report = audit_living_art.audit_bundle(showcase)
        self.assertTrue(report["passed"], f"Showcase seam audit failed: {report['findings']}")

    def test_single_theme_preserves_accessibility_checks(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            css = pathlib.Path(directory) / "ui.css"
            css.write_text("body { font-variant-numeric: tabular-nums }")
            default = audit_living_art.audit_bundle(css)
            single = audit_living_art.audit_bundle(css, single_theme=True)
            self.assertEqual(default["warn_count"], 1)
            self.assertEqual(single["warn_count"], 0)
            self.assertEqual(single["fail_count"], default["fail_count"])
            self.assertFalse(single["passed"])
            css.write_text(css.read_text() + """
                :focus-visible { outline: 2px solid currentColor }
                @media (prefers-reduced-motion: reduce) { .rain { animation: none } }
            """)
            self.assertTrue(audit_living_art.audit_bundle(css, single_theme=True)["passed"])

    def test_bundled_critic_agents_exist(self) -> None:
        for name in ("art-director-critic.md", "seam-qa-verifier.md"):
            p = ROOT / "agents" / name
            self.assertTrue(p.exists(), f"Missing bundled agent: {p}")
            text = p.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\nname:"), f"Missing YAML frontmatter in {p}")

    def test_critique_loop_gate_decisions(self) -> None:
        # Spread violation (10 hero vs 6 table -> spread 4 > 2) must ITERATE
        r1 = _make_report(1, [8, 5, 8, 8, 8, 8, 8], p0=1)
        ev1 = critique_loop.evaluate_history([r1], max_rounds=3)
        self.assertEqual(ev1["decision"], "ITERATE")
        self.assertEqual(ev1["latest"]["min_stratum"], "2_art_image_family")

        # High spread even with all >= 8? (10 vs 7.5 already fails min; 10 vs 8 passes spread=2)
        r_pass = _make_report(2, [8.5, 9.0, 8.5, 8.5, 8.5, 9.0, 8.5], p0=0)
        ev_pass = critique_loop.evaluate_history([r1, r_pass], max_rounds=3)
        self.assertEqual(ev_pass["decision"], "PASS")
        self.assertGreater(ev_pass["delta_mean"], 0)

        # Max rounds cap triggers STOP_CAP
        r2 = _make_report(2, [8, 6.5, 8, 8, 8, 8, 8], p0=1)
        r3 = _make_report(3, [8, 7.2, 8, 8, 8, 8, 8], p0=1)
        ev_cap = critique_loop.evaluate_history([r1, r2, r3], max_rounds=3)
        self.assertEqual(ev_cap["decision"], "STOP_CAP")

        # Stagnation over 2 consecutive rounds triggers STOP_STAGNATION before cap
        s1 = _make_report(1, [7.0] * 7, p0=1)
        s2 = _make_report(2, [7.1] * 7, p0=1)
        s3 = _make_report(3, [7.2] * 7, p0=1)
        ev_stag = critique_loop.evaluate_history([s1, s2, s3], max_rounds=5)
        self.assertEqual(ev_stag["decision"], "STOP_STAGNATION")


if __name__ == "__main__":
    unittest.main()
