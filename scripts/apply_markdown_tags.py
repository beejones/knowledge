#!/usr/bin/env python3
"""Add consistent YAML tags to Markdown pages under docs/.

The script uses a curated topic map for known Knowledge Base pages and a
conservative path/title/content fallback for pages added later. Existing tags
are preserved. Run from the repository root:

    python scripts/apply_markdown_tags.py          # dry run
    python scripts/apply_markdown_tags.py --apply  # write front matter
    python scripts/apply_markdown_tags.py --check  # report pages still without tags
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Iterable

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
DOCS_DIR = REPO_ROOT / "docs"
TAG_MAP_PATH = SCRIPT_DIR / "markdown_page_tags.json"

# Broad subject tags used only when a page is new and has no curated entry.
SECTION_TAGS = {
    "ai": ["artificial-intelligence"],
    "AI": ["artificial-intelligence"],
    "astronomy": ["astronomy", "space-science"],
    "Astronomy": ["astronomy", "space-science"],
    "books": ["books", "book-notes"],
    "Electronics": ["electronics"],
    "electronics": ["electronics"],
    "Energy": ["energy"],
    "energy": ["energy"],
    "Math": ["mathematics"],
    "math": ["mathematics"],
    "movies": ["film", "cinema"],
    "robots": ["robotics"],
    "science": ["science"],
    "Science": ["science"],
    "architecture": ["architecture"],
    "governance": ["governance"],
}

KEYWORD_TAGS = {
    "consciousness": ["consciousness", "philosophy-of-mind"],
    "nonlocal": ["nonlocal-consciousness"],
    "savant": ["acquired-savant-syndrome", "neuroscience"],
    "brain": ["neuroscience"],
    "neural": ["neuroscience", "artificial-neural-networks"],
    "anthropic": ["anthropic", "artificial-intelligence"],
    "claude": ["anthropic", "artificial-intelligence"],
    "cryptography": ["cryptography", "cybersecurity"],
    "quantum": ["quantum-physics"],
    "energy": ["energy"],
    "solar": ["solar-system"],
    "oort": ["oort-cloud", "solar-system"],
    "fermi": ["fermi-paradox", "extraterrestrial-life"],
    "drake": ["drake-equation", "extraterrestrial-life"],
    "photonics": ["photonics", "optics"],
    "tesla": ["nikola-tesla", "science-history"],
    "golem": ["golem-of-prague", "folklore"],
    "prague": ["prague", "czech-republic"],
    "savant": ["acquired-savant-syndrome"],
    "dream": ["dream-research", "neuroscience"],
    "remote": ["remote-viewing", "parapsychology"],
    "ganzfeld": ["ganzfeld-experiment", "parapsychology"],
    "stargate": ["stargate-project", "remote-viewing"],
    "menger": ["fractals", "mathematics"],
    "koch": ["fractals", "mathematics"],
    "blade": ["blade-runner", "film"],
    "robot": ["robotics"],
    "gear": ["mechanical-engineering"],
}

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "by", "for", "from", "how",
    "in", "index", "is", "of", "on", "or", "the", "to", "what", "why",
    "with", "overview", "documented", "notes", "page", "concepts", "topic",
}


def load_curated_map() -> dict[str, list[str]]:
    try:
        raw = json.loads(TAG_MAP_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Cannot load curated tag map {TAG_MAP_PATH}: {exc}") from exc
    return {str(k).replace("\\", "/"): list(v) for k, v in raw.items()}


def front_matter_bounds(text: str) -> tuple[int, int, str] | None:
    """Return (opening index, closing-line start, newline) for YAML front matter."""
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    body_start = len(bom)
    if not text.startswith("---", body_start):
        return None
    first_end = text.find("\n", body_start)
    if first_end < 0:
        return None
    pos = first_end + 1
    for line in text[pos:].splitlines(keepends=True):
        stripped = line.rstrip("\r\n")
        if stripped in {"---", "..."}:
            return body_start, pos, "\r\n" if "\r\n" in text[:pos] else "\n"
        pos += len(line)
    return None


def has_tags(text: str) -> bool:
    bounds = front_matter_bounds(text)
    if bounds is None:
        return False
    _, close_start, _ = bounds
    bom_len = 1 if text.startswith("\ufeff") else 0
    front = text[bom_len:close_start]
    lines = front.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^tags\s*:\s*(.*?)\s*$", line)
        if not match:
            continue
        inline_value = match.group(1).split(" #", 1)[0].strip()
        if inline_value and inline_value not in {"[]", "null", "~"}:
            return True
        # A non-empty block list is also a valid existing tag declaration.
        for child in lines[index + 1:]:
            if child and not child[0].isspace() and not child.lstrip().startswith("#"):
                break
            if re.match(r"^\s+-\s*\S", child):
                return True
        return False
    return False


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value


def infer_tags(path: Path, text: str, docs_dir: Path) -> list[str]:
    rel = path.relative_to(docs_dir)
    parts = rel.parts
    title_match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    title = title_match.group(1) if title_match else path.stem
    haystack = f"{rel.as_posix()} {title} {text[:12000]}".casefold()

    tags: list[str] = []
    if "the secret of the secrets - dan brown" in str(rel).casefold():
        tags.extend(["dan-brown", "the-secret-of-secrets", "book-notes"])

    for part in parts[:-1]:
        for tag in SECTION_TAGS.get(part, []):
            if tag not in tags:
                tags.append(tag)

    for word, values in KEYWORD_TAGS.items():
        if word in haystack:
            for tag in values:
                if tag not in tags:
                    tags.append(tag)

    topic = slugify(path.stem)
    if topic and topic not in STOP_WORDS and topic not in tags:
        tags.append(topic)

    # Add a broad document-type tag only when the page otherwise has too few.
    if len(tags) < 3:
        tags.append("knowledge-base")
    return tags[:7]


def make_front_matter(text: str, tags: Iterable[str]) -> str:
    newline = "\r\n" if "\r\n" in text else "\n"
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    if bom:
        text = text[len(bom):]
    block = ["---", "tags:"]
    block.extend(f"  - {tag}" for tag in tags)
    block.extend(["---", ""])
    prefix = newline.join(block) + newline
    return bom + prefix + text


def add_tags_to_existing_front_matter(text: str, tags: Iterable[str]) -> str:
    bounds = front_matter_bounds(text)
    if bounds is None:
        return make_front_matter(text, tags)
    _, close_start, newline = bounds
    bom_len = 1 if text.startswith("\ufeff") else 0
    front = text[bom_len:close_start]
    lines = front.splitlines(keepends=True)
    tag_line = next((i for i, line in enumerate(lines) if re.match(r"^tags\s*:", line)), None)
    tag_block = "tags:" + newline + "".join(f"  - {tag}" + newline for tag in tags)
    if tag_line is not None:
        # Replace an existing empty tags key rather than creating duplicate YAML keys.
        end = tag_line + 1
        while end < len(lines):
            candidate = lines[end].rstrip("\r\n")
            if candidate and not candidate[0].isspace() and not candidate.lstrip().startswith("#"):
                break
            if not candidate or candidate.lstrip().startswith("#") or candidate[0].isspace():
                end += 1
            else:
                break
        replacement = lines[:tag_line] + [tag_block] + lines[end:]
        revised_front = "".join(replacement)
        return text[:bom_len] + revised_front + text[close_start:]
    return text[:close_start] + tag_block + text[close_start:]


def main() -> int:
    parser = argparse.ArgumentParser(description="Add topic tags to Markdown pages under docs/.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="write missing tags to Markdown files")
    mode.add_argument("--check", action="store_true", help="fail if any Markdown page has no tags")
    parser.add_argument("--docs-dir", type=Path, default=DOCS_DIR, help="documentation directory (default: docs)")
    args = parser.parse_args()

    docs_dir = args.docs_dir.resolve()
    if not docs_dir.is_dir():
        print(f"ERROR: documentation directory not found: {docs_dir}", file=sys.stderr)
        return 2

    curated = load_curated_map()
    pages = sorted(docs_dir.rglob("*.md"))
    already_tagged = 0
    updated = 0
    mapped = 0
    inferred = 0
    remaining: list[str] = []

    for path in pages:
        try:
            original = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            print(f"SKIP (not UTF-8): {path.relative_to(DOCS_DIR)}")
            continue
        if has_tags(original):
            already_tagged += 1
            continue

        rel = path.relative_to(REPO_ROOT).as_posix() if path.is_relative_to(REPO_ROOT) else (Path("docs") / path.relative_to(docs_dir)).as_posix()
        tags = curated.get(rel)
        if tags:
            mapped += 1
        else:
            tags = infer_tags(path, original, docs_dir)
            inferred += 1
            remaining.append(rel)
        revised = add_tags_to_existing_front_matter(original, tags)
        print(f"{'UPDATE' if args.apply else 'WOULD UPDATE'} [{ 'curated' if rel in curated else 'inferred' }] {rel}: {', '.join(tags)}")
        if args.apply and revised != original:
            path.write_text(revised, encoding="utf-8", newline="")
            updated += 1

    print("\nSummary")
    print(f"  Markdown pages scanned: {len(pages)}")
    print(f"  Already had tags:       {already_tagged}")
    print(f"  Curated tags added:     {mapped}")
    print(f"  Inferred tags added:    {inferred}")
    if args.apply:
        print(f"  Files updated:          {updated}")
    else:
        print("  No files changed (dry run). Use --apply to write tags.")
    if remaining:
        print("\nPages using inferred tags (review these):")
        for name in remaining:
            print(f"  {name}")

    if args.check:
        missing = [p for p in pages if not has_tags(p.read_text(encoding="utf-8"))]
        if missing:
            print(f"\nERROR: {len(missing)} pages still lack tags.", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
