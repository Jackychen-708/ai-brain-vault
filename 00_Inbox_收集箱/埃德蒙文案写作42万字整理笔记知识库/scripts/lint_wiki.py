#!/usr/bin/env python3
"""Automated health-check linter for the Edmond Copywriting LLM Wiki."""

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_ORIG = ROOT / "raw-original"
RAW_AI = ROOT / "raw-ai"
RAW_HUMAN = ROOT / "raw-human"
WIKI = ROOT / "wiki"

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
WIKILINK_RE = re.compile(r"\[\[[^\]]+\]\]")
ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff]")

REQUIRED_RAW_AI_KEYS = {"id", "title", "lesson", "domain", "type", "summary", "source"}
REQUIRED_WIKI_KEYS = {"id", "title", "domain", "type", "stage", "status", "summary", "sources"}


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    block = text[4:end]
    keys = set()
    for line in block.splitlines():
        m = re.match(r"^([a-zA-Z0-9_-]+)\s*:", line)
        if m:
            keys.add(m.group(1))
    return keys


def check_links(md_path: Path, text: str, errors: list):
    # Strip code blocks before checking links
    cleaned = re.sub(r"```[\s\S]*?```", "", text)
    if WIKILINK_RE.search(cleaned):
        errors.append(f"[WIKILINK_FORBIDDEN] {md_path.relative_to(ROOT)} contains Obsidian [[wikilink]] syntax")
    for m in LINK_RE.finditer(cleaned):
        href = m.group(1).strip()
        if not href or href.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_part = href.split("#", 1)[0].strip()
        if not target_part:
            continue
        resolved = (md_path.parent / target_part).resolve()
        if not resolved.exists():
            errors.append(f"[BROKEN_LINK] {md_path.relative_to(ROOT)} -> {href}")


def main():
    errors = []
    warnings = []

    orig_files = sorted(RAW_ORIG.glob("[0-9][0-9]-*.md"))
    ai_files = sorted(RAW_AI.glob("[0-9][0-9]-*.md"))
    human_files = sorted(RAW_HUMAN.glob("[0-9][0-9]-*.md"))

    print(f"Counts -> raw-original: {len(orig_files)}, raw-ai: {len(ai_files)}, raw-human: {len(human_files)}")
    if len(ai_files) != len(orig_files):
        errors.append(f"[COUNT_MISMATCH] raw-ai has {len(ai_files)} files, expected {len(orig_files)}")
    if len(human_files) != len(orig_files):
        errors.append(f"[COUNT_MISMATCH] raw-human has {len(human_files)} files, expected {len(orig_files)}")

    # Check raw-ai files
    for p in ai_files:
        txt = p.read_text(encoding="utf-8")
        if ZERO_WIDTH_RE.search(txt):
            errors.append(f"[ZERO_WIDTH] {p.relative_to(ROOT)}")
        keys = parse_frontmatter(txt)
        if keys is None:
            errors.append(f"[NO_FRONTMATTER] {p.relative_to(ROOT)}")
        else:
            missing = REQUIRED_RAW_AI_KEYS - keys
            if missing:
                errors.append(f"[MISSING_KEYS] {p.relative_to(ROOT)}: {sorted(missing)}")
        check_links(p, txt, errors)

    # Check raw-human files
    for p in human_files:
        txt = p.read_text(encoding="utf-8")
        if ZERO_WIDTH_RE.search(txt):
            errors.append(f"[ZERO_WIDTH] {p.relative_to(ROOT)}")
        if len(txt.strip()) < 800:
            warnings.append(f"[SHORT_HUMAN] {p.relative_to(ROOT)} ({len(txt)} chars)")
        check_links(p, txt, errors)

    # Check wiki files
    wiki_pages = sorted(
        p for p in WIKI.rglob("*.md")
        if p.name not in ("index.md", "log.md", "README.md")
    )
    print(f"Wiki content pages: {len(wiki_pages)}")
    if not wiki_pages:
        errors.append("[NO_WIKI_PAGES] wiki/ has no content pages")

    for p in wiki_pages:
        txt = p.read_text(encoding="utf-8")
        if ZERO_WIDTH_RE.search(txt):
            errors.append(f"[ZERO_WIDTH] {p.relative_to(ROOT)}")
        keys = parse_frontmatter(txt)
        if keys is None:
            errors.append(f"[NO_FRONTMATTER] {p.relative_to(ROOT)}")
        else:
            missing = REQUIRED_WIKI_KEYS - keys
            if missing:
                errors.append(f"[MISSING_KEYS] {p.relative_to(ROOT)}: {sorted(missing)}")
        check_links(p, txt, errors)

    # Check wiki/index.md coverage
    index_path = WIKI / "index.md"
    if not index_path.exists():
        errors.append("[MISSING_INDEX] wiki/index.md does not exist")
    else:
        idx_txt = index_path.read_text(encoding="utf-8")
        check_links(index_path, idx_txt, errors)
        indexed_targets = set()
        for m in LINK_RE.finditer(idx_txt):
            href = m.group(1).split("#", 1)[0].strip()
            if href and not href.startswith(("http://", "https://")):
                indexed_targets.add((index_path.parent / href).resolve())
        for p in wiki_pages:
            if p.resolve() not in indexed_targets:
                errors.append(f"[UNINDEXED_PAGE] {p.relative_to(ROOT)} is not linked in wiki/index.md")

    # Check wiki/log.md
    log_path = WIKI / "log.md"
    if not log_path.exists():
        errors.append("[MISSING_LOG] wiki/log.md does not exist")

    print(f"\nLint finished: {len(errors)} errors, {len(warnings)} warnings")
    for w in warnings[:20]:
        print("  WARN:", w)
    for e in errors[:40]:
        print("  ERR :", e)
    if len(errors) > 40:
        print(f"  ... and {len(errors) - 40} more errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
