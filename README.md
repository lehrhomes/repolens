# RepoLens

**X-ray vision for software projects.** RepoLens analyses a local codebase and shows how it fits
together: which files depend on each other, which functions call which, what a change could break,
and where the code is getting hard to maintain.

> **Status: early development (pre-alpha).** Only the project scanner and the `repolens scan`
> command work today. Everything else listed below is planned, not built. See [ROADMAP.md](ROADMAP.md).

## Why RepoLens

- **Local first.** Your code never leaves your machine. No account, no telemetry. The optional AI
  assistant (planned) asks before anything is sent and shows exactly what would be sent.
- **Honest results.** Static analysis has limits. Every relationship RepoLens shows carries a
  confidence level (`certain`, `likely`, `possible`) and the source line that justifies it.
- **Desktop app and CLI.** The same engine powers the desktop app and the `repolens` command,
  so you can also use it in scripts and CI.

## Planned features

| Feature | State |
|---|---|
| Find source files, honour `.gitignore`, incremental cache | working |
| Imports, functions and classes for Python / JavaScript / TypeScript | Phase 2 |
| Interactive project map (folders, files, dependencies) | Phase 3 |
| Impact analysis: what depends on this file or function, which tests to run | Phase 4 |
| Findings: cycles, broken imports, complex functions, duplicates, unused code | Phase 5 |
| Optional AI assistant (local models or your own API key) | Phase 6 |

## Try it (developers)

Requires Python 3.11+.

```bash
git clone https://github.com/lehrhomes/repolens.git
cd repolens
python3 -m venv .venv
.venv/bin/pip install -e "core[dev]"      # Windows: .venv\Scripts\pip
.venv/bin/repolens scan path/to/some/project
```

Full setup, tests and project layout: [docs/development.md](docs/development.md).

## Documentation

- [Architecture](docs/architecture.md)
- [Architecture decision records](docs/adr/)
- [Development guide](docs/development.md)
- [Release process](docs/releasing.md)
- [Contributing](CONTRIBUTING.md)
- [Roadmap](ROADMAP.md)

## License

[MIT](LICENSE)
