"""Shared, immutable data types passed between the analysis stages.

Every stage (scanner -> parsers -> resolver -> graph -> impact/quality) only
communicates through these types, which keeps the stages independently testable.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class Language(StrEnum):
    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"
    TSX = "tsx"


class Confidence(StrEnum):
    """How sure RepoLens is about a relationship. Shown to the user on every edge."""

    CERTAIN = "certain"  # statically proven, e.g. `import a.b` resolved to a file
    LIKELY = "likely"  # unique name match after resolution
    POSSIBLE = "possible"  # name-only guess; may be wrong


@dataclass(frozen=True, slots=True)
class SourceFile:
    """A file found by the scanner. `path` is relative to the project root, always with `/`."""

    path: str
    language: Language
    size: int
    sha1: str


@dataclass(frozen=True, slots=True)
class SkippedFile:
    path: str
    reason: str


@dataclass(slots=True)
class ScanResult:
    root: str
    files: list[SourceFile] = field(default_factory=list)
    skipped: list[SkippedFile] = field(default_factory=list)

    def languages(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for f in self.files:
            counts[f.language.value] = counts.get(f.language.value, 0) + 1
        return dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))
