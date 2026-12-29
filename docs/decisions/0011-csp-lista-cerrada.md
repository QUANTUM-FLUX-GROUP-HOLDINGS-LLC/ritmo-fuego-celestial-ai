# ADR 0011 — Content-Security-Policy de lista cerrada

- **Estado:** Aceptado
- **Fecha:** 2026-12-21 (S124)
- **Decisores:** Mantenedor + Ritmo Fuego Celestial AI LLC
- **Impacto:** 11 páginas HTML (shell + micros + 404), workflow `ci-global` (`validate-csp.py`), DEPLOYMENT, SECURITY §3.5
- **Relacionado:** ADR 0009 (R2 en `connect-src`/`media-src`), ADR 0010 (GitHub Pages → meta), SECURITY §3.5, VISION §9.3

---

## 1. Contexto

`SECURITY.md` §3.5 declaraba "CSP con lista cerrada de orígenes permitidos"
como promesa. El sitio es estático en GitHub Pages (ADR 0010), que **no permite
cabeceras HTTP propias** → la única vía para entregar CSP es
`<meta http-equiv="Content-Security-Policy">`.

Los orígenes legítimos son:
- El propio repo (`'self'`).
- El content store R2 (`https://content.ritmofuegocelestialai.com`).
- CDN de i18n (si se activa en el futuro).
- Datos inline mínimos (imágenes `data:`).

## 2. Decisión

**CSP de lista cerrada** en `<meta http-equiv="Content-Security-Policy">` en
las **11 páginas** (`/`, `/en/`, 4 `/micros/ritmo-*/`, 4 `index-en.html`,
`404.html`), tras `viewport` y antes del primer `<script>`/`<link rel="stylesheet">`:

- `default-src 'none'`
- `script-src 'self'` + sha256 de cada bloque inline (1 por página en las `-en`)
- `style-src 'self'` + sha256 del `<style>` de `404.html`
- `img-src 'self' data:`
- `font-src 'self'`
- `connect-src` y `media-src` = `'self'` + `https://content.ritmofuegocelestialai.com`
- `base-uri 'self'`
- `form-action 'none'`
- `object-src 'none'`
- `frame-ancestors` **no se declara** (en `<meta>` se ignora; requeriría cabecera → proxy/R2)

Juez en CI: `shared/tooling/scripts/validate-csp.py` (en `ci-global`), que
comprueba que cada página tenga CSP en meta, con hashes derivados del propio HTML.

## 3. Consecuencias

**Positivas:**
- Lista cerrada = superficie de ataque mínima (XSS, exfiltración, iframes no autorizados).
- Verificable en CI: `validate-csp.py` falla si una página pierde la CSP o cambia un hash sin actualizar el meta.
- Coherente con la ausencia de webfonts externas (BRAND S112: pila de sistema).

**Negativas / costos aceptados:**
- `frame-ancestors` no se puede declarar en `<meta>`: la página podría ser embebida en un iframe (mitigación futura: cabecera vía proxy/R2 o no aplica).
- Editar un `<script>` o `<style>` inline cambia su hash → la CSP de esa página debe actualizarse; `validate-csp.py` lo detecta y dice el hash que falta.
- `style-src 'self'` + hash para 404: si se añade un `<style>` inline en otra página, hay que ampliar el hash.

## 4. Alternativas consideradas

| Opción | Por qué se descartó |
|---|---|
| Sin CSP | Reduce seguridad; `SECURITY.md` §3.5 la declara como promesa; el repo es público y debe dar ejemplo |
| CSP abierta (`default-src *`) | Anula el beneficio de seguridad; no aporta |
| Cabeceras HTTP propias | GitHub Pages no las permite; requeriría proxy/CDN adicional (fuera del MVP) |
| Nonce por request | Requiere server-side; el sitio es estático |
| `unsafe-inline` | Permitiría todo el inline sin hash; anula parte del beneficio; los hashes son derivables y verificables en CI |
| CSP solo en la shell (no en micros) | Inconsistente; los micros son la superficie principal |

## 5. Criterios de aceptación

- [x] 11 páginas con `<meta http-equiv="Content-Security-Policy">` (S124)
- [x] Lista cerrada: `default-src 'none'`, `script-src`/`style-src` con hashes, `connect-src`/`media-src` = R2
- [x] `validate-csp.py` en `ci-global` (falsable)
- [x] Chrome headless (CDP) contra páginas servidas en local: 0 violaciones CSP
- [x] `SECURITY.md` §3.5 pasa de promesa a artefacto
- [x] `DEPLOYMENT.md` y `REPO-MAP.md` actualizados
