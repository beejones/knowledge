#!/usr/bin/env python3
"""Generate Material for MkDocs grid cards in every existing Topics section.

Run from the repository root:
    python3 scripts/update_topics_cards.py
    python3 scripts/update_topics_cards.py --check
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from pathlib import Path

SKIP_DIRS = {
    ".git", ".github", ".venv", "venv", "node_modules", "site",
    "build", "dist", "__pycache__", "patches", "scripts",
}
TOPICS_HEADING = re.compile(r"(?m)^##[ \t]+Topics[ \t]*$", re.IGNORECASE)
NEXT_HEADING = re.compile(r"(?m)^#{1,2}[ \t]+")
FRONTMATTER = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.S)
DESCRIPTION = re.compile(r"(?m)^description:[ \t]*(.+?)\s*$")
TITLE = re.compile(r"(?m)^title:[ \t]*(.+?)\s*$")
LINK_BULLET = re.compile(r"^\s*[-*+]\s+\[[^\]]+\]\(([^)]+)\)")


def clean_yaml_scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return re.sub(r"\s+", " ", value).strip()


def page_label(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = FRONTMATTER.match(text)
    if match:
        title = TITLE.search(match.group(1))
        if title:
            return clean_yaml_scalar(title.group(1))
    return re.sub(r"\s+", " ", path.stem.replace("-", " ").replace("_", " ")).strip().title()


def section_label(index_file: Path) -> str:
    text = index_file.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    if match:
        label = match.group(1).strip()
        return re.sub(r"\s+Knowledge Base$", "", label, flags=re.I).strip()
    return index_file.parent.name.replace("-", " ").replace("_", " ").title()


def first_useful_paragraph(text: str) -> str:
    text = FRONTMATTER.sub("", text, count=1).strip()
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    for block in re.split(r"\n\s*\n", text):
        block = re.sub(r"^\s{0,3}#{1,6}\s+", "", block.strip())
        if not block or block.startswith(("```", "~~~", "|", ">", "-", "*", "+")):
            continue
        if re.match(r"^\[[^\]]+\]:", block):
            continue
        block = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", block)
        block = re.sub(r"[*_`]", "", block)
        block = re.sub(r"\s+", " ", block).strip()
        if len(block) >= 35:
            return block[:220].rsplit(" ", 1)[0] + ("…" if len(block) > 220 else "")
    return ""


def page_description(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = FRONTMATTER.match(text)
    if match:
        desc = DESCRIPTION.search(match.group(1))
        if desc:
            value = clean_yaml_scalar(desc.group(1))
            if value and value not in ("|", ">"):
                return value
            # Multiline YAML descriptions: collect indented continuation lines.
            lines = match.group(1).splitlines()
            for i, line in enumerate(lines):
                if line.startswith("description:"):
                    parts = []
                    for continuation in lines[i + 1:]:
                        if continuation and not continuation[0].isspace():
                            break
                        if continuation.strip():
                            parts.append(continuation.strip().strip("\"'"))
                    if parts:
                        return re.sub(r"\s+", " ", " ".join(parts))
    return first_useful_paragraph(text) or "Awaiting content."


def section_description(index_file: Path) -> str:
    text = index_file.read_text(encoding="utf-8", errors="replace")
    intro = first_useful_paragraph(text)
    return intro or f"Explore the topics and articles in the {section_label(index_file)} section."


def relative_url(path: Path, parent: Path) -> str:
    return urllib.parse.quote(path.relative_to(parent).as_posix(), safe="/-._~")


def topic_cards(index_file: Path) -> list[str]:
    parent = index_file.parent
    entries: list[tuple[str, str, str]] = []

    for child in parent.iterdir():
        if child.is_file() and child.suffix.lower() == ".md" and child.name.lower() != "index.md":
            label = page_label(child)
            entries.append((label.casefold(), label, page_description(child)))

    for child in parent.iterdir():
        if child.is_dir() and child.name not in SKIP_DIRS:
            child_index = child / "index.md"
            if child_index.is_file():
                label = section_label(child_index)
                entries.append((label.casefold(), label, section_description(child_index)))

    cards = []
    for _, label, description in sorted(entries):
        href = relative_url(parent / next(
            (p.name for p in parent.iterdir()
             if p.is_file() and p.suffix.lower() == ".md"
             and p.name.lower() != "index.md" and page_label(p) == label),
            ""
        ), parent) if False else None
        # Resolve the source path without relying on the display label.
        source = next(
            (p for p in parent.iterdir()
             if p.is_file() and p.suffix.lower() == ".md"
             and p.name.lower() != "index.md" and page_label(p) == label),
            None,
        )
        if source is None:
            source = next(
                (p / "index.md" for p in parent.iterdir()
                 if p.is_dir() and p.name not in SKIP_DIRS
                 and (p / "index.md").is_file()
                 and section_label(p / "index.md") == label),
                None,
            )
        if source is None:
            continue
        cards.append(f"-   [**{label}**]({relative_url(source, parent)})\n\n    {description}")
    return cards


def replace_topics_block(content: str, cards: list[str]) -> str:
    match = TOPICS_HEADING.search(content)
    if match:
        next_match = NEXT_HEADING.search(content, match.end())
        end = next_match.start() if next_match else len(content)
        old_body = content[match.end():end]
        kept = []
        for line in old_body.splitlines():
            link = LINK_BULLET.match(line)
            if link:
                href = link.group(1).strip()
                if not href.startswith(("http://", "https://", "mailto:", "#")) and ".md" in href.lower():
                    continue
            if 'class="grid cards"' not in line and "</div>" not in line:
                kept.append(line)
        prose = "\n".join(kept).strip("\n")
        body = []
        if prose:
            body.append(prose)
        if cards:
            body.append('<div class="grid cards" markdown>\n\n' + "\n\n".join(cards) + '\n\n</div>')
        new_body = "\n\n" + "\n\n".join(body) + "\n" if body else "\n"
        return content[:match.start()] + "## Topics" + new_body + content[end:]
    if not cards:
        return content
    return content.rstrip() + '\n\n## Topics\n\n<div class="grid cards" markdown>\n\n' + "\n\n".join(cards) + "\n\n</div>\n"


def discover_indexes(root: Path) -> list[Path]:
    result = []
    for path in root.rglob("index.md"):
        parts = path.relative_to(root).parts[:-1]
        if any(part in SKIP_DIRS or part.startswith(".") for part in parts):
            continue
        result.append(path)
    return sorted(result)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Topics grid cards in index.md files.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"Repository root does not exist: {root}", file=sys.stderr)
        return 2

    changed = []
    scanned = 0
    for index_file in discover_indexes(root):
        scanned += 1
        current = index_file.read_text(encoding="utf-8")
        updated = replace_topics_block(current, topic_cards(index_file))
        if updated != current:
            changed.append(index_file)
            if not args.check:
                index_file.write_text(updated, encoding="utf-8", newline="\n")

    action = "would update" if args.check else "updated"
    print(f"Scanned {scanned} index.md files; {action} {len(changed)}.")
    for path in changed:
        print(f"  {path.relative_to(root).as_posix()}")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
