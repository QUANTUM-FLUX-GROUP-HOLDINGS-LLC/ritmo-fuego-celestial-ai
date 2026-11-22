# ritmo-sermon

Bible-teaching micro — 20-40 min sermons, warm neutrals, comfortable reading.
Runtime-autonomous (ADR 0003): generation lives in the private pipeline.

## Extract and run standalone (VISION §2.4)

1. `cp -r micros/ritmo-sermon /tmp/sermon`
2. Edit `/tmp/sermon/config.json` — the only thing you touch.
3. `cd /tmp/sermon && python3 -m http.server 8080` → works alone.

## Files (rev 2)

| File | Responsibility |
|------|----------------|
| `sermon.js` / `sermon.css` | UI + reading identity (serif, line-height >= 1.6) |
| `transcript.js` | Chapters, scroll-sync, timestamp links (#t=) |
| `health-monitor.js` | Internal health cycle — own health.json only |
| `router.js` | Hash routing with shareable timestamps |
| `data/` | Index + manifests (audio/transcripts live in R2) |

## Specific behaviors

- Transcript absent → player works without sync, no error.
- Timestamp link opens audio at that exact minute.
- Speed control 0.75x-2x for teaching pace.
- No video in MVP (VISION §7.2).

## Boundaries

Never fetch `../`, shell, shared/ at runtime, or sibling micros (V§2.3, §2.6.2).
