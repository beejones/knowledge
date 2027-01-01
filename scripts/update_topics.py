#!/usr/bin/env python3
"""Regenerate Topics sections as Material for MkDocs description cards.

Each card takes its title and short description from the linked Markdown page:
- YAML front matter `title` and `description`, when available;
- otherwise the page's first useful paragraph;
- otherwise a short section-specific fallback description.

Run from the repository root:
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
from typing import Dict, List, Optional, Tuple

SKIP_DIRS = {
    ".git", ".github", ".venv", "venv", "node_modules", "site",
    "build", "dist", "__pycache__", "patches", "scripts",
}
TOPICS_HEADING = re.compile(r"(?m)^##[ \t]+Topics[ \t]*$", re.IGNORECASE)
NEXT_HEADING = re.compile(r"(?m)^#{1,2}[ \t]+")
LINK_BULLET = re.compile(r"^\s*[-*+]\s+.*?\[[^\]]+\]\(([^)]+)\)")


def clean_inline_markdown(value: str) -> str:
    """Turn a Markdown fragment into one readable plain-text sentence."""
    value = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"`([^`]*)`", r"\1", value)
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[*_~]", "", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip(" \t\r\n-—:;,.|")


def truncate_description(value: str, limit: int = 170) -> str:
    value = clean_inline_markdown(value)
    if len(value) <= limit:
        return value
    shortened = value[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return (shortened or value[: limit - 1].rstrip()) + "…"


def parse_front_matter(content: str) -> Dict[str, str]:
    """Read title/description from YAML front matter without requiring PyYAML."""
    if not content.startswith("---\n"):
        return {}
    end = content.find("\n---", 4)
    if end < 0:
        return {}
    raw = content[4:end]

    # Prefer the YAML parser already installed with MkDocs, but keep a
    # standard-library fallback so the helper can run in a plain Python setup.
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw) or {}
        if isinstance(data, dict):
            return {
                key: str(data[key]).strip()
                for key in ("title", "description")
                if data.get(key) is not None and not isinstance(data.get(key), (dict, list))
            }
    except Exception:
        pass

    result: Dict[str, str] = {}
    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        match = re.match(r"^(title|description):\s*(.*)$", lines[i])
        if not match:
            i += 1
            continue
        key, value = match.groups()
        value = value.strip()
        if value in {"|", "|-", "|+", ">", ">-", ">+"}:
            collected: List[str] = []
            i += 1
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith((" ", "\t"))):
                if lines[i].strip():
                    collected.append(lines[i].strip())
                i += 1
            result[key] = " ".join(collected)
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        result[key] = value
        i += 1
    return result


def first_useful_paragraph(content: str, stop_at_topics: bool = False) -> str:
    """Return the first prose paragraph after the first H1 heading."""
    if content.startswith("---\n"):
        end = content.find("\n---", 4)
        if end >= 0:
            content = content[end + 4 :]

    lines = content.splitlines()
    has_h1 = any(re.match(r"^#\s+", line.strip()) for line in lines)
    seen_h1 = not has_h1
    paragraph: List[str] = []

    def is_non_prose(line: str) -> bool:
        stripped = line.strip()
        return (
            not stripped
            or stripped.startswith(("#", "!", "<", "|", ">", "```", "~~~", "---", "- ", "* ", "+ "))
            or bool(re.match(r"^\d+[.)]\s", stripped))
        )

    for line in lines:
        stripped = line.strip()
        if not seen_h1:
            if re.match(r"^#\s+", stripped):
                seen_h1 = True
            continue
        if stop_at_topics and re.match(r"^##\s+Topics\s*$", stripped, re.IGNORECASE):
            break
        if not stripped:
            if paragraph:
                break
            continue
        if is_non_prose(line):
            if paragraph:
                break
            continue
        paragraph.append(stripped)

    return clean_inline_markdown(" ".join(paragraph))


def humanize_filename(value: str) -> str:
    value = re.sub(r"#U([0-9A-Fa-f]{4,8})", lambda m: chr(int(m.group(1), 16)), value)
    value = re.sub(r"[-_]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def page_metadata(markdown_file: Path, is_section: bool = False) -> Tuple[str, str]:
    content = markdown_file.read_text(encoding="utf-8", errors="replace")
    front = parse_front_matter(content)

    title = clean_inline_markdown(front.get("title", ""))
    if not title:
        h1 = re.search(r"(?m)^#\s+(.+?)\s*$", content)
        if h1:
            title = clean_inline_markdown(h1.group(1))
            title = re.sub(r"\s+Knowledge Base$", "", title, flags=re.IGNORECASE).strip()
    if not title:
        title = humanize_filename(markdown_file.stem)

    description = truncate_description(front.get("description", ""))
    if not description:
        description = truncate_description(first_useful_paragraph(content, stop_at_topics=is_section))
    if not description:
        if is_section:
            description = "Browse articles and related sections about " + title + "."
        else:
            body = content
            if body.startswith("---\n"):
                front_matter_end = body.find("\n---", 4)
                if front_matter_end >= 0:
                    body = body[front_matter_end + 4 :]
            if not body.strip():
                description = "Content for this topic has not been added yet."
            else:
                description = "A reference note about " + title + "."
    return title, description


def relative_url(path: Path, parent: Path) -> str:
    relative = path.relative_to(parent).as_posix()
    return urllib.parse.quote(relative, safe="/-._~")


def topic_entries(index_file: Path) -> List[Tuple[str, str, str]]:
    """Return (sort key, title, rendered card) tuples for direct children."""
    parent = index_file.parent
    entries: List[Tuple[str, str, str]] = []

    for child in parent.iterdir():
        if child.is_file() and child.suffix.lower() == ".md" and child.name.lower() != "index.md":
            title, description = page_metadata(child)
            href = relative_url(child, parent)
            card = f"-   **[{title}]({href})**\n\n    {description}"
            entries.append((title.casefold(), title, card))

    for child in parent.iterdir():
        if child.is_dir() and child.name not in SKIP_DIRS and not child.name.startswith("."):
            child_index = child / "index.md"
            if child_index.is_file():
                title, description = page_metadata(child_index, is_section=True)
                href = relative_url(child_index, parent)
                card = f"-   **[{title}]({href})**\n\n    {description}"
                entries.append((title.casefold(), title, card))

    entries.sort(key=lambda item: (item[0], item[1]))
    return entries


def remove_previous_generated_content(old_body: str) -> str:
    """Keep explanatory prose but remove old generated links/cards."""
    lines = old_body.splitlines()
    kept: List[str] = []
    in_grid = False
    skip_indented_description = False

    for line in lines:
        stripped = line.strip()
        if re.search(r'<div\b[^>]*class=["\'][^"\']*\bgrid\b[^"\']*["\'][^>]*>', stripped):
            in_grid = True
            skip_indented_description = False
            continue
        if in_grid:
            if stripped.lower() == "</div>":
                in_grid = False
            continue

        link = LINK_BULLET.match(line)
        if link:
            href = link.group(1).strip()
            if not href.startswith(("http://", "https://", "mailto:", "#")) and ".md" in href.lower():
                skip_indented_description = True
                continue

        if skip_indented_description:
            if not stripped or line.startswith((" ", "\t")):
                continue
            skip_indented_description = False

        kept.append(line)

    return "\n".join(kept).strip("\n")


def render_cards(entries: List[Tuple[str, str, str]]) -> str:
    if not entries:
        return ""
    cards = "\n\n".join(card for _, _, card in entries)
    return (
        '<div class="grid cards" markdown>\n\n'
        + cards
        + "\n\n</div>"
    )


def replace_topics_block(content: str, entries: List[Tuple[str, str, str]]) -> str:
    match = TOPICS_HEADING.search(content)
    cards = render_cards(entries)

    if match:
        next_match = NEXT_HEADING.search(content, match.end())
        end = next_match.start() if next_match else len(content)
        old_body = content[match.end() : end]
        prose = remove_previous_generated_content(old_body)
        pieces = [piece for piece in (prose, cards) if piece]
        new_body = "\n\n" + "\n\n".join(pieces) + "\n" if pieces else "\n"
        return content[: match.start()] + "## Topics" + new_body + content[end:]

    if not cards:
        return content
    return content.rstrip() + "\n\n## Topics\n\n" + cards + "\n"


def discover_indexes(root: Path) -> List[Path]:
    result: List[Path] = []
    for index_file in root.rglob("index.md"):
        relative_parts = index_file.relative_to(root).parts
        if any(part in SKIP_DIRS or part.startswith(".") for part in relative_parts[:-1]):
            continue
        result.append(index_file)
    return sorted(result)


def main() -> int:
    parser = argparse.ArgumentParser(description="Regenerate Topics card panes in index.md files.")
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parent.parent,
        help="repository root (defaults to the parent of this script's directory)",
    )
    parser.add_argument("--check", action="store_true", help="report files needing updates without writing")
    args = parser.parse_args()

    root = args.root.resolve()
    if not root.is_dir():
        print(f"Repository root does not exist: {root}", file=sys.stderr)
        return 2

    changed: List[Path] = []
    scanned = 0
    for index_file in discover_indexes(root):
        scanned += 1
        current = index_file.read_text(encoding="utf-8")
        entries = topic_entries(index_file)
        updated = replace_topics_block(current, entries)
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
