#!/usr/bin/env python3
"""Assemble the _site/ folder deployed by GitHub Pages.

Only the files the browser needs are copied; the per-memory source files and
the tools stay out of the artifact. data/posts.jsonl and data/posts.csv are
generated from data/posts/*.json.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fbstore as fbs

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
FILES = [
    "index.html",
    "ricordi.html",
    "video.html",
    "playlist.html",
    "credits.html",
    "CNAME",
    ".nojekyll",
]


def main() -> int:
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir(parents=True)

    for name in FILES:
        shutil.copy2(ROOT / name, SITE / name)

    shutil.copytree(ROOT / "assets", SITE / "assets")
    (SITE / "data").mkdir()
    shutil.copytree(fbs.MEDIA_DIR, SITE / "data" / "media")
    shutil.copytree(ROOT / "data" / "pages", SITE / "data" / "pages")

    rows = fbs.load_post_files()
    written = fbs.rebuild_store(
        rows,
        SITE / "data" / "posts.jsonl",
        SITE / "data" / "posts.csv",
        posts_dir=fbs.POSTS_DIR,
    )

    print(f"site      : {SITE}")
    print(f"memories  : {written} rows from {len(rows)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
