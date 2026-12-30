#!/usr/bin/env python3
"""Audit Markdown YAML front matter and page tags throughout a MkDocs docs tree.

Run from the repository root:
    python scripts/check_markdown_frontmatter.py
    python scripts/check_markdown_frontmatter.py --docs-dir docs

The checker is read-only. It reports:
- missing YAML front matter;
- malformed YAML (including duplicate mapping keys);
- front matter that is not a YAML mapping;
- missing, empty, or incorrectly formatted tags.

A successful exit (0) means every Markdown file has valid front matter and a
non-empty list of string tags. Any issues produce exit status 1.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml


class UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate keys instead of silently overriding them."""


def _construct_unique_mapping(loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in mapping
        except TypeError as exc:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping", node.start_mark,
                "found an unhashable mapping key", key_node.start_mark,
            ) from exc
        if duplicate:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping", node.start_mark,
                f"found duplicate key {key!r}", key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


def extract_front_matter(text: str) -> tuple[str | None, str | None]:
    """Return (front_matter, error); front matter must start on the first line."""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing YAML front matter (expected opening --- on line 1)"

    for index in range(1, len(lines)):
        if lines[index].strip() in {"---", "..."}:
            return "\n".join(lines[1:index]), None

    return None, "front matter is not closed (missing closing ---)"


def validate_file(path: Path) -> list[str]:
    issues: list[str] = []
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as exc:
        return [f"cannot decode as UTF-8: {exc}"]
    except OSError as exc:
        return [f"cannot read file: {exc}"]

    front_matter, extraction_error = extract_front_matter(text)
    if extraction_error:
        return [extraction_error]

    try:
        metadata = yaml.load(front_matter, Loader=UniqueKeyLoader)
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        if mark is not None:
            location = f"front matter line {mark.line + 1}, column {mark.column + 1}"
        else:
            location = "front matter"
        problem = getattr(exc, "problem", None) or str(exc).splitlines()[0]
        return [f"invalid YAML at {location}: {problem}"]

    if not isinstance(metadata, dict):
        return ["front matter must contain YAML key/value fields"]

    tags = metadata.get("tags")
    if tags is None:
        issues.append("missing tags field")
    elif not isinstance(tags, list):
        issues.append("tags must be a YAML list (one tag per '- ' line)")
    elif not tags:
        issues.append("tags list is empty")
    else:
        non_string = [repr(tag) for tag in tags if not isinstance(tag, str)]
        if non_string:
            issues.append("tags must all be strings; invalid values: " + ", ".join(non_string))
        empty = [str(i + 1) for i, tag in enumerate(tags) if isinstance(tag, str) and not tag.strip()]
        if empty:
            issues.append("tags contains blank entries at positions: " + ", ".join(empty))
        normalized = [tag.strip().casefold() for tag in tags if isinstance(tag, str) and tag.strip()]
        if len(normalized) != len(set(normalized)):
            issues.append("tags contains duplicates (case-insensitive)")
        invalid = [tag for tag in tags if isinstance(tag, str) and tag.strip() and tag.strip() != tag.strip().lower()]
        if invalid:
            issues.append("tags should use lowercase names: " + ", ".join(repr(tag) for tag in invalid))

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs-dir", type=Path, default=Path("docs"), help="MkDocs documentation directory (default: docs)")
    args = parser.parse_args()

    docs_dir = args.docs_dir.resolve()
    if not docs_dir.is_dir():
        print(f"ERROR: docs directory not found: {docs_dir}", file=sys.stderr)
        return 2

    files = sorted(docs_dir.rglob("*.md"))
    problem_count = 0
    missing_tag_count = 0
    yaml_error_count = 0

    for path in files:
        issues = validate_file(path)
        if not issues:
            continue
        problem_count += 1
        relative = path.relative_to(docs_dir).as_posix()
        print(f"\n{relative}")
        for issue in issues:
            print(f"  ERROR: {issue}")
            if "tags" in issue:
                missing_tag_count += 1
            if "YAML" in issue or "front matter" in issue:
                yaml_error_count += 1

    print("\nAudit summary")
    print(f"  Markdown files scanned: {len(files)}")
    print(f"  Files with issues:      {problem_count}")
    print(f"  Front matter/YAML issues: {yaml_error_count}")
    print(f"  Tag issues:             {missing_tag_count}")

    if problem_count:
        print("\nAudit FAILED. Fix the reported source Markdown files, then run this check again.")
        return 1
    print("\nAudit PASSED. Every Markdown file has valid YAML front matter and a non-empty tag list.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
