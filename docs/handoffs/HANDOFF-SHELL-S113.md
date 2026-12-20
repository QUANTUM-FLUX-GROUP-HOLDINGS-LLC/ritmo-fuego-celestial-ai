# HANDOFF-SHELL-S113.md — Serie S113: la deuda de interfaz de 3.4b se cierra — responsive 320–768 px medido en Chrome, Lighthouse ≥ 90 en los 5, estados vacíos traducidos y `lang` dinámico

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20
**Versión:** 1.0 — decreto «procede» tras S112 (24343fe). Se ejecuta la cola S113 completa en su parte de código: responsive, Lighthouse, estados vacíos/error y accesibilidad. El `og-image` PNG y lo gated (R2+CORS, audio F2.1, cargos del mantenedor) siguen fuera.

## 0. Stage 0

- HEAD == origin/main == `24343fe` (acta S112). Árbol limpio.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.
- Instrumentos de partida: `npm run lint` RC=0, shell 7/7, worship 10/10, preaching 11/11, meditation 12/12, study 13/13, export 64/64.

## 1. Lo que destapó la medición (hallazgos reales)

Medido con Chrome headless (CDP) y Lighthouse 12.8.2 sobre los 5 `index.html`, no de oído:

1. **El shell desbordaba a 320 px.** `scrollWidth = 373` con el viewport pedido a 320 (el layout viewport se estiraba): `.shell-header` era `flex` sin `flex-wrap` y `.header-right` llevaba `flex-shrink: 0`. En 375/412/768 ya cabía.
2. **CLS 0.58 en preaching y 0.37 en meditation.** La nav de chips nace vacía y crece al llenarse tras el boot, empujando `<main>` (`body > main.worship-main` como culpable en Lighthouse). worship 0.07 · study 0.12 · shell 0.10.
3. **Los chips del timer de meditation eran ilegibles.** `.timer-chip` no declaraba `color`: heredaba negro del UA sobre `#0d1114` → contraste **1.1:1**, Lighthouse color-contrast 0 (3 elementos) → accessibility 94.
4. **`<html lang>` no seguía al idioma de la UI.** `setLang()` traducía `aria-label` y textos pero dejaba `lang="es"` fijo.
5. **No había estado vacío de catálogo por micro.** Con `series: []` el `renderHome()` pintaba una rejilla en blanco. Y `Engine.t()` devolvía la llave cruda (`ui.load_failed`) si el diccionario no había cargado; worship además hardcodeaba el error en español.

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `styles.css` | `.shell-header` `flex-wrap: wrap` + `gap: 0.75rem 1rem`; `.brand-block { min-width: 0 }`; `.header-right { flex-wrap: wrap; margin-left: auto }` (sin `flex-shrink: 0`). |
| 2 | 4 `micros/*/styles.css` | `.worship-header` `flex-wrap: wrap` + gap; `.audience-nav/.genre-nav` con `min-height: calc(0.9rem*2 + 0.25rem*2 + 0.85rem*1.6 + 2px + 1px)` (reserva una fila de chips → CLS ≤ 0.07). |
| 3 | `micros/ritmo-meditation/styles.css` | `.timer-chip { color: var(--rfc-med-fg) }` — 1.1:1 → 15.7:1. |
| 4 | `engine.js` (shell) + 4 `micros/*/engine.js` | `document.documentElement.lang = lang` en `setForceLang`; `Engine.t(key, fallback)` con fallback opcional. |
| 5 | 4 `micros/*/script.js` | `renderHome()` con catálogo vacío → `<p class="empty">` traducido; `setLang` escribe `html lang`; `ui.load_failed` con fallback; worship deja de hardcodear el texto. |
| 6 | 4 `micros/*/i18n/{es,en}.json` | Clave nueva `ui.empty_catalog`. |
| 7 | 4 `shared/tooling/tests/smoke-micro-*.js` | TEST nuevo: catálogo vacío → estado vacío traducido + `html lang` dinámico. worship 11/11 · preaching 12/12 · meditation 13/13 · study 14/14. Stub `document.documentElement`. |
| 8 | `ROADMAP.md` 1.5.0 | 3.4b: accesibilidad, responsive, Lighthouse y estados vacíos → `[x]`. |
| 9 | `REPO-MAP.md` 1.5.0 | Smokes 11/12/13/14. |
| 10 | `CHANGELOG.md` | Entrada S113. |

## 3. Verificaciones

- **Responsive, medido (Chrome headless, CDP `Emulation.setDeviceMetricsOverride`):** 5 páginas × 4 anchos (320/375/412/768) → `scrollWidth == innerWidth` en **20/20**. Antes: shell 320 → 373.
- **CLS medido (PerformanceObserver, tras el fix):** 320: 0.003/0.037/0.067/0.020/0.000 · 375: 0.002/0.033/0.064/0.028/0.000 · 768: 0.001/0.011/0.036/0.019/0.002 (shell, worship, preaching, meditation, study). Antes: preaching 0.47–0.53, meditation 0.30–0.34.
- **Lighthouse 12.8.2 (Chrome headless, `--headless=new`), tras el fix:**
  - shell: performance 100 · accessibility 100 · best-practices 93 · seo 90
  - worship: 100 · 100 · 96 · 90
  - preaching: 99 · 100 · 96 · 90
  - meditation: 100 · 100 · 96 · 90
  - study: 100 · 100 · 96 · 90
  - Antes: performance 98/99/78/82/96; accessibility meditation 94 (color-contrast 0).
  - Lo que queda bajo 100 es del entorno local, no del código: sin compresión ni cache (servidor de prueba), `favicon.ico` 404 (los HTML no enlazan favicon), los 4 `health.json` NXDOMAIN (bucket no existe, F1.2) y `meta-description` (seo).
- **Contraste:** `.timer-chip` `#e4ebef` sobre `#0d1114` = **15.74:1** (antes negro 1.11:1).
- **Instrumentos, todos RC=0:** eslint · stylelint (5 CSS) · depcruise · shell 7/7 · worship 11/11 · preaching 12/12 · meditation 13/13 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-micro · audit-catalog · runner 43/43 · batería 35/35 · M1–M9 9/9.

## 4. Cola S114 (propuesta)

1. `og-image` PNG (F5.4) — único resto de 3.4b; es binario, choca con VISION §4.3 (imagen pesada) → se decide si va en repo o solo en el content store.
2. Lo gated de siempre: bucket R2 + CORS (F1.2), audio real F2.1, cargos del mantenedor.
3. Opcional: `meta description` en los 5 HTML (SEO 90 → 100); `favicon` enlazado desde `docs/brand-assets/favicon.svg`.

## 5. Marcador final

**La centésima decimotercera sesión mide en vez de creer.** El shell se plegaba a 320 px como un acordeón (373 de ancho); ahora cabe en 320 exactos. La nav dejó de empujar el contenido (CLS 0.58 → 0.07) reservando su fila antes de llenarse. Los chips del timer dejan de ser tinta negra sobre tinta negra (1.1:1 → 15.7:1). El `lang` sigue al idioma, el catálogo vacío habla, la llave cruda no se le enseña a nadie. Lighthouse: perf 99–100 y a11y 100 en los cinco. Todo instrumento en verde.

---

*Nota de origen: la sesión ciento trece ejecutó «procede» sobre la cola de S113. La medición (CDP + Lighthouse) mandó sobre la intuición: de las cuatro casillas de 3.4b, las tres de código caen; el `og-image` queda para quien decida cómo se llama la excepción a VISION §4.3.*
