#!/usr/bin/env python3
"""Validate documentation references and repository hygiene.

Runs in CI (see .github/workflows/docs-check.yml) and locally:

    python3 .github/scripts/docs_check.py

Checks:
  1. Required community/health files exist.
  2. Every local link, image and srcset reference in Markdown resolves.
  3. Every in-repository anchor (#heading) points at a real heading.
  4. No file name contains a space (breaks URLs and tooling).
  5. Screenshot assets stay within a sane size budget.

Exits non-zero if any error is found; warnings never fail the build.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "NOTICE",
    "SECURITY.md",
    "PRIVACY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    ".gitignore",
]

# Screenshots referenced by the README should stay small enough for a fast page load.
IMAGE_BUDGET_KB = 200

SKIP_DIRS = {".git", "node_modules"}

MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
HTML_ATTR = re.compile(r'(?:src|srcset|href)="([^"]+)"')
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")

errors: list[str] = []
warnings: list[str] = []


def error(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def slugify(heading: str) -> str:
    """Approximate GitHub's heading anchor generation."""
    text = heading.strip().lower()
    text = re.sub(r"`|\*|_|\[|\]|\(|\)|:|\.|,|!|\?|\"|'|—|–", "", text)
    text = text.replace(" ", "-")
    return re.sub(r"[^a-z0-9\-]", "", text)


def headings_of(path: Path) -> set[str]:
    slugs: set[str] = set()
    seen: dict[str, int] = {}
    if not path.is_file():
        return slugs
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = HEADING.match(line)
        if not match:
            continue
        slug = slugify(match.group(2))
        # GitHub de-duplicates repeated headings with -1, -2, ...
        if slug in seen:
            seen[slug] += 1
            slugs.add(f"{slug}-{seen[slug]}")
        else:
            seen[slug] = 0
            slugs.add(slug)
    return slugs


def iter_markdown() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.md"):
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        files.append(path)
    return sorted(files)


def check_required_files() -> None:
    for name in REQUIRED_FILES:
        if not (ROOT / name).exists():
            error(f"missing required file: {name}")


def check_references(path: Path) -> None:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8", errors="replace")
    refs = MARKDOWN_LINK.findall(text) + HTML_ATTR.findall(text)

    for ref in refs:
        if ref.startswith(("http://", "https://", "mailto:", "//", "data:")):
            continue
        if ref.startswith("#"):
            target_file, anchor = path, ref[1:]
        else:
            target_part, _, anchor = ref.partition("#")
            # Strip a cache-busting query string (?v=3, ?raw=true) before resolving.
            target_part = target_part.split("?", 1)[0]
            target_file = (path.parent / target_part).resolve()
            if not target_file.exists():
                error(f"{rel}: broken link -> {ref}")
                continue
            if target_file.is_dir():
                continue

        if anchor and target_file.suffix.lower() == ".md":
            if anchor not in headings_of(target_file):
                error(f"{rel}: anchor not found -> {ref}")


def check_file_names() -> None:
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.is_file() and " " in path.name:
            error(f"file name contains a space: {rel}")


def check_image_budget() -> None:
    screenshots = ROOT / "assets" / "screenshots"
    if not screenshots.is_dir():
        return
    total = 0
    for path in sorted(screenshots.iterdir()):
        if not path.is_file():
            continue
        size_kb = path.stat().st_size / 1024
        total += size_kb
        if size_kb > IMAGE_BUDGET_KB:
            warn(f"{path.relative_to(ROOT)} is {size_kb:.0f} KB (budget {IMAGE_BUDGET_KB} KB)")
    if total > 1500:
        warn(f"screenshots total {total:.0f} KB; consider recompressing (target < 1200 KB)")


def main() -> int:
    check_required_files()
    check_file_names()
    for md in iter_markdown():
        check_references(md)
    check_image_budget()

    for message in warnings:
        print(f"WARNING: {message}")
    for message in errors:
        print(f"ERROR:   {message}")

    if errors:
        print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"OK — no problems found ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
