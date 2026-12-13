# Architecture

```
┌─────────────── Desktop app (Tauri + React + TypeScript) ───────────────┐
│ Project map (React Flow) · search · detail panel · findings · impact   │
└──────────────────────────────┬─────────────────────────────────────────┘
                               │ Tauri commands
┌──────────────────────────────▼──────────┐
│ Rust shell (thin)                       │ folder picker, starts/supervises the
│                                         │ engine, forwards requests and progress
└──────────────────────────────┬──────────┘
                               │ JSON-RPC 2.0 over stdin/stdout
┌──────────────────────────────▼─────────────────────────────────────────┐
│ repolens-core (Python) – also usable as the `repolens` CLI             │
│ scanner → parsers → resolver → graph → impact / quality                │
│                  store (SQLite cache)     ai (optional)                │
└────────────────────────────────────────────────────────────────────────┘
```

## Engine packages (`core/src/repolens/`)

| Package | Responsibility | State |
|---|---|---|
| `models.py` | Immutable data types shared by all stages | started |
| `scanner/` | Walk the folder, `.gitignore`, language detection, content hash | done |
| `store/` | SQLite database per project, migrations, incremental change detection | started |
| `parsers/` | Tree-sitter extraction of imports, exports, symbols, calls | Phase 2 |
| `resolver/` | Map import specifiers to files | Phase 2 |
| `graph/` | File/symbol graph, cycles (Tarjan SCC), queries | Phase 2 |
| `impact/` | Reverse reachability with confidence, test suggestions | Phase 4 |
| `quality/` | Complexity, duplicates, dead code, broken imports | Phase 5 |
| `ai/` | Optional assistant behind a provider interface | Phase 6 |
| `rpc/` | JSON-RPC server for the desktop app | Phase 3 |
| `cli/` | `repolens` command | started |

Rules:
- Stages only talk through `models.py` types. No stage imports the CLI, RPC or app.
- Only `store/` touches SQLite. Only `ai/` may open network connections.
- Every edge in the graph carries a `Confidence` and the source location that produced it.

## Data flow and incremental analysis

1. `scanner` returns `SourceFile`s with SHA-1 content hashes.
2. `store.sync_files` compares them with the last run → `added / modified / removed`.
3. Only `added + modified` are parsed again; facts of removed files are deleted.
4. Resolution and graph building run on the stored facts (cheap compared to parsing).

## Where data is stored

One SQLite file per project in the user data folder
(`~/.local/share/repolens`, `~/Library/Application Support/RepoLens`, `%LOCALAPPDATA%\RepoLens`;
override with `REPOLENS_DATA_DIR`). Nothing is written into the analysed project.

## Confidence model

| Level | Meaning | Example |
|---|---|---|
| `certain` | Proven statically | `from .db import save` resolved to `pkg/db.py` |
| `likely` | Unique match after resolution | `self.save()` where only one class in scope defines `save` |
| `possible` | Name-only guess | `obj.save()` with several `save` methods in the project |

The UI shows certain dependencies as solid lines and the others as dashed lines. Impact analysis
lists them in separate sections.

## Key decisions

See [adr/](adr/).
