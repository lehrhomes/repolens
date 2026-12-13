"""Where RepoLens keeps its own data (never inside the analysed project)."""

from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path


def data_dir() -> Path:
    if env := os.environ.get("REPOLENS_DATA_DIR"):
        return Path(env)
    if sys.platform == "win32":
        return Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")) / "RepoLens"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "RepoLens"
    return Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share")) / "repolens"


def project_db_path(project_root: str | os.PathLike[str]) -> Path:
    resolved = str(Path(project_root).resolve())
    key = hashlib.sha256(resolved.encode("utf-8")).hexdigest()[:16]
    return data_dir() / "projects" / f"{Path(resolved).name}-{key}.sqlite3"
