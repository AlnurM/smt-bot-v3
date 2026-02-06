/**
 * API and app config. Override via env: VITE_API_BASE_URL (e.g. in .env or Railway).
 */
export const API_BASE_URL: string =
  (import.meta.env.VITE_API_BASE_URL ?? '').toString().replace(/\/$/, '') ||
  'http://localhost:8000'
