// Hash routing: category → meditation, with session duration support.
"use strict";
const Router = {
  parse() {
    const parts = location.hash.replace(/^#\/?/, "").split("/").filter(Boolean);
    return { category: parts[0] || null, session: parts[1] || null };
  },
  go(hash) { location.hash = hash; },
  onChange(handler) { addEventListener("hashchange", () => handler(this.parse())); }
};
