// Internal health layer (VISION §5.4): checks ONLY this micro's health.json in
// the content store. Knows nothing about the shell or sibling micros. Fail-soft.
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
    } catch {
      this.status = "down"; // content store unreachable → degrade locally
    }
    return this.status;
  }
};
