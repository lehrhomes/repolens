# Development guide

## Requirements
- Python 3.11 or newer
- Git
- Later phases: Node.js 20+, Rust (stable) and the [Tauri prerequisites](https://tauri.app/start/prerequisites/)

## Setup
```bash
git clone https://github.com/lehrhomes/repolens.git
cd repolens
python3 -m venv .venv
.venv/bin/pip install -e "core[dev]"
```

## Checks (same as CI)
```bash
cd core
../.venv/bin/ruff check src tests
../.venv/bin/ruff format --check src tests
../.venv/bin/mypy
../.venv/bin/pytest
```

## Repository layout
```
repolens/
├─ core/                 Python engine + CLI (package `repolens`)
│  ├─ src/repolens/      one sub-package per pipeline stage, see docs/architecture.md
│  └─ tests/             pytest; small sample projects are created in temp folders
├─ app/                  Desktop app (Tauri + React), starts in Phase 3
├─ docs/                 architecture, ADRs, guides
└─ .github/workflows/    CI and release automation
```

## Writing tests
- Use the `make_tree` fixture to build a sample project from a dict of files.
- Every bug fix gets a test that fails without the fix.
- Tests must not touch the network or the real user data folder (set `REPOLENS_DATA_DIR`).
