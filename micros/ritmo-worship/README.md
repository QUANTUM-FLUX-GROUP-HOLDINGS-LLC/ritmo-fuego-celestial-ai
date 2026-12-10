# ritmo-worship

Micro autónomo de música de adoración: 52 géneros (ROADMAP F3.1), audio 100% IA con watermark forense (ADR 0002), extraíble y autosuficiente (VISION 2.6.4: borrar la raíz del repo no lo rompe).

## Cómo funciona

- Carga `data/index.json` por `fetch()` — lista de álbumes/tracks con `watermark_id` verificable.
- Player de audio nativo (`<audio controls>`) — sin librerías.
- Frontera: cero imports hacia la raíz; solo `fetch` de JSON por HTTP (regla de oro 2, README raíz).
- `router.js` enruta por hash (`#/genero/:genre`, `#/album/:album_id`, `#/`) — sin framework.

## Desarrollo

```bash
python3 -m http.server 8000   # desde la raíz del micro
```

Valores hex finales de la paleta fuego: se decretan en F3 junto con la UI (BRAND.md).
