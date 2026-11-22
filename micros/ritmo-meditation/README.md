# ritmo-meditation

Guided-meditation micro — 3-7 min, cool tones, focus mode.
Runtime-autonomous (ADR 0003): generation lives in the private pipeline.

## Extract and run standalone (VISION §2.4)

1. `cp -r micros/ritmo-meditation /tmp/meditation`
2. Edit `/tmp/meditation/config.json` — the only thing you touch.
3. `cd /tmp/meditation && python3 -m http.server 8080` → works alone.

## Files (rev 2)

| File | Responsibility |
|------|----------------|
| `meditation.js` / `meditation.css` | UI + calm identity; focus mode (CSS class) |
| `timer.js` | Session timer, loop, instruction timeline, fade-out at session end |
| `health-monitor.js` | Internal health cycle — own health.json only |
| `router.js` | Hash routing: category → session |
| `data/` | Index + manifests (audio lives in R2) |

## Mini-ADR: fades (design review finding 3)

Crossfades and loop-silences are PRE-BAKED into the master audio by the pipeline
(ROADMAP 2.3: "whisper TTS + silences + fade"). The client uses native `<audio
loop>`; the only runtime fade is the session-end volume ramp (Timer.fadeOut,
8s). No Web Audio API: the client stays vanilla-trivial.

## Specific behaviors

- Focus mode: 1 tap in / 1 tap out; zero parasitic UI during playback.
- Session end → audible fade, never a hard cut.
- Timeline absent → session plays as plain audio.
- prefers-reduced-motion respected.
- Whole page < 150 KB of own assets (minimalism is measurable).

## Boundaries

Never fetch `../`, shell, shared/ at runtime, or sibling micros (V§2.3, §2.6.2).
