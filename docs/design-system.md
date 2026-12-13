# RepoLens Design System & UX Specification

RepoLens follows a calm, high-precision dark aesthetic inspired by modern engineering tools (Linear, VS Code, modern Git clients) without copying any single product. Every pixel prioritizes legibility, clear hierarchy, and honest engineering data.

## 1. Visual Principles

- **Dark-first neutrality:** Deep graphite canvas (`#0B0D11`), layered panels (`#11141B`, `#161A23`), crisp `1px` structural hairlines (`#222836`). No pure black `#000000` backgrounds and no heavy drop shadows.
- **No decorative clutter:** Zero emojis anywhere in the app. All iconography uses custom `1.5px`-stroke vector SVGs aligned to a `16px` / `20px` pixel grid.
- **Honest data states:** Never display placeholder numbers or fake metrics. Unloaded views, unimplemented phases, and uncertain static-analysis matches are labeled transparently.
- **Accessible motion:** Fast, subtle transitions (`140ms`–`180ms`, `cubic-bezier(0.2, 0, 0, 1)`), strictly respecting `prefers-reduced-motion: reduce`.

## 2. Color Tokens (`frontend/src/styles/tokens.css`)

| Role | Token | Hex | Usage |
| :--- | :--- | :--- | :--- |
| Canvas | `--bg-canvas` | `#0B0D11` | React Flow background and app frame |
| Surface 1 | `--bg-surface` | `#11141B` | Sidebars, topbar, inspector |
| Surface 2 | `--bg-elevated` | `#171C26` | Graph nodes, popovers, command palette |
| Hover | `--bg-hover` | `#1E2432` | Interactive rows and icon buttons |
| Hairline | `--border-subtle` | `#222836` | Panel dividers and default node borders |
| Strong Border | `--border-strong` | `#333C50` | Focused inputs, selected cards |
| Primary Text | `--text-primary` | `#ECEFF4` | Headings, file names, active labels |
| Secondary Text | `--text-secondary` | `#9AA4B8` | Paths, metadata, inactive tabs |
| Muted Text | `--text-muted` | `#636E85` | Line numbers, keyboard hints |
| Primary Accent | `--accent` | `#5B8DEF` | Selected node, primary CTA, focus ring |
| Certain Dependency | `--semantic-certain` | `#38BDF8` | Verified static import / direct call |
| Suspected Impact | `--semantic-suspected` | `#F59E0B` | Heuristic / dynamic impact candidate (dashed edge) |
| Risk / Cycle / Error | `--semantic-danger` | `#EF4444` | Circular dependency, broken import, critical alert |
| Healthy / Verified | `--semantic-success` | `#34D399` | Clean check, passing test target |

## 3. Typography

- **Interface font:** `Inter`, system sans-serif fallback (`-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`).
- **Code & metrics font:** `JetBrains Mono`, monospace fallback with `font-variant-numeric: tabular-nums` for line counts, complexity scores, and dependency counters.
- **Scale:** `11px` micro badges, `12px` metadata/paths, `13px` UI body (dense, scannable desktop rhythm), `15px` panel headers, `18px` empty-state headings.

## 4. Workbench Layout (3-Column Architecture)

1. **Top Bar (`44px`):** RepoLens mark, active project selector, scan status badge, quick search trigger (`Ctrl+K` / `Cmd+K`), and panel toggles.
2. **Left Sidebar (`260px`, collapsible):** Project file tree with language filters (Python, TypeScript, JavaScript) and quick risk filters (Cycles, Broken Imports, High Complexity).
3. **Center Stage (Fluid):** Interactive React Flow architecture map with:
   - **Semantic Zoom Switcher:** `Folders` -> `Files` -> `Symbols` to prevent hairball graphs on large repositories.
   - **Impact Focus Mode (Ego-Graph):** Highlights the selected node's direct upstream/downstream neighborhood (1–2 hops) while dimming unrelated nodes.
   - **Visual Confidence Encoding:** Solid cyan edges for `certain` static dependencies; dashed amber edges for `likely` / `possible` heuristic matches.
4. **Right Inspector (`340px`, collapsible):** Context panel for the selected file or symbol with four structured tabs:
   - `Overview` (language, size, exported symbols, direct imports/importers)
   - `Impact` (clear separation between *Certain* and *Suspected* affected files/tests)
   - `Quality` (plain-language explanations with exact file + line references)
   - `Code` (read-only syntax view centered on the selected symbol or finding)

## 5. Keyboard Shortcuts

- `Ctrl+K` / `Cmd+K`: Open Command Palette (jump to any file or symbol)
- `Escape`: Close palette or exit Impact Focus Mode
- `1` / `2` / `3`: Switch graph zoom granularity (`Folders` / `Files` / `Symbols`)
- `[` / `]`: Toggle Left Explorer / Right Inspector panels
