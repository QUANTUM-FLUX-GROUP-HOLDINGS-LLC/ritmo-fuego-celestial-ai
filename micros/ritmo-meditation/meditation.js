// UI of THIS micro: list, focus mode (1 tap in / 1 tap out), night calm.
"use strict";
let CFG, IDX, STR;

async function j(url) { const r = await fetch(url); if (!r.ok) throw new Error(`HTTP ${r.status}`); return r.json(); }
function applyI18n(s) {
  document.querySelectorAll("[data-i18n]").forEach(el => { const k = el.getAttribute("data-i18n"); if (s[k]) el.textContent = s[k]; });
}

function renderList(state) {
  const list = document.getElementById("session-list");
  const items = (IDX?.sessions || []).filter(x => !state.category || x.category === state.category);
  list.innerHTML = "";
  document.getElementById("empty-catalog").hidden = items.length !== 0;
  for (const m of items) {
    const it = document.createElement("div");
    it.className = "session-item";
    it.innerHTML = `<strong>${m.title}</strong><br><small>${m.duration || ""}</small>`;
    it.onclick = () => Router.go(`#/${m.category}/${m.id}`);
    list.appendChild(it);
  }
}

(async function main() {
  try {
    const lang = navigator.language.startsWith("es") ? "es" : "en";
    STR = await j(`i18n/${lang}.json`); applyI18n(STR);
    CFG = await j("config.json");
    IDX = await j("data/index.json");
    const route = Router.parse();
    renderList(route);
    if (route.session) {
      const m = (IDX.sessions || []).find(x => x.id === route.session);
      if (m) { Timer.open(m, { audio: m.audio_url, image: m.cover_url }); Timer.start(0); }
    }
    Router.onChange((r) => {
      const m = (IDX.sessions || []).find(x => x.id === r.session);
      if (m) { Timer.open(m, { audio: m.audio_url, image: m.cover_url }); Timer.start(0); }
      else renderList(r);
    });
    // session minutes: restarting with chosen duration
    document.getElementById("session-minutes").addEventListener("change", (e) => {
      Timer.start(parseInt(e.target.value, 10));
    });
    // FOCUS MODE (criterion #9): 1 tap enters, 1 tap exits
    document.getElementById("focus-toggle").addEventListener("click", () => {
      document.body.classList.toggle("focus-mode");
      const btn = document.getElementById("focus-toggle");
      btn.textContent = document.body.classList.contains("focus-mode") ? STR.focus_exit : STR.focus_enter;
    });
    HealthMonitor.check();
  } catch (e) {
    document.getElementById("store-error").hidden = false;
    console.warn("[meditation] init degraded:", e);
  }
})();
