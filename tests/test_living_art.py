"""Verification test suite for LIVING-ART plugin, worlds, rules, and flagship showcase."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "living-art" / "scripts"))

import audit_living_art  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
