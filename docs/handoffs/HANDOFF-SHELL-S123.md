# HANDOFF-SHELL-S123.md — Serie S123: JSON-LD (schema.org) en las 10 páginas — etiquetado machine-readable del Art. 50 (EU AI Act) con juez nuevo `validate-jsonld.py` en CI

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-21
**Versión:** 1.0 — decreto «procede en orden» tras el cierre S122 (b4e1513). La cola de código estaba vacía; el decreto abrió obra nueva: la promesa de `SECURITY.md` §4.3 y `COMPLIANCE.md` §1.2 (etiquetado machine-readable, JSON-LD) no tenía ningún artefacto en disco. 0 `application/ld+json` en las 10 páginas → 10. Acta de cierre.

## 0. Stage 0

- `git fetch origin && git rev-parse --short HEAD origin/main` → **`b4e1513` / `b4e1513`**, árbol limpio, 0 por delante. CI de `b4e1513`: `ci-global` 50723931129 success · `security` 50723931122 success · `pages build and deployment` 50723929560 success.
- Decretos S106 vigentes: sin farol, sin reprise, cadencia baja.

## 1. Decisiones (lo que el contrato impuso)

- **El hueco era real y medible:** `grep -c 'application/ld+json'` sobre las 10 páginas → 0 en todas. `SECURITY.md` §4.3 promete «etiquetado de contenido sintético, machine-readable (JSON-LD)» y `COMPLIANCE.md` §1.2 lo repite; no existía el artefacto.
- **Un solo bloque por página, derivado del HTML.** `WebSite` en el shell (`/`, `/en/`) y `CollectionPage` en los 4 micros (es y en). El JSON-LD se genera desde la propia página: `url` = su `canonical` (S122), `name` = `<title>`, `description` = `<meta name="description">`, `inLanguage` = `<html lang>`, `publisher` = `Organization` «Ritmo Fuego Celestial AI LLC», `license` CC BY-NC-ND 4.0, `isFamilyFriendly: true`, `creativeWorkStatus: "Published"`. Nada hardcodeado a mano que pueda divergir del HTML.
- **`404.html` no lleva JSON-LD** (no se indexa; el juez lo exige).
- **El juez es falsable.** `validate-jsonld.py` en `ci-global`, step tras `validate-sitemap`: exactamente una etiqueta por página, JSON válido con `@context` schema.org y `@type`, y los campos contra el HTML. Probado en negativo: sin bloque → FAIL (RC=1); `inLanguage` cambiado → FAIL (RC=1); restaurado → OK.
- **Cero cambios en JS/CSS.** Lighthouse `/` 100/100/93/100 (el 93 son los health NXDOMAIN, F1.2).

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | JSON-LD en las 10 páginas | `<script type="application/ld+json">` tras el bloque OG y antes de `styles.css`: `WebSite` (shell es/en) y `CollectionPage` (4 micros × es/en); 8 campos cada uno. |
| 2 | `shared/tooling/scripts/validate-jsonld.py` | Juez nuevo: 1 etiqueta por página, JSON válido, `@context` schema.org, `@type`, `url`=canonical, `name`=title, `description`=meta, `inLanguage`=lang, `publisher` Organization, `license` CC BY-NC-ND 4.0, `isFamilyFriendly` bool, `creativeWorkStatus` no vacío; 404 sin JSON-LD. |
| 3 | `.github/workflows/ci-global.yml` | Step nuevo `validate-jsonld` tras `validate-sitemap`. |
| 4 | `docs/DEPLOYMENT.md` 1.10.0 | §5.2: «S123 — JSON-LD … con juez propio en CI». |
| 5 | `ROADMAP.md` 1.16.0 | Cambios vs 1.15.0 (cierre S123). |
| 6 | `REPO-MAP.md` 1.13.0 | Entrada `validate-jsonld.py`; nota del juez de sitemap ampliada. |
| 7 | `CHANGELOG.md` | Entrada S123 arriba. |
| 8 | `HANDOFF-SHELL-S123.md` (esta acta) | v1.0, cierre de la serie. |

## 3. Verificaciones (medidas en esta sesión)

- `validate-jsonld.py` → `validate-jsonld: OK (10 páginas con JSON-LD, 404 sin JSON-LD)`, RC=0. Falsable: sin bloque en `index.html` → `FAIL: index.html declara 0 <script type="application/ld+json"> (debe ser 1)`, RC=1; `inLanguage` cambiado a `en` → `FAIL: index.html inLanguage ('en') != <html lang> ('es')`, RC=1.
- `validate-sitemap.py` → `validate-sitemap: OK (10 URLs, 10 páginas con hreflang, canonical ×10, 404.html noindex)`, RC=0.
- Resto de instrumentos, todos RC=0: smoke-shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64 · validate-micro OK · audit-catalog OK · validate-contracts OK (10 archivos) · runner 43/43 · batería OK · lint (eslint+stylelint+depcruise: `no dependency violations found (30 modules, 10 dependencies cruised)`).
- Lighthouse 12.8.2 sobre `https://ritmofuegocelestialai.com/`: performance 100 · accessibility 100 · best-practices 93 · seo 100 (el 93 son los health `content.*` NXDOMAIN, F1.2).
- Commit de obra + cierre, push y `git rev-parse --short HEAD origin/main` iguales; CI de la serie verde.

## 4. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Alta en Google Search Console / Bing** — propiedad `https://ritmofuegocelestialai.com/`, verificar y enviar `https://ritmofuegocelestialai.com/sitemap.xml`.
2. **Bucket R2 + CORS** (F1.2) — `content.ritmofuegocelestialai.com` sigue NXDOMAIN; sin credenciales válidas de Cloudflare en el entorno. Los 4 micros siguen `built` y el shell muestra «mantenimiento».
3. **Audio real** (F2.1), monitor externo (F1.6), secrets del repo pipeline (`PUBLIC_REPO_TOKEN`), asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry, migración de org (Enmienda 2 ADR 0003).

## 5. Cola S124 (propuesta)

Nada de código: el SEO técnico y la transparencia machine-readable están cerrados (sitemap, robots, canonical, 404.html, JSON-LD). Queda consola del mantenedor (Search Console/Bing, R2+CORS) o un decreto nuevo.

## 6. Marcador final

**La ciento vigésima tercera sesión convierte una promesa del papel en artefacto:** `SECURITY.md` §4.3 y `COMPLIANCE.md` §1.2 decían «etiquetado machine-readable (JSON-LD)» y no había ni una etiqueta en el sitio. Ahora cada una de las 10 páginas declara su bloque schema.org (`WebSite` el shell, `CollectionPage` los micros), derivado del propio HTML —canonical, title, description, lang—, con publisher, licencia CC BY-NC-ND 4.0 y `creativeWorkStatus: Published`; el 404 queda fuera. Un juez nuevo, `validate-jsonld.py`, lo exige en CI y se probó falsable en dos direcciones. Sin tocar JS/CSS; Lighthouse `/` 100/100/93/100; todo instrumento en verde; push cuadrado.

Cadena citada para S123: cierre S122 `b4e1513` → cierre S123 = este commit, cuyo hash verificará S124 contra origin/main en su primer comando.

---

## 7. Verificación en vivo (tras el deploy de Pages, 04:05 UTC)

Medido con `curl` contra `https://ritmofuegocelestialai.com` tras el `pages build and deployment` de `fa12bdb` (run 50725313674, success):

- `GET /` → JSON-LD `WebSite`, `url` = `https://ritmofuegocelestialai.com/`, `inLanguage: es`, `license` CC BY-NC-ND 4.0, `creativeWorkStatus: Published`.
- `GET /micros/ritmo-worship/` → JSON-LD `CollectionPage`, `url` = `https://ritmofuegocelestialai.com/micros/ritmo-worship/`, `inLanguage: es`, `license` CC BY-NC-ND 4.0, `creativeWorkStatus: Published`.
- `GET /micros/ritmo-study/index-en.html` → 1 bloque `application/ld+json`.
- `GET /no-existe-xyz` → 0 bloques `application/ld+json` (el 404 no se indexa).

CI de `fa12bdb`: `ci-global` success (50725315622) · `security` success (50725315515) · `pages build and deployment` success (50725313674). `git rev-parse --short HEAD origin/main` → `fa12bdb` / `fa12bdb`, árbol limpio.
