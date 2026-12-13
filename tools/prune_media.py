#!/usr/bin/env python3
"""Report (and optionally remove) media that no current memory uses.

The per-memory files are the source of truth. This script compares their
media[].local_path values with the files under data/media and lists:

- media folders whose id is in data/excluded.json (removed memories);
- folders/files not referenced by any current memory (orphans);
- referenced local_path values whose file is missing.

Nothing is deleted or edited unless --apply is passed. data/excluded.json is
never modified.

Usage:
    python3 tools/prune_media.py                 # dry-run report
    python3 tools/prune_media.py --excluded-only # only excluded-id folders
    python3 tools/prune_media.py --fix-missing   # also report broken media entries
    python3 tools/prune_media.py --apply --fix-missing
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fbstore as fbs

ROOT = Path(__file__).resolve().parent.parent


def human_size(size: int) -> str:
    return f"{size / 1024 / 1024:.1f} MB"


def media_paths(row: dict) -> list[str]:
    paths = []
    for item in row.get("media") or []:
        path = item.get("local_path")
        if path:
            paths.append(os.path.normpath(path))
    return paths


def scan(posts: list[dict], excluded_ids: set[str]) -> dict:
    referenced: set[str] = set()
    missing: list[tuple[dict, dict]] = []
    for row in posts:
        for item in row.get("media") or []:
            path = item.get("local_path")
            if not path:
                continue
            normalised = os.path.normpath(path)
            referenced.add(normalised)
            if not (ROOT / normalised).is_file():
                missing.append((row, item))

    folders = sorted(p for p in fbs.MEDIA_DIR.iterdir() if p.is_dir()) if fbs.MEDIA_DIR.is_dir() else []
    post_ids = {fbs.post_key(row) for row in posts}
    orphan_dirs: list[tuple[Path, int]] = []
    orphan_files: list[Path] = []
    excluded_dirs: list[tuple[Path, int]] = []

    for folder in folders:
        files = [p for p in folder.rglob("*") if p.is_file()]
        size = sum(p.stat().st_size for p in files)
        used = any(os.path.normpath(str(p.relative_to(ROOT))) in referenced for p in files)
        if folder.name in excluded_ids and not used:
            excluded_dirs.append((folder, size))
        elif not used:
            orphan_dirs.append((folder, size))
        else:
            for file in files:
                rel = os.path.normpath(str(file.relative_to(ROOT)))
                if rel not in referenced:
                    orphan_files.append(file)

    return {
        "referenced": referenced,
        "missing": missing,
        "excluded_dirs": excluded_dirs,
        "orphan_dirs": orphan_dirs,
        "orphan_files": orphan_files,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--apply", action="store_true", help="delete the reported files")
    ap.add_argument("--excluded-only", action="store_true", help="only excluded-id folders")
    ap.add_argument("--fix-missing", action="store_true", help="remove media entries whose file is missing")
    args = ap.parse_args(argv)

    posts = fbs.load_post_files()
    excluded_ids = {entry.get("id") for entry in fbs.read_exclusions() if entry.get("id")}
    report = scan(posts, excluded_ids)

    print(f"memories  : {len(posts)}")
    print(f"referenced: {len(report['referenced'])} files")
    print(f"excluded  : {len(excluded_ids)} ids, {len(report['excluded_dirs'])} media folder(s)")

    dirs = report["excluded_dirs"] if args.excluded_only else report["excluded_dirs"] + report["orphan_dirs"]
    files = [] if args.excluded_only else report["orphan_files"]
    total = sum(size for _, size in dirs) + sum(p.stat().st_size for p in files)

    print(f"to remove : {len(dirs)} folder(s), {len(files)} stray file(s), {human_size(total)}")
    for folder, size in dirs:
        print(f"  folder  {folder.name:28} {human_size(size)}")
    for file in files:
        print(f"  file    {file.relative_to(ROOT)}")

    if not args.excluded_only and report["missing"]:
        print(f"missing   : {len(report['missing'])} referenced file(s) in {len({fbs.post_key(r) for r, _ in report['missing']})} post(s)")
        for row, item in report["missing"]:
            print(f"  post    {fbs.post_key(row):28} {item.get('local_path')}")
        if args.fix_missing:
            print("fix       : those media entries would be removed from the posts")

    if not args.apply:
        print("\ndry-run: nothing changed. Add --apply to delete/edit.")
        return 0

    for folder, _ in dirs:
        if folder.is_dir():
            shutil.rmtree(folder)
            print(f"removed   : {folder.relative_to(ROOT)}")

    for file in files:
        if file.is_file():
            file.unlink()
            print(f"removed   : {file.relative_to(ROOT)}")

    # Drop empty post folders left behind by the file cleanup.
    for folder in sorted((p for p in fbs.MEDIA_DIR.iterdir() if p.is_dir()), reverse=True) if fbs.MEDIA_DIR.is_dir() else []:
        if not any(folder.iterdir()):
            folder.rmdir()

    if args.fix_missing and report["missing"]:
        by_post: dict[str, list[dict]] = {}
        for row, item in report["missing"]:
            by_post.setdefault(fbs.post_key(row), []).append(item)
        for row in posts:
            pid = fbs.post_key(row)
            if pid in by_post:
                drop = {id(item) for item in by_post[pid]}
                row["media"] = [item for item in (row.get("media") or []) if id(item) not in drop]
        fbs.write_post_files(posts)
        fbs.rebuild_store(posts)
        print(f"posts     : removed {len(report['missing'])} missing media entries")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
