# HANDOFF-SHELL-S120.md — Serie S120: SEO técnico — `sitemap.xml` (10 URLs con alternates `xhtml:link`) y `robots.txt`, con juez `validate-sitemap.py` en CI

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20
**Versión:** 1.0 — decreto «procede con la opcional» tras S119 (6c4ad57). Se ejecuta la única pieza de la cola S120: el sitemap que faltaba.

## 0. Stage 0

- HEAD == `6c4ad57` (cierre S119). Árbol limpio.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.
- No existía `sitemap.xml` ni `robots.txt` en el repo; los buscadores descubrían las 10 páginas solo por enlaces.

## 1. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `sitemap.xml` (nuevo, raíz) | 10 `<url>`: 5 páginas es + sus 5 versiones en inglés. Cada una con `<loc>` y los tres `<xhtml:link rel="alternate" hreflang>` (`es`, `en`, `x-default`) — copiados de los `<link rel="alternate">` de la propia página (derivado, no inventado). Namespace `sitemaps` + `xhtml`. |
| 2 | `robots.txt` (nuevo, raíz) | `User-agent: *` / `Allow: /` + `Sitemap: https://ritmofuegocelestialai.com/sitemap.xml`. |
| 3 | `shared/tooling/scripts/validate-sitemap.py` (nuevo) | Juez de bijección: XML válido; cada `<loc>` existe en disco; los alternates del sitemap coinciden EXACTAMENTE con los de la página; ninguna página con `hreflang` queda fuera; cada `<url>` publica es/en/x-default completos. |
| 4 | `.github/workflows/ci-global.yml` | Step nuevo tras `audit-catalog`: `validate-sitemap.py` (exit real). |
| 5 | `docs/DEPLOYMENT.md` 1.6.0 | Paso 3 del deploy: `curl -I` de `sitemap.xml` y `robots.txt`. §5.2 nueva: SEO técnico (sitemap, robots, juez, alta en Search Console/Bing). |
| 6 | `ROADMAP.md` 1.12.0 | Cambios vs 1.11.0; F3.5: `validate-sitemap.py` en CI `[x]`. |
| 7 | `REPO-MAP.md` 1.10.0 | Líneas de `sitemap.xml`, `robots.txt` y `scripts/validate-sitemap.py` (y `validate-contracts.py`, que faltaba en el mapa). |
| 8 | `CHANGELOG.md` | Entrada S120. |

## 2. Verificaciones

- **`validate-sitemap.py`: OK (10 URLs, 10 páginas con hreflang)** — RC=0.
- **Falsable:** quitar el bloque `<url>` de `micros/ritmo-study/index-en.html` del sitemap → `FAIL: página con hreflang fuera del sitemap` · RC=1. Restaurado → OK.
- **Validación XML:** `xml.etree.ElementTree.parse` sobre `sitemap.xml` → OK (10 `<url>`, 30 `<xhtml:link>`).
- **`robots.txt`:** apunta al sitemap; `git check-ignore` → no ignorado (sí se commitea).
- **Sin cambios en HTML ni JS** → Lighthouse idéntico a S119: 4 `index-en.html` 100/100/100/100; `en/index.html` 100/100/93/100.
- **Instrumentos, todos RC=0:** eslint · stylelint (5 CSS) · depcruise · shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-sitemap · validate-micro · audit-catalog · runner 43/43 · batería 35/35 · M1–M9 9/9.

## 3. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Bucket R2 + CORS** (F1.2): `content.ritmofuegocelestialai.com` sigue NXDOMAIN.
2. **DNS / Pages** (checklist §4): cuando el dominio apunte, `curl -I` sobre `/en/`, los 4 `index-en.html`, las 5 tarjetas `-en`, `sitemap.xml` y `robots.txt` confirma las rutas; alta en Search Console / Bing.
3. **Audio real** (F2.1): `sha256` siguen `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
4. **Cargos del mantenedor:** asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`), migración de org (Enmienda 2 ADR 0003).

## 4. Cola S121 (propuesta)

Nada. La cola de código está vacía: 3.4b cerrada, interfaz cerrada, SEO cerrado (metas, Open Graph, tarjetas, hreflang, sitemap, robots). Lo que falta es consola del mantenedor.

## 5. Marcador final

**La centésima vigésima sesión cierra la puerta que faltaba: el sitemap.** Diez URLs — cinco en español, cinco en inglés — con sus alternates `hreflang` copiados de las propias páginas, `robots.txt` apuntando a él y un juez en CI que se niega a que una página con `hreflang` quede fuera. Sin cambios en HTML ni JS; Lighthouse intacto; todo instrumento en verde. La serie de interfaz permanece cerrada y la cola queda vacía hasta que el mantenedor mueva la consola.

---

*Nota de origen: la sesión ciento veinte ejecutó «procede con la opcional» sobre la cola S120: sitemap.xml + robots.txt + validate-sitemap.py.*
