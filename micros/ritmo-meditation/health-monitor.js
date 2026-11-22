// Internal health layer (V§5.4): ONLY this micro's health.json. Fail-soft.
"use strict";
const HealthMonitor = {
  status: "unknown",
  async check() {
    try {
      const cfg = await (await fetch("config.json")).json();
      const url = cfg.content_store_base.replace(/\/$/, "") + "/health.json";
      const ctrl = new AbortController();
      const t = setTimeout(() => ctrl.abort(), 5000);
      const res = await fetch(url, { signal: ctrl.signal, cache: "no-store" });
      clearTimeout(t);
      this.status = res.ok ? "ok" : "down";
    } catch { this.status = "down"; }
    return this.status;
  }
};
