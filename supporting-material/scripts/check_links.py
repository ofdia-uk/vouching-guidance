#!/usr/bin/env python3
"""
check_links.py

Check that every relative Markdown link in the repository resolves to a file
that exists. External links (http, https, mailto) are not checked.

Run from anywhere in the repo:
    python supporting-material/scripts/check_links.py

Exits 1 if any link is broken, so it can be used in CI.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
EXTERNAL = ("http://", "https://", "mailto:", "#")


def check_file(path: Path) -> list:
    problems = []
    text = path.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        target = match.group(1).strip()
        if target.startswith(EXTERNAL) or not target:
            continue
        # Drop any anchor fragment before resolving the path.
        file_part = target.split("#", 1)[0]
        if not file_part:
            continue
        resolved = (path.parent / file_part).resolve()
        if not resolved.exists():
            rel = path.relative_to(ROOT).as_posix()
            problems.append(f"{rel}: broken link -> {target}")
    return problems


def main() -> None:
    all_problems = []
    for path in sorted(ROOT.rglob("*.md")):
        all_problems.extend(check_file(path))

    if all_problems:
        for p in all_problems:
            print(f"::error::{p}")
        print(f"\n{len(all_problems)} broken link(s) found.")
        sys.exit(1)

    print("All relative links resolve.")


if __name__ == "__main__":
    main()
