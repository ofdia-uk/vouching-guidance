#!/usr/bin/env python3
"""
Check that every link to another file in this repository points at something
that exists. External links are not checked.

    python supporting-material/scripts/check_links.py

Exits 1 if anything is broken, so it can run in CI.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
EXTERNAL = ("http://", "https://", "mailto:", "#")


def check_file(path: Path) -> list:
    problems = []
    for match in LINK_RE.finditer(path.read_text(encoding="utf-8")):
        target = match.group(1).strip()
        if target.startswith(EXTERNAL) or not target:
            continue
        file_part = target.split("#", 1)[0]
        if not file_part:
            continue
        if not (path.parent / file_part).resolve().exists():
            problems.append(f"{path.relative_to(ROOT).as_posix()}: broken link -> {target}")
    return problems


def main() -> None:
    problems = []
    for path in sorted(ROOT.rglob("*.md")):
        problems.extend(check_file(path))
    if problems:
        for p in problems:
            print(f"::error::{p}")
        print(f"\n{len(problems)} broken link(s) found.")
        sys.exit(1)
    print("All relative links resolve.")


if __name__ == "__main__":
    main()
