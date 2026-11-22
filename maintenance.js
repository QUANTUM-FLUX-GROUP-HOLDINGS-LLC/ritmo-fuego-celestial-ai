// PERIODIC health check of the shell (VISION §2.6.1): re-tests every 30-60s
// and detects recovery of down micros. Fail-soft: if the cycle itself fails,
// keep the last known view; never crash the shell (criterion §2.6.4.5).
"use strict";

const INTERVAL_MS = 45_000;

async function tick() {
  try {
    const cfg = await (await fetch("config.json")).json();
    const idx = await (await fetch("index.json", { cache: "no-store" })).json();
    const results = [];
    for (const m of idx.micros || []) {
      try {
        const r = await fetch(m.health_url, { cache: "no-store" });
        results.push({ id: m.id, up: r.ok });
      } catch {
        results.push({ id: m.id, up: false });
      }
    }
    // TODO(F3): emit CustomEvent('shell:health', {detail: results}) so that
    // script.js re-renders the list. Placeholder until Phase 3.
    console.debug("[maintenance] health:", JSON.stringify(results));
  } catch (e) {
    console.warn("[maintenance] cycle failed; keeping last known view:", e);
  }
  setTimeout(tick, INTERVAL_MS);
}

if (typeof window !== "undefined") {
  setTimeout(tick, INTERVAL_MS); // starts after first render
}
