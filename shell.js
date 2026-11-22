// Shell-only logic: load index.json, ping health_url, render the list.
// FORBIDDEN (VISION §2.6.2): importing or referencing code from micros/.
// The boundary with micros is fetching JSON over HTTP. Nothing else.
"use strict";

async function fetchJson(url, timeoutMs) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    const res = await fetch(url, { signal: ctrl.signal });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } finally {
    clearTimeout(t);
  }
}

(async function main() {
  const cfg = await fetchJson("config.json", 5000);
  const idx = await fetchJson("index.json", 5000);

  async function checkMicro(micro) {
    try {
      await fetchJson(micro.health_url, cfg.health_check_timeout_ms);
      return micro;
    } catch {
      return null; // micro is down -> hidden (graceful degradation, VISION §5)
    }
  }

  const up = (await Promise.all((idx.micros || []).map(checkMicro)))
    .filter(Boolean);

  const list = document.getElementById("micro-list");
  for (const micro of up) {
    const a = document.createElement("a");
    a.href = micro.url;
    a.textContent = micro.name || micro.id;
    list.appendChild(a);
  }

  // All down (or empty index with no micros) -> maintenance message
  if (up.length === 0) {
    document.getElementById("maintenance-msg").hidden = false;
  }
})();
