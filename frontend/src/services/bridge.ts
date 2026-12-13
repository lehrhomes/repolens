import type { ImpactReport, ProjectSnapshot } from "../types/repolens";

declare global {
  interface Window {
    __TAURI_INTERNALS__?: {
      invoke?: <T>(cmd: string, args?: Record<string, unknown>) => Promise<T>;
    };
  }
}

export interface BridgeStatus {
  runtime: "tauri" | "browser";
  connected: boolean;
}

export function getBridgeStatus(): BridgeStatus {
  const hasTauri = typeof window !== "undefined" && typeof window.__TAURI_INTERNALS__?.invoke === "function";
  return {
    runtime: hasTauri ? "tauri" : "browser",
    connected: hasTauri
  };
}

async function invokeCommand<T>(command: string, args?: Record<string, unknown>): Promise<T> {
  const invoke = window.__TAURI_INTERNALS__?.invoke;
  if (!invoke) {
    throw new Error(
      `Desktop backend not connected (command "${command}" requires the Tauri runtime or local API bridge).`
    );
  }
  return invoke<T>(command, args);
}

export async function analyzeProject(rootPath: string): Promise<ProjectSnapshot> {
  return invokeCommand<ProjectSnapshot>("analyze_project", { rootPath });
}

export async function fetchImpactReport(targetId: string): Promise<ImpactReport> {
  return invokeCommand<ImpactReport>("get_impact_report", { targetId });
}

export async function readFileSource(filePath: string): Promise<string> {
  return invokeCommand<string>("read_file_source", { filePath });
}
