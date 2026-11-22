// Session engine: session timer with fade-out, instruction timeline, loop.
// Design review finding 3: fades are PRE-BAKED in the master audio by the
// pipeline; here we only manage timers, timelines and a volume ramp-out for
// session end (native element, no Web Audio API).
"use strict";
const Timer = {
  interval: null, endsAt: null,
  open(m, urls) {
    const audio = document.getElementById("session-audio");
    audio.src = urls.audio;
    audio.loop = true; // loop native; fades baked into master (finding 3)
    document.getElementById("session-title").textContent = m.title || "";
    document.getElementById("session-cover").src = urls.image || "";
    document.getElementById("watermark-info").textContent =
      m.watermark_id ? `watermark: ${m.watermark_id}` : "";
    document.getElementById("session").hidden = false;
    document.getElementById("session-list").hidden = true;
    // timeline of instructions (optional per manifest)
    this.timeline = m.timeline || [];
    audio.addEventListener("timeupdate", () => this.showInstruction(audio.currentTime));
  },
  showInstruction(t) {
    const el = document.getElementById("instruction");
    const current = [...this.timeline].reverse().find(i => i.start <= t);
    if (current && el.dataset.last !== current.text) {
      el.dataset.last = current.text;
      el.style.opacity = 0;
      setTimeout(() => { el.textContent = current.text; el.style.opacity = 1; }, 400);
    } else if (!this.timeline.length) {
      el.textContent = ""; // absent timeline → plain audio (criterion #11)
    }
  },
  start(minutes) {
    this.stop();
    const audio = document.getElementById("session-audio");
    audio.play().catch(() => {});
    if (!minutes || minutes <= 0) return; // "full track" mode: no timer
    this.endsAt = Date.now() + minutes * 60_000;
    this.interval = setInterval(() => {
      if (Date.now() >= this.endsAt) {
        this.stop();
        this.fadeOut(audio, 8000, () => { audio.pause(); }); // criterion #10: fade, not cut
      }
    }, 1000);
  },
  fadeOut(audio, ms, done) {
    const step = audio.volume / (ms / 100);
    const iv = setInterval(() => {
      audio.volume = Math.max(0, audio.volume - step);
      if (audio.volume <= 0) { clearInterval(iv); done(); }
    }, 100);
  },
  stop() { if (this.interval) { clearInterval(this.interval); this.interval = null; } }
};
