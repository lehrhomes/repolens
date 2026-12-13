# ADR 0001: Python analysis engine, run as a Tauri sidecar

- Status: accepted
- Date: 2026-12-13

## Context
Tauri's backend is Rust. The analysis could be written in Rust (one binary, fastest) or in Python
(faster development, larger contributor pool, mature tree-sitter bindings).

## Decision
The engine is a Python package (`repolens-core`). The desktop app ships it as a sidecar executable
(built with PyInstaller) and talks to it via JSON-RPC 2.0 over stdin/stdout. The Rust layer stays
thin and contains no analysis logic.

## Consequences
- Plus: the engine is also a normal CLI/library, which makes testing and CI use easy.
- Minus: installers are ~40–80 MB larger, and engine start adds latency. We keep one long-running
  engine process per window instead of one process per request.
- Minus: the sidecar must be built per OS/CPU, which needs CI runners for each platform.
- If parsing speed becomes the bottleneck, hot paths can move to Rust later without changing the
  RPC contract.
