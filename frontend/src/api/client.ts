const rawApiBaseUrl = import.meta.env.VITE_API_BASE_URL as string | undefined;

function normalizeBaseUrl(value: string | undefined): string {
  const base = (value ?? "").trim();
  if (!base) {
    return "http://localhost:8000";
  }
  return base.endsWith("/") ? base.slice(0, -1) : base;
}

const apiBaseUrl = normalizeBaseUrl(rawApiBaseUrl);

export function apiUrl(path: string): string {
  if (!path.startsWith("/")) {
    return `${apiBaseUrl}/${path}`;
  }
  return `${apiBaseUrl}${path}`;
}
