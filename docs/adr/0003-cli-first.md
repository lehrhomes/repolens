# ADR 0003: CLI first, desktop app on top

- Status: accepted
- Date: 2026-12-13

## Decision
Every analysis feature is first exposed through the `repolens` CLI (with `--json` output), then in
the desktop app. The app never contains analysis logic of its own.

## Consequences
- Features are testable without a GUI.
- RepoLens is usable in CI (e.g. `repolens impact` on pull requests), which widens adoption.
