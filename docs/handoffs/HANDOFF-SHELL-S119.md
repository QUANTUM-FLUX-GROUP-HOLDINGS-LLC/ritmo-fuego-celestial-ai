# HANDOFF-SHELL-S119.md — Serie S119: página estática en inglés por micro (`micros/ritmo-*/index-en.html`) — las 4 tarjetas `-en` de S117 quedan cableadas, `hreflang` recíproco en los 9 pares y `en/index.html` enlaza a las páginas inglesas

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20
**Versión:** 1.0 — decreto «procede en orden» tras S118 (37fcc66). Se ejecuta la única pieza de la cola S119: las páginas `en/` por micro (el shell ya tenía la suya desde S118).

## 0. Stage 0

- HEAD == `37fcc66` (cierre S118). Árbol limpio.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.

## 1. Decisiones de diseño (lo que el contrato impuso)

- **`index-en.html` junto al `index.html`**, no en subcarpeta: `validate-micro.sh` prohíbe `../`, así que `config.json`, `data/`, `engine.js` e `i18n/` resuelven igual sin `<base>` (el shell sí lo necesita porque `en/` está un nivel por debajo). Frontera intacta, autonomía intacta: copiar la carpeta y funciona.
- **`hreflang` con URL absoluta** (Google exige URL cualificada) → la frontera de `validate-micro.sh` admite **solo** `href="https://ritmofuegocelestialai.com/micros/<el propio micro>/…"`, con el nombre leído del campo `micro` de `config.json` (no del nombre de carpeta: un micro copiado a otro repo sigue pasando). Otro micro o la raíz siguen muriendo — falsado a mano (dos sabotajes RC=1).
- **`en/index.html` enlaza a las páginas inglesas** con `window.RFC_SHELL_EN_LINKS = true`, mismo patrón que `RFC_SHELL_FORCE_LANG`: la página declara, el engine obedece (`micro.path + 'index-en.html'`; sin bandera, `micro.path`).

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `micros/ritmo-{worship,preaching,meditation,study}/index-en.html` (4 nuevos) | Página estática en inglés por micro: mismo marcado que el `index.html` con textos en inglés (`lang="en"`, title/description, tagline, badge «100% AI content», loading, now-playing, export button, aria-labels), `window.RFC_SHELL_FORCE_LANG = 'en'`. Los deltas se conservan: transcript-panel (preaching), timer chips (meditation), estudio (study). |
| 2 | Open Graph de los 4 `index-en.html` | `og:image` → `og-image-{worship,preaching,meditation,study}-en.png` (S117, por fin cableadas las 4), `og:locale` en_US, `og:locale:alternate` es_ES, `og:url` propio, `og:image:alt` en inglés, `twitter:card`. |
| 3 | 4 `index.html` + 4 `index-en.html` | `link rel="alternate" hreflang` recíproco por micro: `es` → `…/ritmo-*/`, `en` → `…/ritmo-*/index-en.html`, `x-default` → español. Total: 9 pares de página (shell + 4 micros). |
| 4 | `engine.js` | `Engine._microHref(micro)`: con `RFC_SHELL_EN_LINKS === true` → `micro.path + 'index-en.html'`; si no, `micro.path`. `_renderMicroCard` usa el helper. |
| 5 | `en/index.html` | `window.RFC_SHELL_EN_LINKS = true` junto a `RFC_SHELL_FORCE_LANG = 'en'`. |
| 6 | `micros/ritmo-meditation/script.js` + `i18n/{es,en}.json` | **Hueco real curado:** los chips del timer (`btn-loop`, `btn-fadeout`) no pasaban por `applyHeader` → quedaban en español al cambiar de idioma y en `index-en.html`. Claves nuevas `ui.timer_loop` / `ui.timer_fadeout` («🔁 Repetir»/«🌙 Fundido para dormir» ↔ «🔁 Loop»/«🌙 Sleep fade-out») y dos entradas en el mapa de `applyHeader`. |
| 7 | `shared/tooling/validate-micro.sh` | Frontera afinada: única excepción `href="https://ritmofuegocelestialai.com/micros/<micro-de-config.json>/…"`; `basename` del dir como fallback. Se reportan las líneas ofensoras. |
| 8 | `shared/tooling/tests/smoke-shell.js` | 7→8: TEST 8 (página en inglés → `index-en.html`; raíz → `micro.path`), medido por `render()`, superficie pública. |
| 9 | `shared/tooling/tests/smoke-micro-meditation.js` | 13→14: TEST 14 (chips del timer traducidos es↔en). |
| 10 | `docs/DEPLOYMENT.md` 1.5.0 | §5.1: tabla de tarjetas con las 5 `-en` (10 filas), nota S119: `index-en.html` por micro, `RFC_SHELL_EN_LINKS`, `hreflang` en 9 pares, excepción de frontera, `curl -I` de `/en/` y de un `index-en.html`. |
| 11 | `docs/BRAND.md` 1.6.0 | Las 4 tarjetas `-en` de los micros cableadas a sus `index-en.html`; ya no queda ninguna sin cablear. |
| 12 | `ROADMAP.md` 1.11.0 · `REPO-MAP.md` 1.9.0 | Cambios vs 1.10.0; líneas de `index-en.html` en los 4 micros y del helper en `en/index.html`; smokes 8/8 y 14/14. |
| 13 | `CHANGELOG.md` | Entrada S119. |

## 3. Verificaciones

- **Medido en Chrome headless (CDP, 412 px):** las 4 `index-en.html` arrancan en inglés — `documentElement.lang = "en"`, tagline/badge/now-playing en inglés, vista renderizada con datos (worship: «Albums | Fuego Vol. 1 | 4 tracks…», preaching: «Series | Fe Vol. 1…», meditation: «Series | Paz Vol. 1 | 7 meditations…», study: «Series | Romanos… 23 studies»), `og:image` = la tarjeta `-en`, `og:locale` en_US, `hreflang` recíproco en los tres valores, `scrollWidth == innerWidth` a 412.
- **`en/index.html`:** con el shell cargado en inglés, los enlaces de micros salen como `micros/ritmo-*/index-en.html` (TEST 8 y prueba en navegador); sin la bandera vuelven a `micros/ritmo-*/`.
- **Responsive 320/375/768:** 15/15 combinaciones (5 páginas en inglés) con `scrollWidth == innerWidth`.
- **Lighthouse 12.8.2 en Chrome headless:** 4 `index-en.html` → 100/100/100/100 (perf/a11y/bp/seo); `en/index.html` → 100/100/93/100 (el 93 es el NXDOMAIN de `health.json`, bucket R2 inexistente F1.2 — no es código; idéntico a S118).
- **Frontera falsable:** copia de worship con `href` a ritmo-study → rc=1; con `../styles.css` → rc=1; copia sana con `config.json` intacto → rc=0.
- **Instrumentos, todos RC=0:** eslint · stylelint (5 CSS) · depcruise · shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-micro · audit-catalog · runner 43/43 · batería 35/35 · M1–M9 9/9.

## 4. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Bucket R2 + CORS** (F1.2): `content.ritmofuegocelestialai.com` sigue NXDOMAIN.
2. **DNS / Pages** (checklist §4): cuando el dominio apunte, `curl -I` sobre `/en/` y sobre los 4 `index-en.html` + las 5 tarjetas `-en` confirma las rutas.
3. **Audio real** (F2.1): `sha256` siguen `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
4. **Cargos del mantenedor:** asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`), migración de org (Enmienda 2 ADR 0003).

## 5. Cola S120 (propuesta)

No queda código de 3.4b, de interfaz, de SEO ni de imagen social sin terceros. Lo único posible es cosmético de verdad:
1. `sitemap.xml` con las 10 páginas y sus alternates `hreflang` (hoy no existe sitemap en el repo; Google lo descubre por enlaces, pero el sitemap es la vía canónica) — opcional.
2. Nada más — la serie de interfaz permanece cerrada.

## 6. Marcador final

**La centésima decimonovena sesión le da casa a las tarjetas `-en` que faltaban.** Cuatro páginas estáticas en inglés, una por micro, junto a su `index.html` (la frontera del micro ni se toca: sin `<base>`, sin `../`), con `RFC_SHELL_FORCE_LANG = 'en'` y las cuatro tarjetas de S117 cableadas por fin; el shell inglés enlaza a ellas con `RFC_SHELL_EN_LINKS`; `hreflang` recíproco en los 9 pares de página. De paso, el hueco de los chips del timer de meditation (quedaban en español al cambiar de idioma) quedó curado con dos claves i18n. La frontera de `validate-micro.sh` se afinó para permitir solo la URL canónica del propio micro — y se falsó a mano dos veces. Lighthouse 100/100/100/100 en los cuatro `index-en.html`, 100/100/93/100 en `en/`. Todo instrumento en verde. Lo que falta es consola del mantenedor.

---

*Nota de origen: la sesión ciento diecinueve ejecutó «procede en orden» sobre la cola S119: páginas `en/` por micro, cableado de las tarjetas `-en`, `hreflang` recíproco y curación real de los chips del timer de meditation.*
