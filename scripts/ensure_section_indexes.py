#!/usr/bin/env python3
"""Create missing Knowledge Base section landing pages without overwriting content.

Run from the repository root:
    python scripts/ensure_section_indexes.py          # dry run
    python scripts/ensure_section_indexes.py --apply   # create/repair indexes

The script is intentionally conservative and idempotent. It creates missing
section index.md files, upgrades the known one-line Math placeholder, and can
move the legacy Photonics article from Electronics/index.md into a dedicated
Electronics/photonics/index.md while preserving its image assets.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

def math_template() -> str:
    lines = [
        "---", 'title: "Math"',
        'description: "Mathematics, probability, statistics, algorithms and open mathematical questions."',
        "tags:", "  - mathematics", "  - statistics", "  - probability", "  - mathematical-research", "---", "",
        "# Math", "",
        "This section collects mathematical ideas, methods and open questions, from foundational theory to practical statistical techniques.", "",
        "## Topics", "",
    ]
    candidates = [
        (DOCS / "math" / "Riemann Hypothesis.md", "Riemann Hypothesis", "Riemann%20Hypothesis.md", "the distribution of prime numbers and the zeros of the zeta function"),
        (DOCS / "math" / "Riemann Hypothesis (RH) for RSA.md", "Riemann Hypothesis (RH) for RSA", "Riemann%20Hypothesis%20%28RH%29%20for%20RSA.md", "notes exploring the relationship between the Riemann Hypothesis and RSA-related questions"),
        (DOCS / "math" / "statistics" / "index.md", "Statistics and optimization", "statistics/index.md", "Bayesian optimization, sampling methods and sensitivity analysis"),
    ]
    for path, label, href, description in candidates:
        if path.is_file():
            lines.append(f"- [{label}]({href}) — {description}.")
    return "\n".join(lines) + "\n"


def techniques_template() -> str:
    lines = [
        "---", 'title: "AI techniques"',
        'description: "Methods for modifying, steering, evaluating and improving artificial-intelligence models."',
        "tags:", "  - artificial-intelligence", "  - ai-techniques", "  - machine-learning", "  - model-editing", "---", "",
        "# AI techniques", "",
        "This section covers practical and research techniques that change how AI models behave, how they are evaluated, and how they are used in applications.", "",
        "## Topics", "",
    ]
    abliteration = DOCS / "AI" / "techniques" / "abliteration" / "index.md"
    flashalign = DOCS / "AI" / "techniques" / "abliteration" / "flashalign.md"
    if abliteration.is_file():
        lines.append("- [Abliteration](abliteration/index.md) — reducing refusal behaviour by editing refusal-related representations or model weights.")
    if flashalign.is_file():
        lines.append("- [FlashAlign](abliteration/flashalign.md) — a runtime alignment intervention associated with refusal-direction projection.")
    return "\n".join(lines) + "\n"


def theory_template() -> str:
    lines = [
        "---", 'title: "AI theory"',
        'description: "Theoretical foundations of artificial intelligence, learning, reasoning and intelligent agents."',
        "tags:", "  - artificial-intelligence", "  - ai-theory", "  - theoretical-computer-science", "  - machine-learning", "---", "",
        "# AI theory", "",
        "This section explores the mathematical and computational foundations of artificial intelligence, including formal models of learning, prediction and rational action.", "",
        "## Topics", "",
    ]
    if (DOCS / "AI" / "theory" / "aixi" / "index.md").is_file():
        lines.append("- [AIXI: universal artificial intelligence](aixi/index.md) — a theoretical agent based on universal prediction and sequential decision theory.")
    return "\n".join(lines) + "\n"


ELECTRONICS_TEMPLATE = '''---
title: "Electronics"
description: "Electronic systems, components, devices, circuits and technologies that connect to modern computing."
tags:
  - electronics
  - engineering
  - semiconductors
  - photonics
---

# Electronics

This section covers electronic components and systems, from semiconductor devices and circuits to optical and photonic technologies.

## Topics

<!-- AUTO-GENERATED SECTION LINKS START -->
<!-- Links to subtopics with their own index.md pages are added here by the section-index helper. -->
<!-- AUTO-GENERATED SECTION LINKS END -->
'''


def log(action: str, path: Path, detail: str = "") -> None:
    try:
        rel = path.relative_to(ROOT).as_posix()
    except ValueError:
        rel = str(path)
    print(f"{action}: {rel}" + (f" — {detail}" if detail else ""))


def ensure_file(path: Path, content: str, apply: bool, *, replace_stub: bool = False) -> bool:
    if not path.exists():
        log("CREATE" if apply else "WOULD CREATE", path)
        if apply:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="")
        return True

    existing = path.read_text(encoding="utf-8")
    stub = existing.strip() in {"", "# Math Knowledge Base", "# Math", "# Electronics", "# AI techniques", "# AI theory"}
    if replace_stub and stub:
        log("REPLACE" if apply else "WOULD REPLACE", path, "known placeholder landing page")
        if apply:
            path.write_text(content, encoding="utf-8", newline="")
        return True

    if not re.search(r"(?m)^tags:\s*$", existing) and existing.startswith("---\n"):
        # Never rewrite existing front matter here; existing content is preserved.
        log("KEEP", path, "already exists; no destructive changes made")
    else:
        log("KEEP", path, "already exists; no destructive changes made")
    return False


def discover_child_sections(folder: Path) -> list[tuple[str, str]]:
    topics: list[tuple[str, str]] = []
    if not folder.exists():
        return topics
    for child in sorted(folder.iterdir(), key=lambda p: p.name.casefold()):
        if not child.is_dir() or not (child / "index.md").is_file():
            continue
        index_text = (child / "index.md").read_text(encoding="utf-8", errors="replace")
        title_match = re.search(r"(?m)^title:\s*[\"']?(.+?)[\"']?\s*$", index_text)
        if not title_match:
            title_match = re.search(r"(?m)^#\s+(.+)$", index_text)
        title = title_match.group(1).strip().strip("\"'") if title_match else child.name.replace("-", " ").title()
        link = f"{child.name}/index.md"
        topics.append((title, link))
    return topics


def electronics_index(apply: bool) -> None:
    folder = DOCS / "Electronics"
    index = folder / "index.md"
    photon_dir = folder / "photonics"
    photon_index = photon_dir / "index.md"

    if index.exists():
        old = index.read_text(encoding="utf-8")
        looks_like_photonics_article = bool(
            re.search(r"(?m)^#\s+Photonics\s*$", old)
            or re.search(r"(?m)^title:\s*[\"']?Photonics[\"']?\s*$", old)
        )
        if looks_like_photonics_article and not photon_index.exists():
            migrated = re.sub(r"(\]\()\.?/?images/", r"\1../images/", old)
            # The original photonics page lives at Electronics/index.md. Move it
            # under Electronics/photonics while retaining Electronics/images.
            if not migrated.startswith("---\n"):
                migrated = '''---\ntitle: "Photonics"\ndescription: "The science and technology of generating, guiding, controlling and detecting light."
tags:\n  - photonics\n  - optics\n  - electronics\n  - semiconductor-technology\n---\n\n''' + migrated
            log("MOVE" if apply else "WOULD MOVE", index, "legacy Photonics article to Electronics/photonics/index.md")
            log("CREATE" if apply else "WOULD CREATE", photon_index, "preserve article and adjust relative image paths")
            if apply:
                photon_dir.mkdir(parents=True, exist_ok=True)
                photon_index.write_text(migrated, encoding="utf-8", newline="")
                index.write_text(ELECTRONICS_TEMPLATE, encoding="utf-8", newline="")
        else:
            log("KEEP", index, "already exists; no destructive changes made")
    else:
        ensure_file(index, ELECTRONICS_TEMPLATE, apply)

    # Add discovered child-section links inside the generated Electronics index.
    if index.exists() or apply:
        current = index.read_text(encoding="utf-8") if index.exists() else ELECTRONICS_TEMPLATE
        topics = discover_child_sections(folder)
        if topics:
            start = "<!-- AUTO-GENERATED SECTION LINKS START -->"
            end = "<!-- AUTO-GENERATED SECTION LINKS END -->"
            lines = [start]
            for title, link in topics:
                lines.append(f"- [{title}]({link})")
            lines.append(end)
            block = "\n".join(lines)
            if start in current and end in current:
                updated = re.sub(re.escape(start) + r".*?" + re.escape(end), block, current, flags=re.S)
            else:
                updated = current.rstrip() + "\n\n## Topics\n\n" + block + "\n"
            if updated != current:
                log("UPDATE" if apply else "WOULD UPDATE", index, "list child sections")
                if apply:
                    index.write_text(updated, encoding="utf-8", newline="")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write missing or placeholder section indexes")
    parser.add_argument("--check", action="store_true", help="return non-zero if any requested index is missing")
    args = parser.parse_args()

    if not DOCS.is_dir():
        print(f"ERROR: docs directory not found: {DOCS}", file=sys.stderr)
        return 2

    math_index = DOCS / "math" / "index.md"
    # The supplied repository had a one-line Math placeholder. Upgrade only
    # that exact placeholder; preserve any richer content from local edits.
    ensure_file(math_index, math_template(), args.apply, replace_stub=True)

    ensure_file(DOCS / "AI" / "techniques" / "index.md", techniques_template(), args.apply, replace_stub=True)
    ensure_file(DOCS / "AI" / "theory" / "index.md", theory_template(), args.apply, replace_stub=True)
    electronics_index(args.apply)

    expected = [
        DOCS / "math" / "index.md",
        DOCS / "AI" / "techniques" / "index.md",
        DOCS / "AI" / "theory" / "index.md",
        DOCS / "Electronics" / "index.md",
    ]
    missing = [p for p in expected if not p.exists()]
    if args.check:
        if missing:
            for path in missing:
                log("MISSING", path)
            return 1
        print("\nAll requested section index.md files exist.")
    elif not args.apply:
        print("\nDry run only. Re-run with --apply to write the changes.")
    else:
        print("\nSection index generation complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
