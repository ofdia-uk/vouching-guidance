#!/usr/bin/env python3
"""
Put the standard caution block at the top of every Markdown file.

    python supporting-material/scripts/update_caution_block.py

Idempotent. If you change CAUTION_TEXT, change it in
.github/workflows/caution-block.yml too, or the check will fail.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

CAUTION_TEXT = (
    "This is a working draft, not government policy, and must not be relied on as such. The guidance currently in force is [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release)."
)

LINE1 = "> [!CAUTION]"
LINE2 = f"> {CAUTION_TEXT}"
SKIP_PREFIXES = (".github/",)


def should_skip(rel_path: str) -> bool:
    return any(rel_path.startswith(p) for p in SKIP_PREFIXES)


def update_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    lines = original.splitlines()
    body = lines[2:] if lines and lines[0].strip() == LINE1 else lines
    while body and body[0].strip() == "":
        body.pop(0)
    updated = "\n".join([LINE1, LINE2, ""] + body)
    if original.endswith("\n"):
        updated += "\n"
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> None:
    changed = 0
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if should_skip(rel):
            continue
        if update_file(path):
            print(f"updated: {rel}")
            changed += 1
    print(f"\nDone. {changed} file(s) changed.")


if __name__ == "__main__":
    main()
