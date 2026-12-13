#!/usr/bin/env python3
"""Record memories deleted from the CMS so a later import cannot bring them back.

Pages CMS deletes the entry file but cannot run remove_posts.py. The deploy
workflow calls this with the previous commit: every data/posts/<file>.json
deleted in the push is added to data/excluded.json and its media folder is
removed.

Usage (from the workflow):
    python3 tools/cleanup_deleted_posts.py --before <previous-sha>
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fbstore as fbs

ROOT = Path(__file__).resolve().parent.parent


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--before", default="", help="previous commit SHA from the push event")
    ap.add_argument("--posts-dir", type=Path, default=fbs.POSTS_DIR)
    ap.add_argument("--media-dir", type=Path, default=fbs.MEDIA_DIR)
    ap.add_argument("--excluded", type=Path, default=fbs.EXCLUDED_PATH)
    ap.add_argument("--reason", default="rimosso dal CMS")
    args = ap.parse_args(argv)

    before = (args.before or "").strip()
    if not before or set(before) == {"0"}:
        print("cleanup: no previous commit, nothing to do")
        return 0

    try:
        diff = git("diff", "--name-status", f"{before}..HEAD", "--", "data/posts")
    except subprocess.CalledProcessError as exc:
        print(f"cleanup: git diff failed: {exc.stderr.strip()}", file=sys.stderr)
        return 1

    deleted: list[str] = []
    for line in diff.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].startswith("D"):
            deleted.append(parts[-1])

    if not deleted:
        print("cleanup: no deleted memories")
        return 0

    posts_dir = args.posts_dir.expanduser()
    current = {fbs.post_key(row) for row in fbs.load_post_files(posts_dir)}
    entries = fbs.read_exclusions(args.excluded.expanduser())
    known = {entry.get("id") for entry in entries}
    changed = False

    for path in deleted:
        row: dict = {}
        try:
            row = json.loads(git("show", f"{before}:{path}"))
        except (subprocess.CalledProcessError, json.JSONDecodeError):
            pass

        pid = fbs.post_key(row) or Path(path).stem
        if pid in current:
            print(f"cleanup: {pid} still exists, kept")
            continue

        if pid not in known:
            entries.append(fbs.exclusion_entry(row or {"id": pid}, args.reason))
            known.add(pid)
            changed = True
            print(f"cleanup: excluded {pid}")

        folder = args.media_dir.expanduser() / pid
        if folder.is_dir():
            shutil.rmtree(folder)
            changed = True
            print(f"cleanup: removed {folder}")

    if changed:
        fbs.write_exclusions(entries, args.excluded.expanduser())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
