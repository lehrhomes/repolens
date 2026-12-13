"""`repolens` command line.

Commands available so far:
  repolens scan <folder> [--json] [--no-gitignore] [--no-cache]
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections.abc import Sequence

from repolens import __version__
from repolens.paths import project_db_path
from repolens.scanner import scan_project
from repolens.store import ProjectStore


def _cmd_scan(args: argparse.Namespace) -> int:
    started = time.perf_counter()
    try:
        result = scan_project(args.folder, use_gitignore=not args.no_gitignore)
    except NotADirectoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    changes = None
    if not args.no_cache:
        with ProjectStore(project_db_path(result.root)) as store:
            changes = store.sync_files(result.files)
    elapsed = time.perf_counter() - started

    if args.json:
        out = {
            "root": result.root,
            "files": [{"path": f.path, "language": f.language.value, "size": f.size} for f in result.files],
            "skipped": [{"path": s.path, "reason": s.reason} for s in result.skipped],
            "languages": result.languages(),
            "changes": None
            if changes is None
            else {
                "added": changes.added,
                "modified": changes.modified,
                "removed": changes.removed,
                "unchanged": changes.unchanged,
            },
            "seconds": round(elapsed, 3),
        }
        json.dump(out, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0

    print(f"{result.root}")
    print(f"  {len(result.files)} source files in {elapsed:.2f}s")
    for lang, n in result.languages().items():
        print(f"    {lang:<11} {n}")
    if result.skipped:
        print(f"  {len(result.skipped)} skipped (use --json for details)")
    if changes is not None:
        print(
            f"  since last scan: +{len(changes.added)} ~{len(changes.modified)} "
            f"-{len(changes.removed)} ={changes.unchanged}"
        )
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="repolens", description="X-ray vision for software projects.")
    p.add_argument("--version", action="version", version=f"repolens {__version__}")
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("scan", help="find supported source files and update the local cache")
    s.add_argument("folder")
    s.add_argument("--json", action="store_true", help="machine-readable output")
    s.add_argument("--no-gitignore", action="store_true", help="also include files ignored by git")
    s.add_argument("--no-cache", action="store_true", help="do not write the local project database")
    s.set_defaults(func=_cmd_scan)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
