// UI of THIS micro: genre filters, album grid, favorites (localStorage),
// i18n. ZERO shell logic, ZERO imports beyond its own space (V§2.3, §2.6.2).
"use strict";

let CFG, IDX, STR;

async function j(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

function applyI18n(strings) {
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const k = el.getAttribute("data-i18n");
    if (strings[k]) el.textContent = strings[k];
  });
}

async function favorites(action, albumId) {
  const key = "rfc-musical-favorites";
  let favs = JSON.parse(localStorage.getItem(key) || "[]");
  if (action === "toggle") {
    favs = favs.includes(albumId) ? favs.filter(x => x !== albumId) : [...favs, albumId];
    localStorage.setItem(key, JSON.stringify(favs));
  }
  return favs;
}

async function render(state) {
  const grid = document.getElementById("album-grid");
  const albums = (IDX?.albums || [])
    .filter(a => !state.genre || a.genre === state.genre);
  grid.innerHTML = "";
  document.getElementById("empty-catalog").hidden = albums.length !== 0;
  for (const a of albums) {
    const card = document.createElement("div");
    card.className = "album-card";
    card.innerHTML = `<img src="${a.cover_url}" alt="" loading="lazy"><div class="name">${a.title}</div>`;
    card.onclick = () => { Router.go(`#/${a.genre}/${a.id}`); };
    grid.appendChild(card);
  }
}

(async function main() {
  try {
    const lang = navigator.language.startsWith("es") ? "es" : "en";
    STR = await j(`i18n/${lang}.json`);
    applyI18n(STR);
    CFG = await j("config.json");
    IDX = await j("data/index.json");
    const nav = document.getElementById("genre-nav");
    for (const g of IDX.genres || []) {
      const a = document.createElement("a");
      a.href = `#/${g.id}`; a.textContent = g.name;
      nav.appendChild(a);
    }
    render(Router.parse());
    Router.onChange(render);
    HealthMonitor.check(); // local degradation signal; shell reports globally
  } catch (e) {
    const err = document.getElementById("store-error");
    if (err) { err.hidden = false; }
    console.warn("[musical] init degraded:", e);
  }
})();
