#!/usr/bin/env python3
"""Generate platform-specific rule files from skills/living-art/SKILL.md.

Single source of truth: skills/living-art/SKILL.md.
Emits scoped rules for AGENTS.md, GEMINI.md, Cursor, Windsurf, Cline, Copilot, and Kiro.
"""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_PATH = ROOT / "skills" / "living-art" / "SKILL.md"
RULES_DIR = ROOT / "rules"


def parse_skill(text: str) -> tuple[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md is missing YAML frontmatter")
    fm, body = match.group(1), match.group(2).strip()
    desc_lines: list[str] = []
    in_desc = False
    for line in fm.splitlines():
        if line.startswith("description:"):
            in_desc = True
            rest = line.split(":", 1)[1].strip()
            if rest and rest not in (">-", ">", "|", "|-"):
                desc_lines.append(rest.strip('"').strip("'"))
            continue
        if in_desc:
            if line.startswith(" ") or line.startswith("\t"):
                desc_lines.append(line.strip())
            else:
                in_desc = False
    description = " ".join(desc_lines).strip()
    if not description:
        raise ValueError("SKILL.md frontmatter missing description")
    return description, body


def build_compact_rule(body: str) -> str:
    # Keep rules self-contained and cleanly scoped to UI/frontend design work.
    scoped = re.sub(
        r"\(\./references/([^)]+)\)",
        "(skills/living-art/references/\\1)",
        body,
    )
    scoped = re.sub(
        r"\(\./assets/([^)]+)\)",
        "(skills/living-art/assets/\\1)",
        scoped,
    )
    scoped = re.sub(
        r"\(\./scripts/([^)]+)\)",
        "(skills/living-art/scripts/\\1)",
        scoped,
    )
    return (
        "<!-- Generated from skills/living-art/SKILL.md via scripts/build_rules.py — do not hand-edit. -->\n\n"
        "> Scope: Apply these rules when designing, building, styling, or auditing web UI/UX, dashboards, and interactive pages.\n\n"
        + scoped
        + "\n"
    )


def render_targets(description: str, body: str) -> dict[pathlib.Path, str]:
    compact = build_compact_rule(body)
    return {
        RULES_DIR / "AGENTS.md": compact,
        RULES_DIR / "GEMINI.md": compact,
        RULES_DIR / "cursor" / "living-art.mdc": (
            f"---\n"
            f'description: "{description}"\n'
            f'globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.tsx", "**/*.jsx", "**/*.vue", "**/*.svelte"]\n'
            f"alwaysApply: false\n"
            f"---\n\n"
            f"{compact}"
        ),
        RULES_DIR / "windsurf" / "living-art.md": (
            f"---\n"
            f"trigger: model_decision\n"
            f'description: "{description}"\n'
            f"---\n\n"
            f"{compact}"
        ),
        RULES_DIR / "cline" / "living-art.md": compact,
        RULES_DIR / "copilot" / "copilot-instructions.md": compact,
        RULES_DIR / "kiro" / "living-art.md": (
            f"---\n"
            f"inclusion: fileMatch\n"
            f'fileMatchPattern: "**/*.{{html,css,scss,tsx,jsx,vue,svelte}}"\n'
            f"---\n\n"
            f"{compact}"
        ),
    }


def main(argv: list[str]) -> int:
    check_only = "--check" in argv
    description, body = parse_skill(SKILL_PATH.read_text(encoding="utf-8"))
    targets = render_targets(description, body)
    drifted: list[str] = []
    for path, content in targets.items():
        if check_only:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                drifted.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if check_only:
        if drifted:
            print("Rules out of sync:", ", ".join(drifted), file=sys.stderr)
            return 1
        print(f"OK: {len(targets)} rule files match skills/living-art/SKILL.md")
        return 0
    print(f"Generated {len(targets)} rule files from skills/living-art/SKILL.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
