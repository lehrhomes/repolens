export type SupportedLanguage = "python" | "typescript" | "javascript" | "tsx";

export type ConfidenceLevel = "certain" | "likely" | "possible";

export type GraphZoomLevel = "folders" | "files" | "symbols";

export type InspectorTab = "overview" | "impact" | "quality" | "code";

export interface SymbolInfo {
  id: string;
  fileId: string;
  name: string;
  kind: "function" | "class" | "method";
  startLine: number;
  endLine: number;
  complexity: number;
  exported: boolean;
}

export interface FileNode {
  id: string;
  path: string;
  name: string;
  directory: string;
  language: SupportedLanguage;
  linesOfCode: number;
  symbols: SymbolInfo[];
}

export interface DependencyEdge {
  id: string;
  sourceId: string;
  targetId: string;
  kind: "import" | "call";
  confidence: ConfidenceLevel;
  reason: string;
  line?: number;
}

export interface QualityFinding {
  id: string;
  severity: "info" | "warning" | "error";
  category:
    | "unused_symbol"
    | "duplicate_code"
    | "high_complexity"
    | "cyclic_dependency"
    | "broken_import"
    | "structure";
  filePath: string;
  line?: number;
  title: string;
  explanation: string;
  confidence: ConfidenceLevel;
}

export interface ImpactTarget {
  fileId: string;
  filePath: string;
  confidence: ConfidenceLevel;
  reason: string;
  isTestFile: boolean;
}

export interface ImpactReport {
  targetId: string;
  directDependents: ImpactTarget[];
  transitiveDependents: ImpactTarget[];
  recommendedTests: ImpactTarget[];
}

export interface ProjectSnapshot {
  rootPath: string;
  name: string;
  analyzedAt: string;
  languages: SupportedLanguage[];
  files: FileNode[];
  edges: DependencyEdge[];
  findings: QualityFinding[];
}
