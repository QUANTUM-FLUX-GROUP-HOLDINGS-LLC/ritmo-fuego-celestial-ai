# micros/ — independent product units

Each micro is an autonomous, extractable runtime unit (VISION §2.2-2.6).
Generation lives in the PRIVATE pipeline repo — micros are runtime-autonomous
only (ADR 0003).

## Slots

- `ritmo-musical/` — **CREATED** (Phase 3.1, design review rev 2). Worship music,
  52 genres at scale, dark theme + fire accents.
- `ritmo-sermon/` — **CREATED** (Phase 3.2, design review rev 2). Teaching, 20-40 min, warm neutrals. Teaching, 20-40 min, warm neutrals. Design review ready.
- `ritmo-meditation/` — **CREATED** (Phase 3.3, design review rev 2). Contemplative, 3-7 min, cool tones. Contemplative, 3-7 min, cool tones. Design review ready.

## Before creating the NEXT micro, read and comply with

- VISION §2.2 internal structure (as amended by ADR 0003: NO generator/)
- VISION §2.3 prohibitions (micro space)
- VISION §2.6.2 shell↔micro isolation contract (JSON over HTTP only)
- VISION §2.6.4 acceptance criteria CI will enforce:
  1. Deleting `micros/` does not break the shell.
  2. Deleting the root does not break any micro.
  3. Zero `../` references from a micro (ESLint no-restricted-imports).
  4. The root references a micro only via URLs declared in `index.json`.
  5. All three down -> translated maintenance message, not an error.

## Naming convention (rev 2 — locked)

Modern responsibility-based names inside each micro, mirroring the shell:

| Micro | UI JS | CSS | Engine | Health |
|-------|-------|-----|--------|--------|
| shell (root) | shell.js | shell.css | health.js | health-monitor.js |
| ritmo-musical | musical.js | musical.css | playback.js | health-monitor.js |
| ritmo-sermon (future) | sermon.js | sermon.css | transcript.js | health-monitor.js |
| ritmo-meditation (future) | meditation.js | meditation.css | timer.js | health-monitor.js |

Generic legacy names (script.js, styles.css, engine.js) are FORBIDDEN everywhere.
`health-monitor.js` keeps the same name in every space by design: one concept,
one vocabulary, spatial isolation (VISION §2.3).

## When building a new micro

Register its `health_url` in the root `index.json` and declare its
`required_files` in `metadata.json` — `validate-micro.sh` is contract-driven.
