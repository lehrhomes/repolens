"""Project scanner: walks the folder, honours .gitignore, detects languages, hashes files.

Design notes
- Directories in DEFAULT_EXCLUDES are pruned before descending (node_modules can hold
  100k+ files, so filtering afterwards would be far too slow).
- Nested .gitignore files are supported; each applies to its own subtree, like in git.
- Symlinks are not followed, which avoids cycles and files outside the project.
- The SHA-1 content hash is the key for incremental re-analysis (see store/).
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

import pathspec

from repolens.models import Language, ScanResult, SkippedFile, SourceFile

DEFAULT_EXCLUDES: frozenset[str] = frozenset(
    {
        ".git",
        ".hg",
        ".svn",
        "node_modules",
        ".venv",
        "venv",
        "env",
        "__pycache__",
        ".mypy_cache",
        ".pytest_cache",
        ".ruff_cache",
        ".tox",
        ".nox",
        "dist",
        "build",
        ".next",
        ".nuxt",
        ".svelte-kit",
        "coverage",
        ".turbo",
        ".cache",
        "target",
        ".idea",
        ".vscode",
    }
)

MAX_FILE_BYTES = 1_000_000  # larger sources are almost always generated or minified

_EXTENSIONS: dict[str, Language] = {
    ".py": Language.PYTHON,
    ".pyi": Language.PYTHON,
    ".js": Language.JAVASCRIPT,
    ".mjs": Language.JAVASCRIPT,
    ".cjs": Language.JAVASCRIPT,
    ".jsx": Language.JAVASCRIPT,
    ".ts": Language.TYPESCRIPT,
    ".mts": Language.TYPESCRIPT,
    ".cts": Language.TYPESCRIPT,
    ".tsx": Language.TSX,
}


def detect_language(path: str) -> Language | None:
    name = path.rsplit("/", 1)[-1]
    if name.endswith((".min.js", ".bundle.js")):
        return None
    return _EXTENSIONS.get(os.path.splitext(name)[1].lower())


def _load_gitignore(directory: Path) -> pathspec.GitIgnoreSpec | None:
    gi = directory / ".gitignore"
    try:
        lines = gi.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    return pathspec.GitIgnoreSpec.from_lines(lines)


def _ignored(rel: str, is_dir: bool, specs: list[tuple[str, pathspec.GitIgnoreSpec]]) -> bool:
    for base, spec in specs:
        sub = rel[len(base) + 1 :] if base else rel
        if spec.match_file(sub + "/" if is_dir else sub):
            return True
    return False


def scan_project(root: str | os.PathLike[str], *, use_gitignore: bool = True) -> ScanResult:
    """Return all supported source files below `root`, sorted by path."""
    root_path = Path(root).resolve()
    if not root_path.is_dir():
        raise NotADirectoryError(f"Not a folder: {root_path}")

    result = ScanResult(root=str(root_path))
    # (relative dir, spec) for every .gitignore on the current path
    spec_stack: dict[str, list[tuple[str, pathspec.GitIgnoreSpec]]] = {"": []}

    for dirpath, dirnames, filenames in os.walk(root_path, followlinks=False):
        rel_dir = Path(dirpath).relative_to(root_path).as_posix()
        rel_dir = "" if rel_dir == "." else rel_dir
        specs = list(spec_stack.pop(rel_dir, []))
        if use_gitignore and (spec := _load_gitignore(Path(dirpath))):
            specs.append((rel_dir, spec))

        kept = []
        for d in sorted(dirnames):
            rel = f"{rel_dir}/{d}" if rel_dir else d
            if d in DEFAULT_EXCLUDES or os.path.islink(os.path.join(dirpath, d)):
                continue
            if use_gitignore and _ignored(rel, True, specs):
                continue
            kept.append(d)
            spec_stack[rel] = specs
        dirnames[:] = kept

        for name in sorted(filenames):
            rel = f"{rel_dir}/{name}" if rel_dir else name
            lang = detect_language(rel)
            if lang is None:
                continue
            full = os.path.join(dirpath, name)
            if os.path.islink(full):
                result.skipped.append(SkippedFile(rel, "symlink"))
                continue
            if use_gitignore and _ignored(rel, False, specs):
                continue
            try:
                size = os.path.getsize(full)
                if size > MAX_FILE_BYTES:
                    result.skipped.append(SkippedFile(rel, f"larger than {MAX_FILE_BYTES} bytes"))
                    continue
                with open(full, "rb") as fh:
                    digest = hashlib.sha1(fh.read(), usedforsecurity=False).hexdigest()
            except OSError as exc:
                result.skipped.append(SkippedFile(rel, f"unreadable: {exc.strerror or exc}"))
                continue
            result.files.append(SourceFile(rel, lang, size, digest))

    result.files.sort(key=lambda f: f.path)
    return result
