# HANDOFF-SHELL-S122.md — Serie S122: SEO técnico II — `rel="canonical"` autorreferente en las 10 páginas + `404.html` propio, con dos jueces nuevos en `validate-sitemap.py`

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-21
**Versión:** 1.0 — decreto «procede» tras el esqueleto S122 (01643f2). La cola de código seguía vacía; el decreto abrió obra nueva de SEO técnico: canonical en las 10 páginas y página 404 propia, con el juez `validate-sitemap.py` crecido y falsable. Acta de cierre; el esqueleto de apertura (`HANDOFF-ESQUELETO-S122.md`) queda como registro de proceso y no se sobreescribe.

## 0. Stage 0

- `git fetch origin && git rev-parse --short HEAD` → **`01643f2`**, `origin/main` → **`01643f2`**, árbol limpio, 0 commits por delante. CI de `01643f2`: `ci-global` success · `security` success · `pages build and deployment` success (runs 50717119485 / 50717119582 / 50717117624).
- Decretos S106 vigentes: sin farol, sin reprise, cadencia baja. Sin trabajo fabricado: la obra es el cargo SEO que el mantenedor decretó al decir «procede».

## 1. Decisiones (lo que el contrato impuso)

- **Canonical autorreferente, no canónico cruzado.** Cada página declara su propia URL definitiva (idéntica a su `<loc>` del sitemap y a su `og:url`); la variante con `index.html` (que Pages también sirve 200) queda consolidada en la URL del directorio. `en/index.html` es canónica de `/en/`; los `index-en.html` de micros son su propia canónica (son la versión inglesa, no duplicados).
- **`404.html` no se indexa ni se anuncia.** `noindex`, sin `hreflang`, sin `canonical` y fuera de `sitemap.xml`: el 404 no entra al sitemap ni a la jerarquía hreflang. Con enlaces a `/` y `/en/`, paleta del shell y `:focus-visible`. Antes Pages servía el 404 genérico de GitHub.
- **El juez es falsable y lo dice.** Dos comprobaciones nuevas en `validate-sitemap.py`: (6) canonical único e igual a la URL canónica y a `og:url`; (7) `404.html` existe, `noindex`, sin hreflang ni canonical, fuera del sitemap. Ambas probadas en negativo (quitar canonical → FAIL; quitar noindex → FAIL) y restauradas → OK.
- **Cero cambios en HTML de secciones, JS o CSS del sitio** más allá de las líneas de canonical y el archivo nuevo `404.html`. Lighthouse `/` 100/100/93/100 (el 93 son los health NXDOMAIN, F1.2).

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | Canonical en las 10 páginas | `<link rel="canonical" href="…">` tras la línea `hreflang="x-default"` en `index.html`, `en/index.html`, 4 `micros/ritmo-*/index.html`, 4 `micros/ritmo-*/index-en.html`; URL = `og:url` = `<loc>` del sitemap. |
| 2 | `404.html` | Archivo nuevo en la raíz: `noindex`, descripción, favicon data-URI, paleta del shell, `h1` con acento, enlaces a `/` y `/en/`, `:focus-visible`, `prefers-reduced-motion`. 2.742 bytes. |
| 3 | `shared/tooling/scripts/validate-sitemap.py` | Dos comprobaciones nuevas (canonical único/correcto; `404.html` noindex, sin hreflang/canonical, fuera del sitemap); helpers `canonical_of` / `og_url_of`; salida `OK (10 URLs, 10 páginas con hreflang, canonical ×10, 404.html noindex)`. |
| 4 | `docs/DEPLOYMENT.md` 1.9.0 | §5.2 con «S122 — canonical autorreferente y 404.html». |
| 5 | `ROADMAP.md` 1.15.0 | Cambios vs 1.14.0 (cierre S122). |
| 6 | `REPO-MAP.md` 1.12.0 | Línea `404.html` en el árbol; nota del canonical. |
| 7 | `CHANGELOG.md` | Entrada S122 arriba. |
| 8 | `HANDOFF-SHELL-S122.md` (esta acta) | v1.0, cierre de la serie. |

## 3. Verificaciones (medidas en esta sesión)

- `validate-sitemap.py` → `validate-sitemap: OK (10 URLs, 10 páginas con hreflang, canonical ×10, 404.html noindex)`, RC=0. Falsable: sin canonical en `index.html` → `FAIL: index.html declara 0 <link rel="canonical"> (debe ser 1)`, RC=1; sin `noindex` en `404.html` → `FAIL: 404.html no lleva meta robots noindex`, RC=1.
- Resto de instrumentos, todos RC=0: smoke-shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64 · validate-micro OK · audit-catalog OK · validate-contracts OK (10 archivos) · runner 43/43 · batería OK · lint (eslint+stylelint+depcruise: `no dependency violations found (30 modules, 10 dependencies cruised)`).
- Lighthouse 12.8.2 sobre `https://ritmofuegocelestialai.com/`: performance 100 · accessibility 100 · best-practices 93 · seo 100 (el 93 son los health `content.*` NXDOMAIN, F1.2). `is-crawlable`, `robots-txt`, `document-title`, `meta-description`, `hreflang` = 1.
- Preliminar: comprobación de que las 10 páginas tienen `og:url` igual a su URL canónica (el juez lo exige en CI).
- Commit de obra + cierre, push y `git rev-parse --short HEAD origin/main` iguales.

## 4. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Alta en Google Search Console / Bing** — propiedad `https://ritmofuegocelestialai.com/`, verificar y enviar `https://ritmofuegocelestialai.com/sitemap.xml`.
2. **Bucket R2 + CORS** (F1.2) — `content.ritmofuegocelestialai.com` sigue NXDOMAIN; sin credenciales válidas de Cloudflare en el entorno. Los 4 micros siguen `built` y el shell muestra «mantenimiento».
3. **Audio real** (F2.1), monitor externo (F1.6), secrets del repo pipeline (`PUBLIC_REPO_TOKEN`), asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry, migración de org (Enmienda 2 ADR 0003).

## 5. Cola S123 (propuesta)

Nada de código: la obra SEO técnico está cerrada con sitemap + robots + canonical + 404. Queda consola del mantenedor (Search Console/Bing, R2+CORS) o un decreto nuevo. Si el mantenedor mueve la consola, la próxima sesión puede ser de verificación (curl de las rutas tras el alta) o de código nuevo que él decida.

## 6. Marcador final

**La ciento vigésima segunda sesión barrió el último rincón del SEO técnico que no dependía de la consola:** las 10 páginas declaran su canonical autorreferente (la variante `index.html` queda consolidada en la URL del directorio), la raíz gana un `404.html` propio en la paleta del shell y enlaces de vuelta, y el juez `validate-sitemap.py` suma dos comprobaciones falsables probadas en negativo. Cero cambios en JS/CSS; Lighthouse `/` 100/100/93/100; todo instrumento en verde; CI verde; push cuadrado. Lo que queda es la mano del mantenedor: Search Console/Bing y el bucket R2 que despertará a los micros.

Cadena citada para S122: cierre S121 `45e5ad3` → esqueleto S122 `01643f2` → obra S122 `a99f01d` → **cierre S122 = este commit**, cuyo hash verificará S123 contra origin/main en su primer comando.

---

## 7. Verificación en vivo (tras el deploy de Pages, 03:47 UTC)

Medido con `curl` contra `https://ritmofuegocelestialai.com` tras el `pages build and deployment` de `a99f01d` (run 50723424602, success):

- `GET /` → `<link rel="canonical" href="https://ritmofuegocelestialai.com/">`.
- `GET /en/` → `<link rel="canonical" href="https://ritmofuegocelestialai.com/en/">`.
- `GET /micros/ritmo-study/index-en.html` → `<link rel="canonical" href="https://ritmofuegocelestialai.com/micros/ritmo-study/index-en.html">`.
- `GET /no-existe-xyz` → **404** con el HTML propio (`Página no encontrada`), `name="robots" content="noindex"`. Antes: el 404 genérico de GitHub Pages.
- `GET /404.html` → 200 `text/html; charset=utf-8` (el archivo existe; la ruta inexistente responde 404 con su contenido).

CI de `a99f01d`: `ci-global` success (50723426383) · `security` success (50723426446) · `pages build and deployment` success (50723424602). `git rev-parse --short HEAD origin/main` → `a99f01d` / `a99f01d`, árbol limpio.
