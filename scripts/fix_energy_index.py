#!/usr/bin/env python3
"""Repair the Energy landing page Topics cards without moving or deleting content.

Run from the repository root:
    python3 scripts/fix_energy_index.py
    python3 scripts/fix_energy_index.py --check

The existing zero-point-energy article currently lives under docs/Energy
(capital E), while Battery and Home Battery live under docs/energy.
This script links to the existing article safely; it does not rename folders
or delete files.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
INDEX = DOCS / "energy" / "index.md"

CARDS = [
    (
        "Zero-point energy",
        "../Energy/zero-point-energy/index.md",
        "Quantum vacuum fluctuations, ground-state energy and measurable vacuum effects.",
    ),
    (
        "Battery",
        "battery/index.md",
        "Battery technologies and energy-storage research, including graphene supercapacitors and phase-change batteries.",
    ),
    (
        "Home Battery",
        "home-battery/index.md",
        "Residential energy storage, backup power systems and modular LiFePO4 solutions.",
    ),
]

TOPICS = re.compile(r"(?m)^##[ \t]+Topics[ \t]*$")
NEXT_HEADING = re.compile(r"(?m)^#{1,2}[ \t]+")


def render_cards() -> str:
    lines = ['<div class="grid cards" markdown>', ""]
    for title, target, description in CARDS:
        lines.extend([
            f"-   [**{title}**]({target})",
            "",
            f"    {description}",
            "",
        ])
    lines.extend(["</div>", ""])
    return "\n".join(lines)


def update(content: str) -> str:
    match = TOPICS.search(content)
    block = render_cards()
    if match:
        following = NEXT_HEADING.search(content, match.end())
        end = following.start() if following else len(content)
        return content[:match.start()] + "## Topics\n\n" + block + content[end:]
    return content.rstrip() + "\n\n## Topics\n\n" + block


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    if not INDEX.is_file():
        print(f"ERROR: Energy index not found: {INDEX}", file=sys.stderr)
        return 2

    zpe = DOCS / "Energy" / "zero-point-energy" / "index.md"
    if not zpe.is_file():
        print(
            "ERROR: Expected zero-point-energy page was not found at "
            f"{zpe.relative_to(ROOT)}. No files were changed.",
            file=sys.stderr,
        )
        return 2

    current = INDEX.read_text(encoding="utf-8")
    updated = update(current)
    if updated == current:
        print("Energy index is already up to date.")
        return 0

    if args.check:
        print("Energy index needs updating.")
        return 1

    INDEX.write_text(updated, encoding="utf-8", newline="\n")
    print("Updated docs/energy/index.md with 3 topic cards.")
    print("No other files or directories were moved, renamed or deleted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
