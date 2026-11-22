# ritmo-musical

Worship music micro — 52 genres at scale, dark theme with fire accents.
Autonomous in RUNTIME; content generation lives in the private pipeline (ADR 0003).

## Extract and run standalone (VISION §2.4)

1. `cp -r micros/ritmo-musical /tmp/musical`
2. Edit `/tmp/musical/config.json` — the ONLY thing you touch (paths).
3. Serve statically: `cd /tmp/musical && python3 -m http.server 8080`
4. Open http://localhost:8080 — works WITHOUT the shell and WITHOUT siblings.

## Files (modern names, rev 2)

| File | Responsibility |
|------|----------------|
| `musical.js` / `musical.css` | UI and identity of this space |
| `playback.js` | Streaming engine + watermark traceability (no forensic detection: ADR 0002) |
| `health-monitor.js` | Internal health cycle — checks ONLY its own health.json (V§5.4) |
| `router.js` | Hash routing: genre → album |
| `data/` | Catalog index + album manifests (binaries live in R2) |
| `i18n/` | UI strings of this micro |
| `metadata.json` | AI disclosure contract + required_files for validate-micro.sh |

## Boundaries (hard rules)

- Never fetch `../`, the shell, `shared/` at runtime, or sibling micros (V§2.3, §2.6.2).
- Allowed cross-origin: `content_store_base` (R2) and legal i18n (V§6.1).
