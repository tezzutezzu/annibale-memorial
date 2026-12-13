#!/usr/bin/env python3
"""Take posts out of the store, and record them so no later import brings them back.

Removing a row is not enough: the dump it came from is still on disk, so the
next import of that dump would append the post again. Every removal is therefore
written to data/excluded.json, which `import_console_dump.py` skips over.

Usage:
    python3 tools/remove_posts.py h_65d848f4ffc2d335
    python3 tools/remove_posts.py h_0000 fb_10237650532620953 --reason "auguri di compleanno"
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fbstore as fbs


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Remove posts from the store for good.")
    ap.add_argument("ids", nargs="+", help="post ids, as they appear in the URL (#<id>)")
    ap.add_argument("--reason", default="", help="why they are not memories (kept in excluded.json)")
    ap.add_argument("--posts-dir", type=Path, default=fbs.POSTS_DIR, help="per-memory files")
    ap.add_argument("--jsonl", type=Path, default=fbs.JSONL_PATH, help="generated JSONL to refresh")
    ap.add_argument("--csv", type=Path, default=None, help="generated CSV (default: next to the JSONL)")
    ap.add_argument("--media-dir", type=Path, default=fbs.MEDIA_DIR, help="photo folders")
    ap.add_argument("--excluded", type=Path, default=fbs.EXCLUDED_PATH, help="exclusion list to extend")
    args = ap.parse_args(argv)

    posts_dir: Path = args.posts_dir.expanduser()
    jsonl_path: Path = args.jsonl.expanduser()
    csv_path: Path = (args.csv or jsonl_path.with_suffix(".csv")).expanduser()
    media_dir: Path = args.media_dir.expanduser()
    rows = fbs.load_post_files(posts_dir)
    by_id = {fbs.post_key(r): r for r in rows}
    wanted = set(args.ids)

    unknown = [i for i in args.ids if i not in by_id]
    if unknown:
        raise SystemExit(f"not in {posts_dir}: {', '.join(unknown)}")

    entries = fbs.read_exclusions(args.excluded.expanduser())
    known = {e.get("id") for e in entries}
    removed: list[dict] = []

    for pid in args.ids:
        row = by_id[pid]
        removed.append(row)
        if pid not in known:
            entries.append(fbs.exclusion_entry(row, args.reason))

    fbs.write_exclusions(entries, args.excluded.expanduser())

    # The same memory can be stored twice (a truncated "Altro..." preview under
    # one id, the full text under another). Say so instead of leaving a copy on
    # screen that the next import would happily keep.
    removed_keys = {fbs.message_key(r) for r in removed}
    left_behind = [
        fbs.post_key(r) for r in rows
        if fbs.post_key(r) not in wanted and fbs.message_key(r)[1] and fbs.message_key(r) in removed_keys
    ]

    for row in removed:
        pid = fbs.post_key(row)
        file = fbs.remove_post_file(pid, posts_dir)
        folder = media_dir / pid
        if folder.is_dir():
            files = [p for p in folder.rglob("*") if p.is_file()]
            shutil.rmtree(folder)
            print(f"  {pid}: removed {file.name if file else 'row'} and {len(files)} file(s)")
        else:
            print(f"  {pid}: removed {file.name if file else 'row'}, no media")

    remaining = [r for r in rows if fbs.post_key(r) not in wanted]
    fbs.rebuild_store(remaining, jsonl_path, csv_path, posts_dir=posts_dir)

    if left_behind:
        print(f"\nwarn      : the same message is still stored as {', '.join(left_behind)}")
        print("            remove those ids too if it should leave the slideshow")

    print(f"posts     : {posts_dir}  ({len(remaining)} files)")
    print(f"excluded  : {args.excluded.expanduser()}  ({len(entries)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
