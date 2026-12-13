#!/usr/bin/env python3
"""Split the legacy posts.jsonl into per-memory files, or rebuild the store.

The per-memory JSON files under data/posts/ are the source of truth edited in
Pages CMS. This script turns the old single JSONL into that layout once, and
then regenerates data/posts.jsonl + data/posts.csv from the files for local use
(the deploy workflow builds the same files into _site/).

Usage:
    python3 tools/build_posts_store.py --split       # one-time migration
    python3 tools/build_posts_store.py               # rebuild the generated store
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fbstore as fbs


def split(jsonl_path: Path, posts_dir: Path, force: bool) -> int:
    rows = fbs.load_rows(jsonl_path)
    if not rows:
        raise SystemExit(f"no rows in {jsonl_path}")

    if posts_dir.exists():
        existing = sorted(posts_dir.glob("*.json"))
        if existing and not force:
            raise SystemExit(
                f"{posts_dir} already contains {len(existing)} file(s); "
                "use --force to replace them"
            )
        if force:
            for file in existing:
                file.unlink()

    for index, row in enumerate(rows):
        row["order"] = index * fbs.ORDER_STEP
        row["title"] = fbs.default_title(row)

    posts_dir.mkdir(parents=True, exist_ok=True)
    fbs.write_post_files(rows, posts_dir)
    return len(rows)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--split", action="store_true", help="migrate posts.jsonl to data/posts/*.json")
    ap.add_argument("--force", action="store_true", help="replace existing files in data/posts/")
    ap.add_argument("--posts-dir", type=Path, default=fbs.POSTS_DIR, help="per-memory files")
    ap.add_argument("--jsonl", type=Path, default=fbs.JSONL_PATH, help="generated JSONL")
    ap.add_argument("--csv", type=Path, default=fbs.CSV_PATH, help="generated CSV")
    args = ap.parse_args(argv)

    posts_dir = args.posts_dir.expanduser()
    jsonl_path = args.jsonl.expanduser()
    csv_path = args.csv.expanduser()

    if args.split:
        count = split(jsonl_path, posts_dir, args.force)
        print(f"split     : {count} memories -> {posts_dir}")

    rows = fbs.load_post_files(posts_dir)
    written = fbs.rebuild_store(rows, jsonl_path, csv_path, posts_dir=posts_dir)
    print(f"posts     : {posts_dir}  ({len(rows)} files)")
    print(f"jsonl     : {jsonl_path}  ({written} rows)")
    print(f"csv       : {csv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
