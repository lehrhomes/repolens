# ADR 0004: SQLite cache per project, stored outside the project

- Status: accepted
- Date: 2026-12-13

## Decision
Analysis results are stored in one SQLite file per project in the user's data folder, keyed by the
absolute project path. Schema changes use numbered migrations tracked in `PRAGMA user_version`.
A database written by a newer RepoLens is refused instead of being silently downgraded.

## Consequences
- Re-opening a project is fast; only changed files are parsed again.
- No files are added to the user's repository.
- Moving a project folder starts a fresh cache (acceptable).
