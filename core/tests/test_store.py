from __future__ import annotations

import sqlite3

import pytest

from repolens.models import Language, SourceFile
from repolens.store import SCHEMA_VERSION, ProjectStore


def f(path: str, sha: str) -> SourceFile:
    return SourceFile(path, Language.PYTHON, 1, sha)


def test_incremental_sync(tmp_path):
    with ProjectStore(tmp_path / "p.sqlite3") as s:
        c1 = s.sync_files([f("a.py", "1"), f("b.py", "1")])
        assert c1.added == ["a.py", "b.py"] and not c1.modified and not c1.removed
        c2 = s.sync_files([f("a.py", "2"), f("c.py", "1")])
        assert c2.added == ["c.py"]
        assert c2.modified == ["a.py"]
        assert c2.removed == ["b.py"]
        assert c2.to_parse == ["c.py", "a.py"]
        c3 = s.sync_files([f("a.py", "2"), f("c.py", "1")])
        assert c3.unchanged == 2 and not c3.to_parse
        assert s.file_count() == 2


def test_schema_version_and_reopen(tmp_path):
    db = tmp_path / "p.sqlite3"
    with ProjectStore(db) as s:
        assert s.schema_version() == SCHEMA_VERSION
        s.sync_files([f("a.py", "1")])
    with ProjectStore(db) as s:
        assert s.file_count() == 1


def test_refuses_newer_schema(tmp_path):
    db = tmp_path / "p.sqlite3"
    conn = sqlite3.connect(db)
    conn.execute(f"PRAGMA user_version = {SCHEMA_VERSION + 1}")
    conn.close()
    with pytest.raises(RuntimeError, match="newer RepoLens"):
        ProjectStore(db)
