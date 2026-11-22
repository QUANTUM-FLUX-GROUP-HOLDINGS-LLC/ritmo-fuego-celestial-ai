// GLOBAL health layer of the shell (VISION §2.6.1, §5.4).
// Parallel pings to health_url with 5s timeout. Shares no code with the
// internal engines of the micros; they communicate over HTTP only.
"use strict";
const DEFAULT_TIMEOUT_MS = 5000;

async function pingHealth(healthUrl, timeoutMs = DEFAULT_TIMEOUT_MS) {
  try {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), timeoutMs);
    const res = await fetch(healthUrl, { signal: ctrl.signal, cache: "no-store" });
    clearTimeout(t);
    return { url: healthUrl, up: res.ok, status: res.status };
  } catch {
    return { url: healthUrl, up: false, status: 0 };
  }
}

async function checkAllMicros(index) {
  // Parallel, per-micro timeout. Never blocks the whole shell.
  return Promise.all((index.micros || []).map((m) => pingHealth(m.health_url)));
}

// CommonJS-friendly, so scheduled-healthcheck can reuse this under Node.
if (typeof module !== "undefined" && module.exports) {
  module.exports = { pingHealth, checkAllMicros };
}
