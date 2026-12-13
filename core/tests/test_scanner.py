from __future__ import annotations

import os
import sys

import pytest

from repolens.models import Language
from repolens.scanner import MAX_FILE_BYTES, detect_language, scan_project


@pytest.mark.parametrize(
    ("path", "lang"),
    [
        ("a.py", Language.PYTHON),
        ("stubs/x.pyi", Language.PYTHON),
        ("src/app.js", Language.JAVASCRIPT),
        ("x.mjs", Language.JAVASCRIPT),
        ("C.JSX", Language.JAVASCRIPT),
        ("x.ts", Language.TYPESCRIPT),
        ("ui/Button.tsx", Language.TSX),
        ("vendor/jquery.min.js", None),
        ("README.md", None),
        ("Makefile", None),
    ],
)
def test_detect_language(path, lang):
    assert detect_language(path) is lang


def test_finds_sources_sorted_with_posix_paths(make_tree):
    root = make_tree({"b.py": "x=1\n", "pkg/a.ts": "export {}\n", "pkg/sub/c.js": "", "notes.txt": "hi"})
    res = scan_project(root)
    assert [f.path for f in res.files] == ["b.py", "pkg/a.ts", "pkg/sub/c.js"]
    assert res.languages() == {"javascript": 1, "python": 1, "typescript": 1}


def test_default_excludes_are_pruned(make_tree):
    root = make_tree(
        {"main.py": "", "node_modules/lib/index.js": "", ".venv/x.py": "", "__pycache__/m.py": ""}
    )
    assert [f.path for f in scan_project(root).files] == ["main.py"]


def test_root_and_nested_gitignore(make_tree):
    root = make_tree(
        {
            ".gitignore": "generated/\n*.gen.ts\n",
            "keep.ts": "",
            "x.gen.ts": "",
            "generated/a.py": "",
            "sub/.gitignore": "local.py\n",
            "sub/local.py": "",
            "sub/ok.py": "",
            "other/local.py": "",
        }
    )
    paths = [f.path for f in scan_project(root).files]
    assert paths == ["keep.ts", "other/local.py", "sub/ok.py"]
    assert "generated/a.py" in [f.path for f in scan_project(root, use_gitignore=False).files]


def test_large_files_are_skipped_with_reason(make_tree):
    root = make_tree({"big.js": "x" * (MAX_FILE_BYTES + 1), "small.js": "1"})
    res = scan_project(root)
    assert [f.path for f in res.files] == ["small.js"]
    assert res.skipped[0].path == "big.js" and "larger" in res.skipped[0].reason


def test_hash_changes_with_content(make_tree):
    root = make_tree({"a.py": "x = 1\n"})
    h1 = scan_project(root).files[0].sha1
    (root / "a.py").write_text("x = 2\n", encoding="utf-8")
    assert scan_project(root).files[0].sha1 != h1


@pytest.mark.skipif(sys.platform == "win32", reason="symlinks need admin rights on Windows")
def test_symlinks_are_not_followed(make_tree, tmp_path_factory):
    outside = tmp_path_factory.mktemp("outside")
    (outside / "secret.py").write_text("", encoding="utf-8")
    root = make_tree({"a.py": ""})
    os.symlink(outside, root / "linked_dir")
    os.symlink(outside / "secret.py", root / "link.py")
    res = scan_project(root)
    assert [f.path for f in res.files] == ["a.py"]
    assert [s.path for s in res.skipped] == ["link.py"]


def test_not_a_directory(tmp_path):
    with pytest.raises(NotADirectoryError):
        scan_project(tmp_path / "missing")
