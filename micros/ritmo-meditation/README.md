# ritmo-meditation

Micro autónomo de meditaciones guiadas: 30 idiomas, 3-7 min (ROADMAP F3.3), audio 100% IA con watermark forense (ADR 0002), extraíble y autosuficiente (VISION 2.6.4: borrar la raíz del repo no lo rompe). Nacido por réplica del molde worship/preaching (Series S06/S07) con el delta timer/loop/fade.

## Cómo funciona

- Carga `data/index.json` por `fetch()` — lista de series/meditaciones con `watermark_id` verificable.
- Player de audio nativo (`<audio controls>`) — sin librerías.
- **Delta meditation:** loop (repetir) y fade-out (fundido para dormir) — la meditación no se busca: se programa. El fade baja el volumen en los últimos 30 s del tramo programado según `duration_min` del catálogo (contrato F2.1).
- Frontera: cero imports hacia la raíz; solo `fetch` de JSON por HTTP (regla de oro 2, README raíz).
- `router.js` enruta por hash (`#/`, `#/series/:series_id`, `#/audience/:audience`) — sin framework.
- i18n propio (`i18n/es.json`, `i18n/en.json`) — el micro navega sus traducciones (VISION 2.6.3).

## Desarrollo

```bash
python3 -m http.server 8000   # desde la raíz del micro
```

Valores hex finales de la paleta fuego: se decretan en F3 junto con la UI (BRAND.md).
