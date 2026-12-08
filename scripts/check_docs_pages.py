#!/usr/bin/env python3
"""Fail when docs.json names a page that has no markdown file."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def collect_pages(node, found):
    if isinstance(node, dict):
        pages = node.get("pages")
        if isinstance(pages, list):
            for item in pages:
                if isinstance(item, str):
                    found.append(item)
                else:
                    collect_pages(item, found)
        for key, value in node.items():
            if key != "pages":
                collect_pages(value, found)
    elif isinstance(node, list):
        for item in node:
            collect_pages(item, found)


def main():
    config = json.loads((ROOT / "docs.json").read_text())
    pages = []
    collect_pages(config.get("navigation", {}), pages)
    missing = []
    for page in pages:
        if page.startswith("http://") or page.startswith("https://"):
            continue
        markdown = ROOT / f"{page}.md"
        mdx = ROOT / f"{page}.mdx"
        if not markdown.is_file() and not mdx.is_file():
            missing.append(page)
    if missing:
        print("docs.json pages with no file:", file=sys.stderr)
        for page in missing:
            print(f"  {page}", file=sys.stderr)
        return 1
    print(f"{len(pages)} docs.json pages have a file")
    return 0


if __name__ == "__main__":
    sys.exit(main())
