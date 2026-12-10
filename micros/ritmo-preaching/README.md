# ritmo-preaching

Micro autónomo de predicaciones: 30 idiomas, 20-40 min (ROADMAP F3.2), audio 100% IA con watermark forense (ADR 0002), extraíble y autosuficiente (VISION 2.6.4: borrar la raíz del repo no lo rompe). Nacido por réplica del molde worship (Serie S06) con el delta `transcript-engine.js`.

## Cómo funciona

- Carga `data/index.json` por `fetch()` — lista de series/sermones con `watermark_id` verificable.
- Player de audio nativo (`<audio controls>`) — sin librerías.
- **Delta preaching:** `transcript-engine.js` carga la transcripción acompañante (`transcript_url`) desde el content store mientras el audio suena — la predicación se lee mientras se escucha.
- Frontera: cero imports hacia la raíz; solo `fetch` de JSON por HTTP (regla de oro 2, README raíz).
- `router.js` enruta por hash (`#/`, `#/series/:series_id`, `#/audience/:audience`) — sin framework.
- i18n propio (`i18n/es.json`, `i18n/en.json`) — el micro navega sus traducciones (VISION 2.6.3).

## Desarrollo

```bash
python3 -m http.server 8000   # desde la raíz del micro
```

Valores hex finales de la paleta fuego: se decretan en F3 junto con la UI (BRAND.md).
