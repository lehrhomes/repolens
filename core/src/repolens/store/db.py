"""Project database.

The database lives in the user's data folder, never inside the analysed project,
so RepoLens leaves no traces in other people's repositories.
Schema changes are applied through numbered migrations (MIGRATIONS[i] upgrades to version i+1).
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

from repolens.models import SourceFile

MIGRATIONS: tuple[str, ...] = (
    """
    CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
    CREATE TABLE files (
        id       INTEGER PRIMARY KEY,
        path     TEXT NOT NULL UNIQUE,
        language TEXT NOT NULL,
        size     INTEGER NOT NULL,
        sha1     TEXT NOT NULL
    );
    """,
)
SCHEMA_VERSION = len(MIGRATIONS)


@dataclass(slots=True)
class FileChanges:
    """Result of syncing a scan into the store; drives incremental re-parsing."""

    added: list[str] = field(default_factory=list)
    modified: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)
    unchanged: int = 0

    @property
    def to_parse(self) -> list[str]:
        return self.added + self.modified


class ProjectStore:
    def __init__(self, db_path: str | Path) -> None:
        self.path = str(db_path)
        if self.path != ":memory:":
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        if self.path != ":memory:":
            self.conn.execute("PRAGMA journal_mode = WAL")
        self._migrate()

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> ProjectStore:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def schema_version(self) -> int:
        return int(self.conn.execute("PRAGMA user_version").fetchone()[0])

    def _migrate(self) -> None:
        current = self.schema_version()
        if current > SCHEMA_VERSION:
            raise RuntimeError(
                f"Database {self.path} was written by a newer RepoLens (schema {current} > {SCHEMA_VERSION})."
            )
        for version in range(current, SCHEMA_VERSION):
            with self.conn:
                self.conn.executescript(MIGRATIONS[version])
                self.conn.execute(f"PRAGMA user_version = {version + 1}")

    def sync_files(self, files: Iterable[SourceFile]) -> FileChanges:
        """Store the current scan and report what changed since the previous one."""
        old = {r["path"]: r["sha1"] for r in self.conn.execute("SELECT path, sha1 FROM files")}
        changes = FileChanges()
        seen: set[str] = set()
        with self.conn:
            for f in files:
                seen.add(f.path)
                prev = old.get(f.path)
                if prev == f.sha1:
                    changes.unchanged += 1
                    continue
                (changes.added if prev is None else changes.modified).append(f.path)
                self.conn.execute(
                    "INSERT INTO files (path, language, size, sha1) VALUES (?, ?, ?, ?) "
                    "ON CONFLICT(path) DO UPDATE SET language=excluded.language, size=excluded.size, "
                    "sha1=excluded.sha1",
                    (f.path, f.language.value, f.size, f.sha1),
                )
            changes.removed = sorted(set(old) - seen)
            self.conn.executemany("DELETE FROM files WHERE path = ?", [(p,) for p in changes.removed])
        return changes

    def file_count(self) -> int:
        return int(self.conn.execute("SELECT count(*) FROM files").fetchone()[0])
