# Roadmap

Phases are done in order. A phase is finished when its features work on real projects and are
covered by tests, not when the code exists.

## Phase 1 – Foundation (in progress)
- [x] Repository layout, license, contributor docs, architecture notes
- [x] Project scanner (`.gitignore`, default excludes, language detection, size limit, no symlinks)
- [x] SQLite project cache with migrations and incremental change detection
- [x] `repolens scan` CLI
- [x] Continuous integration (lint, types, tests on Linux/macOS/Windows)
- [ ] JSON-RPC contract between desktop app and engine (docs/rpc-protocol.md)

## Phase 2 – Code analysis
- Tree-sitter parsers for Python, JavaScript, TypeScript/TSX: imports, exports, functions, classes, calls
- Import resolution: Python packages and relative imports; JS/TS relative paths, `index` files,
  `tsconfig` `paths`/`baseUrl`, `package.json` `exports`
- File graph + symbol graph with confidence on every edge
- `repolens analyze` and `repolens deps <file>`
- Benchmarks on real open-source repositories

## Phase 3 – Desktop app and project map
- Tauri shell, engine bundled as sidecar
- Map grouped by folders, expand/collapse, zoom/pan, search (files and symbols), detail panel

## Phase 4 – Impact analysis
- Dependents of a file/function, separated by confidence
- Suggested tests (test files that reach the changed code)
- `repolens impact <file|symbol>` for CI

## Phase 5 – Code quality
- Cyclic dependencies, broken imports, complexity (cyclomatic and cognitive)
- Duplicate code (normalised token fingerprints)
- Unused code with confidence and explanation, suppressible via `.repolens.toml`
- Hotspots: git change frequency x complexity

## Phase 6 – Optional AI assistant
- Provider interface; local models (Ollama) first, then hosted APIs with the user's own key
- Explicit consent dialog showing the exact content to be sent

## Phase 7 – Release 0.1
- Installers for Windows, macOS, Linux; performance work; documentation
