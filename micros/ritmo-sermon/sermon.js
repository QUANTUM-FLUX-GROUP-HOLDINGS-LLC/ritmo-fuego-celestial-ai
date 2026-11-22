// UI of THIS micro: series list, reader, playback speed, scroll-sync wiring.
"use strict";
let CFG, IDX, STR;

async function j(url) { const r = await fetch(url); if (!r.ok) throw new Error(`HTTP ${r.status}`); return r.json(); }
function applyI18n(s) {
  document.querySelectorAll("[data-i18n]").forEach(el => { const k = el.getAttribute("data-i18n"); if (s[k]) el.textContent = s[k]; });
}

function renderList(state) {
  const list = document.getElementById("sermon-list");
  const sermons = (IDX?.sermons || []).filter(x => !state.serie || x.serie === state.serie);
  list.innerHTML = "";
  document.getElementById("empty-catalog").hidden = sermons.length !== 0;
  for (const s of sermons) {
    const item = document.createElement("div");
    item.className = "sermon-item";
    item.innerHTML = `<strong>${s.title}</strong><br><small>${s.duration || ""}</small>`;
    item.onclick = () => Router.go(`#/${s.serie}/${s.id}`);
    list.appendChild(item);
  }
}

function openSermon(s, time) {
  const audio = document.getElementById("reader-audio");
  document.getElementById("reader-title").textContent = s.title || "";
  document.getElementById("reader-cover").src = s.cover_url || "";
  document.getElementById("watermark-info").textContent = s.watermark_id ? `watermark: ${s.watermark_id}` : "";
  audio.src = s.audio_url;
  if (time > 0) { audio.currentTime = time; }
  audio.play().catch(() => {});
  Transcript.open(s, { transcript: s.transcript_url });
  document.getElementById("reader").hidden = false;
}

(async function main() {
  try {
    const lang = navigator.language.startsWith("es") ? "es" : "en";
    STR = await j(`i18n/${lang}.json`); applyI18n(STR);
    CFG = await j("config.json");
    IDX = await j("data/index.json");
    const route = Router.parse();
    renderList(route);
    if (route.sermon) {
      const s = (IDX.sermons || []).find(x => x.id === route.sermon);
      if (s) openSermon(s, route.time);
    }
    Router.onChange((r) => {
      const s = (IDX.sermons || []).find(x => x.id === r.sermon);
      if (s) openSermon(s, r.time); else renderList(r);
    });
    // scroll-sync + speed control
    document.getElementById("reader-audio").addEventListener("timeupdate", (e) => Transcript.sync(e.target.currentTime));
    document.getElementById("speed").addEventListener("change", (e) => {
      document.getElementById("reader-audio").playbackRate = parseFloat(e.target.value);
    });
    HealthMonitor.check();
  } catch (e) {
    document.getElementById("store-error").hidden = false;
    console.warn("[sermon] init degraded:", e);
  }
})();
