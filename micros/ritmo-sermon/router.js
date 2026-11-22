// Hash routing: serie → sermón → capítulo with shareable timestamp (#t=840).
"use strict";
const Router = {
  parse() {
    const raw = location.hash.replace(/^#\/?/, "");
    const [path, query] = raw.split("?");
    const parts = path.split("/").filter(Boolean);
    const q = new URLSearchParams(query || "");
    return {
      serie: parts[0] || null,
      sermon: parts[1] || null,
      time: parseInt(q.get("t") || "0", 10) || 0
    };
  },
  go(hash) { location.hash = hash; },
  onChange(handler) { addEventListener("hashchange", () => handler(this.parse())); }
};
