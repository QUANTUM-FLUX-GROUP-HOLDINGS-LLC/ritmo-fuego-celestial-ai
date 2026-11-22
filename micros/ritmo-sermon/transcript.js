// Transcript engine: chapters, scroll-sync with <audio>, in-text search.
// Acceptance: transcript absent → player works without sync, no error (#11).
"use strict";
const Transcript = {
  paragraphs: [],
  open(track, urls) {
    const body = document.getElementById("transcript");
    const nav = document.getElementById("chapters");
    body.innerHTML = ""; nav.innerHTML = ""; this.paragraphs = [];
    if (!urls.transcript) return; // graceful: sermon without transcript
    fetch(urls.transcript).then(r => r.json()).then(t => {
      this.paragraphs = t.paragraphs || [];
      for (const p of this.paragraphs) {
        const el = document.createElement("p");
        el.textContent = p.text;
        if (p.start != null) el.dataset.start = p.start;
        body.appendChild(el);
      }
      for (const c of t.chapters || []) {
        const a = document.createElement("a");
        a.href = "#"; a.textContent = `${fmt(c.start)} ${c.title}`;
        a.onclick = (e) => {
          e.preventDefault();
          const audio = document.getElementById("reader-audio");
          audio.currentTime = c.start; audio.play().catch(() => {});
        };
        nav.appendChild(a);
      }
    }).catch(() => {}); // fail-soft: sync is an enhancement, not a requirement
  },
  sync(currentTime) {
    if (!this.paragraphs.length) return;
    const body = document.getElementById("transcript");
    let active = null;
    for (const p of this.paragraphs) {
      if (p.start != null && p.start <= currentTime) active = p;
    }
    body.querySelectorAll("p").forEach((el, i) => {
      el.classList.toggle("current", this.paragraphs[i] === active);
      if (this.paragraphs[i] === active && active) {
        el.scrollIntoView({ block: "center", behavior: "smooth" });
      }
    });
  }
};
function fmt(s) { const m = Math.floor(s / 60); return `${m}:${String(Math.floor(s % 60)).padStart(2, "0")}`; }
