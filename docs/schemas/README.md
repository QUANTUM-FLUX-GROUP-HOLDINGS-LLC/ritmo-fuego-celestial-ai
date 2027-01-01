# docs/schemas — Contrato frontend↔backend

Esquemas JSON del contrato entre el shell (`engine.js`) y el pipeline.

| Esquema | Archivo | Consumidor | Productor |
|---|---|---|---|
| `index.json` | `index.schema.json` | `engine.js` (shell) | Repo público (estático) |
| `health.json` | `health.schema.json` | `engine.js` (ping) | Pipeline (sube a R2) |

## Reglas del contrato

- `index.json` vive en la raíz del repo público. `micros[]` con `id`, `path`, `health_url`, `status` (`active|inactive`).
- `health.json` vive en R2 (`content.ritmofuegocelestialai.com/<micro>/health.json`). Campos: `micro`, `status` (`ok|degraded|built|down`), `version`, `last_check`, `note`.
- `engine.js` considera **vivo** solo `status: ok|degraded`. `built` y `down` → micro oculto. `status` ausente → se lee como `ok` (compatibilidad con stubs previos).
- El `health.json` del repo es **estático** (confirma deploy, no vida). La vida real la decide el ping del engine (VISION 5.5). El monitor externo (UptimeRobot) vigila al shell (tercera capa).
