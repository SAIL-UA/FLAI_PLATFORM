/**
 * Public asset URL with base path so images work when app is served at /infographics/
 */
const BASE = (import.meta.env.BASE_URL || "/").replace(/\/$/, "") || "";

export function assetUrl(path: string): string {
  const p = path.startsWith("/") ? path.slice(1) : path;
  return `${BASE}/${p}`;
}
