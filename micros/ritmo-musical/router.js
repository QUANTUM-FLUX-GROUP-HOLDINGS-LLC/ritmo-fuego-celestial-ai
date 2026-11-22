// Internal navigation: #/genre → #/genre/album — hash routing for shareable links.
"use strict";
const Router = {
  parse() {
    const parts = location.hash.replace(/^#\/?/, "").split("/").filter(Boolean);
    return { genre: parts[0] || null, album: parts[1] || null };
  },
  go(hash) { location.hash = hash; },
  onChange(handler) { addEventListener("hashchange", () => handler(this.parse())); }
};
