# HANDOFF-SHELL-S115.md — Serie S115: la letra pequeña del deploy — `DEPLOYMENT.md` 1.1.0 §5.1 (ruta de la `og-image`, 4 health_url) y Open Graph completo en los 5 HTML

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20
**Versión:** 1.0 — decreto «procede» tras S114 (fd512d0). Se ejecutan los dos ítems de código de la cola S115: documentar la ruta de `og-image.png` en el dominio y completar las etiquetas sociales. Lo gated (R2+CORS, audio F2.1, cargos) sigue fuera: es consola del mantenedor.

## 0. Stage 0

- HEAD == origin/main == `fd512d0` (cierre S114). Árbol limpio.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.

## 1. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `docs/DEPLOYMENT.md` 1.1.0 | Sección nueva §5.1 «Assets de marca en el dominio»: la URL `https://ritmofuegocelestialai.com/docs/brand-assets/og-image.png` que declaran los 5 `og:image`; el PNG ya vive en el repo y Pages sirve la raíz → viva cuando el DNS apunte (checklist §4); nada que subir a R2; comprobación `curl -I` → 200 + `image/png`; fallback si Pages no sirve `/docs` (mover a `brand-assets/`). |
| 2 | `docs/DEPLOYMENT.md` §4 | Checklist F1: «shell + 3 health_url» → «shell + 4 health_url» (la cifra llevaba desfasada desde que nació study, S107/S111). |
| 3 | 5 `index.html` | Open Graph completo: `og:image:width` 1200, `og:image:height` 630, `og:image:alt`, `og:locale` es_ES, `og:site_name`. El resto viene de S114 y no se toca. |
| 4 | `ROADMAP.md` 1.7.0 | Cambios vs 1.6.0. |
| 5 | `CHANGELOG.md` | Entrada S115. |

## 2. Verificaciones

- **Lighthouse 12.8.2 en Chrome headless, sin regresión** (performance / accessibility / best-practices / seo):
  - shell: 100 · 100 · 93 · 100
  - worship: 100 · 100 · 100 · 100
  - preaching: 100 · 100 · 100 · 100
  - meditation: 100 · 100 · 100 · 100
  - study: 100 · 100 · 100 · 100
  - El 93 de best-practices del shell son los 4 `health.json` NXDOMAIN (bucket R2 inexistente, F1.2) — no es código.
- **Responsive / CLS:** 320/375/412/768 → `scrollWidth == innerWidth` 20/20; CLS ≤ 0.07 (medido de nuevo tras tocar los HTML).
- **Instrumentos, todos RC=0:** eslint · stylelint (5 CSS) · depcruise · shell 7/7 · worship 11/11 · preaching 12/12 · meditation 13/13 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-micro · audit-catalog · runner 43/43 · batería 35/35 · M1–M9 9/9.

## 3. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Bucket R2 + CORS** (F1.2): `content.ritmofuegocelestialai.com` sigue NXDOMAIN.
2. **DNS / Pages** (checklist §4): cuando el dominio apunte, `curl -I` sobre la `og-image` confirma la ruta; `og:url` y el `og:image` ya están escritos.
3. **Audio real** (F2.1): `sha256` siguen `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
4. **Cargos del mantenedor:** asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`), migración de org (Enmienda 2 ADR 0003).

## 4. Cola S116 (propuesta)

No queda código de 3.4b ni de la interfaz. Lo executable hoy sin terceros es cosmético y opcional:
1. `og:image` por micro (hoy los 5 comparten la tarjeta del shell).
2. `og:locale:alternate` en_US (la UI habla es/en).
3. `docs/DEPLOYMENT.md` §3: añadir la comprobación de la ruta de la og-image al paso 3 del deploy de código.

## 5. Marcador final

**La centésima decimoquinta sesión escribe la letra pequeña.** La `og-image` deja de ser un archivo huérfano: su URL está en los cinco `og:image` y su ruta, en `DEPLOYMENT.md` con el `curl -I` que la comprueba el día del primer deploy. El checklist de F1 vuelve a decir la verdad (4 health_url, no 3). Las tarjetas sociales llevan ancho, alto, alt, idioma y nombre del sitio: el enlace compartido ya no salta de maquetación. Lighthouse sin un punto de regresión. Todo instrumento en verde.

---

*Nota de origen: la sesión ciento quince ejecutó «procede» sobre la cola S115. Los dos ítems de código caen; el resto de la cola es consola del mantenedor y se anota sin tocarse.*
