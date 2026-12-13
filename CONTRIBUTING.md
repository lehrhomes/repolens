# Contributing to RepoLens

Thanks for your interest! RepoLens is in early development, so the fastest way to help right
now is to try `repolens scan` on real projects and report problems.

## Ground rules

- **No fake features.** Do not add UI or commands that look finished but are not. Unfinished
  work stays behind a clear "not implemented" error or out of the release.
- **Correctness over cleverness.** If the analysis is unsure, mark the result with a lower
  confidence instead of guessing silently.
- **Privacy.** Nothing may contact the network unless the user explicitly enabled it.
- **Small modules.** Each package in `core/src/repolens/` has one responsibility (see
  [docs/architecture.md](docs/architecture.md)). Prefer a new module over a 1000-line file.

## Workflow

1. Open an issue first for anything larger than a small fix, so we can agree on the approach.
2. Fork, create a branch (`feat/...`, `fix/...`, `docs/...`).
3. Add or update tests. Bugs get a regression test.
4. Run the checks locally (all must pass):
   ```bash
   cd core
   ../.venv/bin/ruff check src tests
   ../.venv/bin/ruff format --check src tests
   ../.venv/bin/mypy
   ../.venv/bin/pytest
   ```
5. Open a pull request and describe *what* changed and *why*.

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/)
(`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`), which feeds the changelog.

## Architecture decisions

Larger technical decisions are recorded in `docs/adr/`. If your change alters one, add a new ADR
instead of editing the old one.

## Code of conduct

Be kind, assume good intent, and keep discussions technical.
