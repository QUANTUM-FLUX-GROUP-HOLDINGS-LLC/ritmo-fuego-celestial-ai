// Streaming engine of THIS micro: audio from content store (R2), hash trust
// display. FORENSIC DETECTION IS NOT HERE — that is the pipeline's job (ADR 0002);
// here we surface watermark_id for traceability in the UI.
"use strict";
const Playback = {
  current: null,
  open(track, urls) {
    this.current = track;
    const audio = document.getElementById("player-audio");
    audio.src = urls.audio;             // absolute URL from manifest
    audio.play().catch(() => {});       // autoplay policies: user taps play
    document.getElementById("player-title").textContent = track.title || "";
    document.getElementById("player-meta").textContent =
      `${track.language || ""} · ${track.duration || ""}`;
    document.getElementById("player-cover").src = urls.image || "";
    document.getElementById("watermark-info").textContent =
      track.watermark_id ? `watermark: ${track.watermark_id}` : "";
    document.getElementById("player").hidden = false;
  }
};
