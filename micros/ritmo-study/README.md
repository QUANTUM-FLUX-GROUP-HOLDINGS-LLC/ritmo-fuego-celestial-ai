# ritmo-study

Micro autónomo de estudios expositivos multi-parte (ADR 0004, ROADMAP §6.5, F6.5): 30 idiomas, 15-35 min por parte, audio 100% IA con watermark forense (ADR 0002), extraíble y autosuficiente (VISION 2.6.4: borrar la raíz del repo no lo rompe). Nacido por réplica del molde worship/preaching/meditation (Series S06/S07/S08) con el delta de progreso por parte.

## Cómo funciona

- Carga `data/index.json` por `fetch()` — series de estudios (partes numeradas `part`/`total_parts`) con `watermark_id` verificable.
- Player de audio nativo (`<audio controls>`) — sin librerías.
- **Delta study (ADR 0004):** cada estudio es una parte de una serie (`study-romans-01..08`, en las lenguas de la matriz). Al reproducir una parte queda marcada como escuchada (`RFC_STUDY_PROGRESS` en localStorage propio del micro). Sin loop/fade: el estudio se escucha en orden.
- **Regla dura de copyright bíblico (ADR 0004 §4):** solo traducciones de dominio público (`copyright_status: "public_domain"`, `bible_translation_ref` por idioma). Fuera de la tabla §4 = no-generación.
- **Audio bíblico (biblia/audio-bible):** sin entradas en disco; la biblioteca navegable por libro/capítulo no se inventa — nace vacía hasta que el pipeline publique (F6.5).
- Frontera: cero imports hacia la raíz; solo `fetch` de JSON por HTTP (regla de oro 2, README raíz).
- `router.js` enruta por hash (`#/`, `#/series/:series_id`, `#/audience/:audience`) — sin framework.
- i18n propio (`i18n/es.json`, `i18n/en.json`) — el micro navega sus traducciones (VISION 2.6.3).

## Desarrollo

```bash
python3 -m http.server 8000   # desde la raíz del micro
```

Valores hex finales de la paleta fuego: se decretan en F3 junto con la UI (BRAND.md).
