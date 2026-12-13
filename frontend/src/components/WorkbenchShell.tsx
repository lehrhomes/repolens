import { useEffect, useMemo, useState } from "react";
import type { GraphZoomLevel, InspectorTab, ProjectSnapshot } from "../types/repolens";
import { getBridgeStatus } from "../services/bridge";
import {
  IconAlert,
  IconCode,
  IconFile,
  IconFolder,
  IconGraph,
  IconImpact,
  IconLogo,
  IconPanelLeft,
  IconPanelRight,
  IconSearch,
  IconShield
} from "./Icons";
import "./WorkbenchShell.css";

interface WorkbenchShellProps {
  snapshot: ProjectSnapshot | null;
  errorMessage: string | null;
}

const ZOOM_LABELS: { id: GraphZoomLevel; label: string }[] = [
  { id: "folders", label: "Folders" },
  { id: "files", label: "Files" },
  { id: "symbols", label: "Symbols" }
];

export function WorkbenchShell({ snapshot, errorMessage }: WorkbenchShellProps) {
  const [leftOpen, setLeftOpen] = useState(true);
  const [rightOpen, setRightOpen] = useState(true);
  const [zoomLevel, setZoomLevel] = useState<GraphZoomLevel>("folders");
  const [activeTab, setActiveTab] = useState<InspectorTab>("overview");
  const [selectedFileId, setSelectedFileId] = useState<string | null>(null);
  const [paletteOpen, setPaletteOpen] = useState(false);
  const [query, setQuery] = useState("");

  const bridge = useMemo(() => getBridgeStatus(), []);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setPaletteOpen((open) => !open);
        return;
      }
      if (event.key === "Escape" && paletteOpen) {
        setPaletteOpen(false);
        return;
      }
      const tag = (event.target as HTMLElement | null)?.tagName;
      if (tag === "INPUT" || tag === "TEXTAREA") return;

      if (event.key === "[") setLeftOpen((v) => !v);
      if (event.key === "]") setRightOpen((v) => !v);
      if (event.key === "1") setZoomLevel("folders");
      if (event.key === "2") setZoomLevel("files");
      if (event.key === "3") setZoomLevel("symbols");
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [paletteOpen]);

  const files = snapshot?.files ?? [];
  const selectedFile = files.find((f) => f.id === selectedFileId) ?? null;

  const filteredPaletteFiles = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return files.slice(0, 12);
    return files
      .filter((f) => f.path.toLowerCase().includes(q) || f.symbols.some((s) => s.name.toLowerCase().includes(q)))
      .slice(0, 20);
  }, [files, query]);

  return (
    <div className="rl-workbench">
      <header className="rl-topbar">
        <div className="rl-topbar-group">
          <button
            type="button"
            className={`rl-icon-btn${leftOpen ? " active" : ""}`}
            onClick={() => setLeftOpen((v) => !v)}
            title="Toggle explorer ([)"
            aria-label="Toggle explorer"
          >
            <IconPanelLeft />
          </button>
          <span className="rl-brand">
            <IconLogo size={20} />
            <span>RepoLens</span>
          </span>
          <span className="rl-divider-v" />
          <span className="rl-project-pill">
            <IconFolder size={14} />
            <span>{snapshot ? snapshot.name : "No repository loaded"}</span>
          </span>
        </div>

        <button
          type="button"
          className="rl-search-trigger"
          onClick={() => setPaletteOpen(true)}
          aria-label="Search files and symbols"
        >
          <span className="rl-search-left">
            <IconSearch size={14} />
            <span>Jump to file or symbol...</span>
          </span>
          <kbd className="rl-kbd">Ctrl K</kbd>
        </button>

        <div className="rl-topbar-group">
          <span className="rl-project-pill mono">
            {bridge.connected ? "Local Engine" : "UI Preview Mode"}
          </span>
          <button
            type="button"
            className={`rl-icon-btn${rightOpen ? " active" : ""}`}
            onClick={() => setRightOpen((v) => !v)}
            title="Toggle inspector (])"
            aria-label="Toggle inspector"
          >
            <IconPanelRight />
          </button>
        </div>
      </header>

      <div className="rl-body">
        {leftOpen && (
          <aside className="rl-sidebar" aria-label="Project Explorer">
            <div className="rl-panel-header">
              <span>Explorer</span>
              <span className="mono">{files.length}</span>
            </div>
            <div className="rl-panel-scroll">
              {files.length === 0 ? (
                <div className="rl-muted-box">
                  Select a local repository once the analysis engine is connected to inspect folders, imports, and
                  symbols.
                </div>
              ) : (
                files.map((file) => (
                  <button
                    key={file.id}
                    type="button"
                    className={`rl-file-row${selectedFileId === file.id ? " selected" : ""}`}
                    onClick={() => setSelectedFileId(file.id)}
                  >
                    <span className={`rl-lang-dot ${file.language}`} />
                    <IconFile size={14} />
                    <span>{file.name}</span>
                  </button>
                ))
              )}
            </div>
          </aside>
        )}

        <main className="rl-stage" aria-label="Architecture Map">
          <div className="rl-stage-bar">
            <div className="rl-segmented" role="tablist" aria-label="Graph zoom granularity">
              {ZOOM_LABELS.map((item) => (
                <button
                  key={item.id}
                  type="button"
                  role="tab"
                  aria-selected={zoomLevel === item.id}
                  className={`rl-seg-btn${zoomLevel === item.id ? " active" : ""}`}
                  onClick={() => setZoomLevel(item.id)}
                >
                  {item.label}
                </button>
              ))}
            </div>

            <div className="rl-legend" aria-label="Dependency confidence legend">
              <span className="rl-legend-item">
                <span className="rl-line-sample certain" />
                Certain
              </span>
              <span className="rl-legend-item">
                <span className="rl-line-sample suspected" />
                Likely / Possible
              </span>
              <span className="rl-legend-item">
                <span className="rl-line-sample danger" />
                Cycle / Error
              </span>
            </div>
          </div>

          <div className="rl-empty-stage">
            <div className="rl-empty-card">
              <IconLogo size={40} />
              <h1>{snapshot ? snapshot.name : "RepoLens Architecture Canvas"}</h1>
              <p>
                {snapshot
                  ? `${snapshot.files.length} files and ${snapshot.edges.length} dependencies indexed locally. React Flow node rendering connects in Phase 3.`
                  : "Local-first software architecture analysis. Your source code stays on your machine at all times."}
              </p>
              {errorMessage ? (
                <div className="rl-status-note error" role="alert">
                  <IconAlert size={14} />
                  <span>{errorMessage}</span>
                </div>
              ) : (
                <div className="rl-status-note">
                  <IconGraph size={14} />
                  <span>
                    {bridge.connected
                      ? "Tauri bridge ready — waiting for analysis command."
                      : "Phase 1 Design Shell — awaiting local backend connection."}
                  </span>
                </div>
              )}
            </div>
          </div>
        </main>

        {rightOpen && (
          <aside className="rl-inspector" aria-label="Context Inspector">
            <div className="rl-tabs" role="tablist">
              <button
                type="button"
                role="tab"
                aria-selected={activeTab === "overview"}
                className={`rl-tab${activeTab === "overview" ? " active" : ""}`}
                onClick={() => setActiveTab("overview")}
              >
                <IconGraph size={13} />
                <span>Overview</span>
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={activeTab === "impact"}
                className={`rl-tab${activeTab === "impact" ? " active" : ""}`}
                onClick={() => setActiveTab("impact")}
              >
                <IconImpact size={13} />
                <span>Impact</span>
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={activeTab === "quality"}
                className={`rl-tab${activeTab === "quality" ? " active" : ""}`}
                onClick={() => setActiveTab("quality")}
              >
                <IconShield size={13} />
                <span>Quality</span>
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={activeTab === "code"}
                className={`rl-tab${activeTab === "code" ? " active" : ""}`}
                onClick={() => setActiveTab("code")}
              >
                <IconCode size={13} />
                <span>Code</span>
              </button>
            </div>
            <div className="rl-panel-scroll">
              {selectedFile ? (
                <div className="rl-muted-box">
                  <div className="mono">{selectedFile.path}</div>
                  <div>
                    {selectedFile.language} · {selectedFile.linesOfCode} LOC · {selectedFile.symbols.length} symbols
                  </div>
                </div>
              ) : (
                <div className="rl-muted-box">
                  Select a file or node on the architecture map to inspect dependencies, impact radius, and static
                  quality findings.
                </div>
              )}
            </div>
          </aside>
        )}
      </div>

      {paletteOpen && (
        <div
          className="rl-palette-backdrop"
          role="dialog"
          aria-modal="true"
          aria-label="Command palette"
          onClick={() => setPaletteOpen(false)}
        >
          <div className="rl-palette" onClick={(e) => e.stopPropagation()}>
            <div className="rl-palette-input-wrap">
              <IconSearch size={15} />
              <input
                className="rl-palette-input"
                autoFocus
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Search files, classes, or functions..."
              />
              <kbd className="rl-kbd">Esc</kbd>
            </div>
            <div className="rl-palette-list">
              {filteredPaletteFiles.length === 0 ? (
                <div className="rl-muted-box">
                  {files.length === 0 ? "No analyzed project loaded yet." : `No match for "${query}".`}
                </div>
              ) : (
                filteredPaletteFiles.map((file) => (
                  <button
                    key={file.id}
                    type="button"
                    className="rl-file-row"
                    onClick={() => {
                      setSelectedFileId(file.id);
                      setPaletteOpen(false);
                    }}
                  >
                    <span className={`rl-lang-dot ${file.language}`} />
                    <span className="mono">{file.path}</span>
                  </button>
                ))
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
