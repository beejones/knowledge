#!/usr/bin/env python3
"""Regenerate the Topics lists in section index.md files.

The script discovers Markdown pages and child sections from the repository
structure. It updates only the content of existing/created ``## Topics``
sections and preserves other text in each index file.

Run from anywhere:
    python3 scripts/update_topics.py

Preview without changing files:
    python3 scripts/update_topics.py --check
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
LINK_BULLET = re.compile(r"^\s*[-*+]\s+\[[^\]]+\]\(([^)]+)\)")
UNICODE_TOKEN = re.compile(r"#U([0-9A-Fa-f]{4,8})")


def decode_filename_tokens(value: str) -> str:
    def replace(match: re.Match[str]) -> str:
        try:
            return chr(int(match.group(1), 16))
        except (ValueError, OverflowError):
            return match.group(0)

    return UNICODE_TOKEN.sub(replace, value)


def page_label(markdown_file: Path) -> str:
    return re.sub(r"\s+", " ", decode_filename_tokens(markdown_file.stem)).strip()


def section_label(index_file: Path) -> str:
    content = index_file.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(?m)^#\s+(.+?)\s*$", content)
    if match:
        label = match.group(1).strip()
        label = re.sub(r"\s+Knowledge Base$", "", label, flags=re.IGNORECASE).strip()
        return label
    return index_file.parent.name.replace("-", " ").replace("_", " ").title()


def relative_url(path: Path, parent: Path) -> str:
    relative = path.relative_to(parent).as_posix()
    return urllib.parse.quote(relative, safe="/-._~")


def topic_entries(index_file: Path) -> list[str]:
    parent = index_file.parent
    entries: list[tuple[str, str]] = []

    for child in parent.iterdir():
        if child.is_file() and child.suffix.lower() == ".md" and child.name.lower() != "index.md":
            label = page_label(child)
            entries.append((label.casefold(), f"- [{label}]({relative_url(child, parent)})"))

    for child in parent.iterdir():
        if child.is_dir() and child.name not in SKIP_DIRS:
            child_index = child / "index.md"
            if child_index.is_file():
                label = section_label(child_index)
                entries.append((label.casefold(), f"- [{label}]({relative_url(child_index, parent)})"))

    entries.sort(key=lambda item: (item[0], item[1]))
    return [line for _, line in entries]


def replace_topics_block(content: str, generated_links: list[str]) -> str:
    """Insert or refresh Topics links while retaining non-link prose."""
    match = TOPICS_HEADING.search(content)
    if match:
        # The Topics section ends at the next H1/H2 heading or EOF.
        next_match = NEXT_HEADING.search(content, match.end())
        end = next_match.start() if next_match else len(content)
        old_body = content[match.end():end]
        old_lines = old_body.splitlines()

        # Keep explanatory prose and non-Markdown/internal-link bullets.
        kept_lines: list[str] = []
        for line in old_lines:
            link_match = LINK_BULLET.match(line)
            if link_match:
                href = link_match.group(1).strip()
                # Replace only relative Markdown page links. Preserve external
                # links and fragment links that may be intentional references.
                if not href.startswith(("http://", "https://", "mailto:", "#")) and ".md" in href.lower():
                    continue
            kept_lines.append(line)

        prose = "\n".join(kept_lines).strip("\n")
        new_body_parts = []
        if prose:
            new_body_parts.append(prose)
        if generated_links:
            new_body_parts.append("\n".join(generated_links))
        new_body = "\n\n" + "\n\n".join(new_body_parts) + "\n" if new_body_parts else "\n"
        return content[:match.start()] + "## Topics" + new_body + content[end:]

    if not generated_links:
        return content
    return content.rstrip() + "\n\n## Topics\n\n" + "\n".join(generated_links) + "\n"


def discover_indexes(root: Path) -> list[Path]:
    result: list[Path] = []
    for index_file in root.rglob("index.md"):
        relative_parts = index_file.relative_to(root).parts
        if any(part in SKIP_DIRS or part.startswith(".") for part in relative_parts[:-1]):
            continue
        result.append(index_file)
    return sorted(result)


def main() -> int:
    parser = argparse.ArgumentParser(description="Regenerate Topics sections in repository index.md files.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (defaults to the parent of this script's directory)")
    parser.add_argument("--check", action="store_true", help="report files needing updates without writing")
    args = parser.parse_args()

    root = args.root.resolve()
    if not root.is_dir():
        print(f"Repository root does not exist: {root}", file=sys.stderr)
        return 2

    changed: list[Path] = []
    scanned = 0
    for index_file in discover_indexes(root):
        scanned += 1
        current = index_file.read_text(encoding="utf-8")
        updated = replace_topics_block(current, topic_entries(index_file))
        if updated != current:
            changed.append(index_file)
            if not args.check:
                index_file.write_text(updated, encoding="utf-8", newline="\n")

    action = "would update" if args.check else "updated"
    print(f"Scanned {scanned} index.md files; {action} {len(changed)}.")
    for path in changed:
        print(f"  {path.relative_to(root).as_posix()}")
    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
