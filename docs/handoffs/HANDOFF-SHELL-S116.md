# HANDOFF-SHELL-S116.md — Serie S116: una tarjeta social por micro — `og-image-{worship,preaching,meditation,study}.png` 1200×630, `og:image`/`og:image:alt` propios, `og:locale:alternate` y el `curl -I` en el paso 3 del deploy

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20
**Versión:** 1.0 — decreto «procede» tras S115 (f640014). Se ejecutan los tres ítems de la cola S116: tarjeta social por micro, `og:locale:alternate`, y la comprobación de la ruta de la og-image en el paso 3 del deploy.

## 0. Stage 0

- HEAD == origin/main == `f640014` (cierre S115). Árbol limpio.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.

## 1. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `docs/brand-assets/og-image-{worship,preaching,meditation,study}.png` | 4 tarjetas nuevas 1200×630 (42.5–48.4 KB), mismo molde que la del shell (S114) con el acento y el fondo de la paleta de cada espacio: worship `#ff6a2b`/`#12100f`, preaching `#c9a227`/`#14130f`, meditation `#7fb8c9`/`#0d1114`, study `#8b7fd4`/`#101218`. Generadas con Chrome headless desde HTML. |
| 2 | `.gitignore` | 4 negaciones nuevas tras `*.png` (`og-image-{worship,preaching,meditation,study}.png`); comentario de la excepción actualizado («5 imágenes de ~44–52 KB»). |
| 3 | 4 `micros/*/index.html` | `og:image` → su propia tarjeta; `og:image:alt` → texto propio del micro. |
| 4 | 5 `index.html` | `og:locale:alternate` en_US (la UI habla es/en). |
| 5 | `docs/DEPLOYMENT.md` 1.2.0 | Paso 3 del deploy de código con el `curl -I` de la tarjeta (200 `image/png`); §5.1 con la tabla de las 5 URLs y nota de las excepciones de `.gitignore`. |
| 6 | `docs/BRAND.md` 1.3.0 | Las 5 tarjetas documentadas. |
| 7 | `ROADMAP.md` 1.8.0 | Cambios vs 1.7.0. |
| 8 | `CHANGELOG.md` | Entrada S116. |

## 2. Verificaciones

- **Assets:** los 5 PNG son PNG válidos 1200×630 — `og-image.png` 51.754 B (shell) · worship 47.446 B · preaching 42.573 B · meditation 48.353 B · study 44.267 B. Tarjeta de worship revisada a ojo: kicker, título con «100% IA» en el acento, tagline y badge.
- **Lighthouse 12.8.2 en Chrome headless, sin regresión** (performance / accessibility / best-practices / seo):
  - shell: 100 · 100 · 93 · 100
  - worship: 100 · 100 · 100 · 100
  - preaching: 100 · 100 · 100 · 100
  - meditation: 99 · 100 · 100 · 100
  - study: 100 · 100 · 100 · 100
  - El 93 de best-practices del shell son los 4 `health.json` NXDOMAIN (bucket R2 inexistente, F1.2) — no es código; el 99 de meditation es varianza de FCP en la corrida (antes 100).
- **Instrumentos, todos RC=0:** eslint · stylelint (5 CSS) · depcruise · shell 7/7 · worship 11/11 · preaching 12/12 · meditation 13/13 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-micro · audit-catalog · runner 43/43 · batería 35/35 · M1–M9 9/9.

## 3. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Bucket R2 + CORS** (F1.2): `content.ritmofuegocelestialai.com` sigue NXDOMAIN.
2. **DNS / Pages** (checklist §4): cuando el dominio apunte, el `curl -I` sobre las 5 tarjetas confirma la ruta; `og:url`, `og:image` y `og:image:alt` ya están escritos.
3. **Audio real** (F2.1): `sha256` siguen `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
4. **Cargos del mantenedor:** asesoría legal zh/hi, namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`), migración de org (Enmienda 2 ADR 0003).

## 4. Cola S117 (propuesta)

No queda código de 3.4b, de interfaz ni de SEO. Lo que se puede hacer sin terceros es cosmético:
1. `og:image` en inglés (tarjetas `-en` para el locale en_US) — hoy las tarjetas son en español.
2. Reescribir el `og:title` en inglés cuando el locale es en_US no es posible estáticamente: se queda como está.
3. Cerrar la serie y esperar consola del mantenedor.

## 5. Marcador final

**La centésima decimosexta sesión le da cara a cada micro.** Ya no comparten tarjeta: worship se anuncia en naranja fuego, preaching en oro, meditation en hielo, study en índigo — cada `index.html` declara la suya en `og:image` y la describe en `og:image:alt`. El `og:locale:alternate` en_US reconoce que la UI habla dos idiomas. El paso 3 del deploy comprueba con `curl -I` que la tarjeta responde. Lighthouse sin un punto de regresión (meditation 99 es varianza de FCP). Todo instrumento en verde.

---

*Nota de origen: la sesión ciento dieciséis ejecutó «procede» sobre la cola S116. Los tres ítems de código caen; el resto de la cola es consola del mantenedor.*
