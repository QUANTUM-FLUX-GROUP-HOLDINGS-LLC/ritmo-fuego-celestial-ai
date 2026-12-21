# HANDOFF-SHELL-S124.md — Serie S124: Content-Security-Policy en `<meta>` en las 11 páginas — la lista cerrada de orígenes de `SECURITY.md` §3.5 deja de ser promesa, con juez nuevo `validate-csp.py` en CI

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-21
**Versión:** 1.0 — decreto «procede en orden» tras el cierre S123 (1f57d5b). La cola de código estaba vacía; el decreto abrió obra nueva del mismo molde que S123: la promesa de `SECURITY.md` §3.5 y `VISION.md` §9.3 (CSP con lista cerrada de orígenes), marcada `[x]` en `ROADMAP.md` F0.3, no tenía ningún artefacto en disco. `grep -rl "Content-Security-Policy"` sobre HTML/YAML/JSON/JS → **0 archivos**; `http-equiv` → 0. Acta de cierre.

## 0. Stage 0

- `git fetch origin && git rev-parse --short HEAD origin/main` → **`1f57d5b` / `1f57d5b`**, árbol limpio. CI de `1f57d5b`: `ci-global` 50725741823 success · `security` 50725741945 success · `pages build and deployment` 50725740216 success.
- Decretos S106 vigentes: sin farol, sin reprise, cadencia baja.

## 1. Decisiones (lo que el contrato impuso)

- **El hueco era real y medible:** `SECURITY.md` §3.5 y `VISION.md` §9.3 prometen «CSP con lista cerrada de orígenes (repo, content store R2, CDN i18n)»; `ROADMAP.md` F0.3 la marca `[x]`; en disco, 0 `Content-Security-Policy`.
- **GitHub Pages no permite cabeceras HTTP propias** → el único artefacto posible es `<meta http-equiv="Content-Security-Policy">` en cada página, **justo tras `viewport`** y antes del primer `stylesheet`/`<script>` (un `<meta>` solo gobierna lo que va después; el documento lo sabe y el juez lo exige).
- **Lista cerrada, sin escape hatch:** `default-src 'none'`; `script-src 'self'` + el sha256 del `<script>` inline de la página (1 en las 5 páginas `-en`: `window.RFC_SHELL_FORCE_LANG = 'en'`); `style-src 'self'` + el sha256 del `<style>` de `404.html`; `img-src 'self' data:` (favicon data-URI); `font-src 'self'` (pila de sistema, sin webfonts); `connect-src` y `media-src` = `'self'` + `https://content.ritmofuegocelestialai.com` (health, catálogos y audio); `base-uri 'self'`; `form-action 'none'`; `object-src 'none'`. Sin `'unsafe-inline'`, sin `'unsafe-eval'`, sin comodines.
- **`frame-ancestors` no se declara:** en `<meta>` se ignora; declararlo sería una promesa muerta. Lo dice `SECURITY.md` §3.5 (haría falta cabecera: proxy/R2, gated).
- **El CDN de i18n (Locize) no entra todavía:** no existe (F4.1); hoy `i18n/` se sirve desde el propio sitio. `SECURITY.md` §3.5 lo anota como «entrará cuando exista».
- **Los hashes son derivados, no tecleados:** se calculan del propio HTML de cada página; si alguien edita un `<script>` o `<style>` inline, la CSP de esa página cambia con él y el CI lo exige (dice el hash que falta).
- **El juez es falsable.** `validate-csp.py` en `ci-global`, step tras `validate-jsonld`: exactamente un meta por página y dentro de `<head>`; sin `'unsafe-inline'`/`'unsafe-eval'`/comodines; directivas fijas; `script-src`/`style-src` con EXACTAMENTE los sha256 del HTML (ni de sobra ni de falta); `connect-src`/`media-src` = `'self'` + `content_store_base` de `config.json`; ningún origen fuera de la lista cerrada.
- **Cero cambios en JS/CSS.** Chrome headless (CDP) contra las páginas servidas en local: **0 violaciones de CSP** en las 7 páginas sondeadas; los micros renderizan catálogo real bajo la política; las páginas `-en` arrancan en `lang="en"` (prueba de que el script inline ejecuta con su hash).

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | CSP en las 11 páginas | `<meta http-equiv="Content-Security-Policy">` tras `viewport`, antes de `stylesheet`/`<script>`; lista cerrada con hashes derivados del HTML (2 en las `-en` + 404; 9 sin hashes). |
| 2 | `shared/tooling/scripts/validate-csp.py` | Juez nuevo: 1 meta por página y en `<head>`; sin escape hatch ni comodines; directivas fijas; hashes = exactamente los bloques inline del HTML; `connect-src`/`media-src` = `'self'` + content store; ningún origen fuera de la lista; `frame-ancestors` prohibido en meta. |
| 3 | `.github/workflows/ci-global.yml` | Step nuevo `validate-csp` tras `validate-jsonld`. |
| 4 | `docs/DEPLOYMENT.md` 1.11.0 | §5.2: bloque «S124 — Content-Security-Policy en `<meta>`, con juez propio en CI». |
| 5 | `ROADMAP.md` 1.17.0 | Cambios vs 1.16.0 (cierre S124). |
| 6 | `REPO-MAP.md` 1.14.0 | Entrada `validate-csp.py`. |
| 7 | `SECURITY.md` 1.1.2 | §3.5: el artefacto (CSP en meta, lista cerrada, `frame-ancestors` no en meta, juez en CI); CDN i18n «cuando exista». |
| 8 | `CHANGELOG.md` | Entrada S124 arriba. |
| 9 | `docs/handoffs/HANDOFF-SHELL-S124.md` (esta acta) | v1.0, cierre de la serie. |

## 3. Verificaciones (medidas en esta sesión)

- `validate-csp.py` → `validate-csp: OK (11 páginas con CSP en meta, hashes derivados del HTML, lista cerrada)`, RC=0. Falsable: sin meta en `index.html` → `FAIL: index.html declara 0 <meta http-equiv="Content-Security-Policy"> (debe ser 1)`, RC=1; hash manipulado en `en/index.html` → `FAIL: en/index.html CSP script-src hashes [...] != inline script del HTML [...]`, RC=1; `'unsafe-inline'` en `404.html` → 3 FAIL, RC=1; restaurado → OK.
- Chrome headless (CDP), páginas servidas en local por HTTP (`/`, `/en/`, `404.html`, `ritmo-worship` es/en, `ritmo-study` es/en): **0 violaciones de CSP**; `lang="en"` en las `-en`; los micros renderizan («Álbumes | Fuego Vol. 1 | 4 tracks…», «Series | Romanos — serie expositiva | 23 studies…») con el botón de export presente.
- Resto de instrumentos, todos RC=0: validate-jsonld (10 páginas, 404 sin JSON-LD) · validate-sitemap (10 URLs, canonical ×10, 404 noindex) · validate-micro OK · audit-catalog OK · validate-contracts OK (10 archivos) · smokes 8/8 · 11/11 · 12/12 · 14/14 · 14/14 · export 64/64 · runner 43/43 · batería OK · lint (eslint+stylelint+depcruise: `no dependency violations found (30 modules, 10 dependencies cruised)`).
- Commit de obra + cierre, push y `git rev-parse --short HEAD origin/main` iguales; CI de la serie verde.

## 4. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Alta en Google Search Console / Bing** — propiedad `https://ritmofuegocelestialai.com/`, verificar y enviar `https://ritmofuegocelestialai.com/sitemap.xml`.
2. **Bucket R2 + CORS** (F1.2) — `content.ritmofuegocelestialai.com` sigue NXDOMAIN; sin credenciales válidas de Cloudflare en el entorno. Los 4 micros siguen `built` y el shell muestra «mantenimiento».
3. **Cabeceras reales** (opcional, post-F1.2): `frame-ancestors` y HSTS/Nosniff exigen cabecera HTTP — con R2 o un proxy delante. En `<meta>` no se puede.
4. Resto de la lista: audio real (F2.1), monitor externo (F1.6), secrets del repo pipeline (`PUBLIC_REPO_TOKEN`), asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry, migración de org (Enmienda 2 ADR 0003).

## 5. Cola S125 (propuesta)

Nada de código: la seguridad del documento está cerrada (CSP en las 11 páginas con juez falsable). Queda consola del mantenedor (Search Console/Bing, R2+CORS) o un decreto nuevo. Candidato si el decreto vuelve: `README.txt` por descarga (COMPLIANCE §3.2/VISION §9.4 lo promete y el export sí lo toca) — pero es código de export y huele a F2.1, no a S125.

## 6. Marcador final

**La ciento vigésima cuarta sesión convierte otra promesa del papel en artefacto:** `SECURITY.md` §3.5 y `VISION.md` §9.3 decían «CSP con lista cerrada de orígenes» y no había ni una cabecera ni un `<meta>` en el sitio. Ahora cada una de las 11 páginas declara su `<meta http-equiv="Content-Security-Policy">` justo tras `viewport`: `default-src 'none'`, `script-src 'self'` + sha256 de su bloque inline, `style-src 'self'` + sha256 del `<style>` del 404, `img-src 'self' data:`, `connect-src`/`media-src` = `'self'` + el content store, `base-uri 'self'`, `form-action 'none'`, `object-src 'none'`; sin `'unsafe-inline'` ni comodines; `frame-ancestors` no se declara porque en `<meta>` se ignora (honesto a propósito). Un juez nuevo, `validate-csp.py`, lo exige en CI con los hashes derivados del propio HTML y se probó falsable en tres direcciones. Chrome headless: 0 violaciones de CSP; los micros renderizan bajo la política; todo instrumento en verde; push cuadrado.

Cadena citada para S124: cierre S123 `1f57d5b` → cierre S124 = este commit, cuyo hash verificará S125 contra origin/main en su primer comando.

---

## 7. Verificación en vivo (tras el deploy de Pages)

Medido con `curl` contra `https://ritmofuegocelestialai.com` tras el `pages build and deployment` de `30e12aa` (run 50733066603, success):

- `GET /` → 200, 1 `<meta http-equiv="Content-Security-Policy">` (`default-src 'none'`; `script-src 'self'`; `style-src 'self'`; `img-src 'self' data:`; `connect-src`/`media-src` = `'self'` + `https://content.ritmofuegocelestialai.com`; `base-uri 'self'`; `form-action 'none'`; `object-src 'none'`).
- `GET /en/` → 200, 1 meta, `script-src 'self' 'sha256-pONOPpWn761mlOSWdsi7KqHFDq4uClRKprOnSJXRHyk='` (el script inline de la página, con su hash).
- `GET /micros/ritmo-worship/` → 200, 1 meta; `GET /micros/ritmo-study/index-en.html` → 200, 1 meta (script-src con hash).
- `GET /no-existe-xyz` → 404 con `404.html`, 1 meta, `style-src 'self' 'sha256-C/XN3tM+h0cdAHSEiIHw1SJhGy//176Ow2AhiK/DDwg='` (el `<style>` inline del 404).

CI de `30e12aa`: `ci-global` success (50733068318) · `security` success (50733068282) · `pages build and deployment` success (50733066603). `git rev-parse --short HEAD origin/main` → `30e12aa` / `30e12aa`, árbol limpio.
