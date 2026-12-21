# HANDOFF-SHELL-S118.md — Serie S118: página estática en inglés del shell (`en/index.html`) — la tarjeta `og-image-en.png` queda cableada, `hreflang` recíproco y `<base href="/">` para que el engine resuelva desde la raíz

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20
**Versión:** 1.0 — decreto «procede» tras S117 (ad600ea). Se ejecuta la única pieza de la cola S118: la página estática `en/` del shell para que las tarjetas `-en` tengan dónde vivir.

## 0. Stage 0

- HEAD == origin/main == `ad600ea` (cierre S117). Árbol limpio.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.

## 1. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `en/index.html` (nuevo) | Página estática en inglés del shell: mismo marcado que la raíz con los textos en inglés (`lang="en"`, title/description, tagline, badge «100% AI content», footer), `<base href="/">` (el engine usa rutas relativas — `config.json`, `index.json`, `i18n/` y los enlaces a micros resuelven igual que desde la raíz) y `window.RFC_SHELL_FORCE_LANG = 'en'` para el arranque en inglés. El toggle ES/EN sigue operativo. |
| 2 | Open Graph de `en/index.html` | `og:image` → `og-image-en.png` (S117, por fin cableada), `og:locale` en_US, `og:locale:alternate` es_ES, `og:url` …/en/, `og:image:alt` en inglés, `twitter:card`. |
| 3 | `index.html` + `en/index.html` | `link rel="alternate" hreflang` recíproco: `es` → raíz, `en` → /en/, `x-default` → raíz. |
| 4 | `docs/DEPLOYMENT.md` 1.4.0 | §5.1 reescrito: versión en inglés (S117–S118), `<base>`, `hreflang`, las `-en` de los micros siguen sin cablear, `curl -I /en/` en el deploy. |
| 5 | `docs/BRAND.md` 1.5.0 | `og-image-en.png` cableada a `en/index.html`; las 4 `-en` de micros siguen sin cablear. |
| 6 | `ROADMAP.md` 1.10.0 | Cambios vs 1.9.0. |
| 7 | `REPO-MAP.md` 1.8.0 | Línea de `en/index.html`. |
| 8 | `CHANGELOG.md` | Entrada S118. |

## 2. Verificaciones

- **Medido en Chrome headless (CDP, 412 px):** `en/index.html` arranca en inglés — `documentElement.lang = "en"`, tagline «100% AI-generated Christian content, in 30 languages», badge «100% AI content», mensaje de mantenimiento en inglés, toggle con EN activo y ES presente.
- **Enlaces a micros:** con health stubbeado a `ok`, los 4 `<a>` salen como `micros/ritmo-worship/` … `micros/ritmo-study/` (resuelven desde la raíz vía `<base>`) y los nombres Worship/Preaching/Meditation/Study.
- **Responsive:** 320/375/768 → `scrollWidth == innerWidth` en los tres.
- **Lighthouse 12.8.2 en Chrome headless:** `en/index.html` → performance 100 · accessibility 100 · best-practices 93 · seo 100 (el 93 son los `health.json` NXDOMAIN, bucket R2 inexistente F1.2 — no es código; idéntico al shell raíz).
- **Instrumentos, todos RC=0:** eslint · stylelint (5 CSS) · depcruise · shell 7/7 · worship 11/11 · preaching 12/12 · meditation 13/13 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-micro · audit-catalog · runner 43/43 · batería 35/35 · M1–M9 9/9.

## 3. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Bucket R2 + CORS** (F1.2): `content.ritmofuegocelestialai.com` sigue NXDOMAIN.
2. **DNS / Pages** (checklist §4): cuando el dominio apunte, `curl -I` sobre `/en/` y las 5 tarjetas confirma las rutas.
3. **Audio real** (F2.1): `sha256` siguen `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
4. **Cargos del mantenedor:** asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`), migración de org (Enmienda 2 ADR 0003).

## 4. Cola S119 (propuesta)

No queda código de 3.4b, de interfaz, de SEO ni de imagen social sin terceros. Lo único posible es cosmético:
1. Páginas `en/` por micro (hoy solo el shell tiene versión estática en inglés; los micros son página única con toggle en JS).
2. Nada más — la serie de interfaz se declara cerrada.

## 5. Marcador final

**La centésima decimoctava sesión le da casa a la tarjeta inglesa.** `en/index.html` replica el shell con los textos en inglés, resuelve desde la raíz con `<base>`, arranca en `en` y declara la `og-image-en.png` que S117 dejó sin cablear; `hreflang` recíproco en ambas páginas para que el buscador sepa que son la misma casa en dos idiomas. Lighthouse 100/100/93/100, responsive 320/375/768 sin overflow. Todo instrumento en verde. La serie de interfaz queda cerrada con 3.4b al 100 %; lo que falta es consola del mantenedor.

---

*Nota de origen: la sesión ciento dieciocho ejecutó «procede» sobre la cola S118. La página `en/` cae; lo que queda es consola del mantenedor y, como opcional cosmético, páginas `en/` por micro.*
