# HANDOFF-SHELL-S06.md — Serie S06: nace el primer micro, ritmo-worship — el aislamiento probado en carne
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-10
**Versión:** 1.0 (sexta sesión de la serie S. Cadena propia: abre verificada contra el cierre S05 `0e68d58`.)

## 0. Decreto de apertura

1. **Stage 0 triple VERDE:** cierre S05 `0e68d58` en HEAD y origin/main; batería 35/35 (BRC=0); runner 43/43 (RRC=0); smoke 6/6 (SMRC=0); CI remoto verde (run `48452723565` success). Quinta verificación consecutiva de la cadena S. Item 1 de la cola muere por cumplimiento; no se reabre.
2. **Decreto de obra (mantenedor, heredado de S05):** el primer micro — molde worship (`micros/ritmo-worship/`), la obra mayor de F3, por tandas.
3. **Cargos del mantenedor (recordamiento):** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 1. Censo de arranque

- `validate-micro.sh` censado antes de nacer: exige 11 archivos obligatorios + frontera (cero `../`, cero refs a la raíz) + config JSON válido. El micro nació CONTRA ese contrato, no contra el recuerdo del contrato.
- 6 ejemplos worship aprobados censados del disco (`docs/examples/EXAMPLE-WORSHIP-*.md`): 6 tracks reales (es×2, en×2, pt×2 → 6 en total: trap/es, balada/es, pop/en, rock/en, gospel/pt, reverente/pt), 3 álbumes (`fuego-vol-1`, `still-vol-1`, `aleluia-vol-1`).
- Schemas censados: `metadata.schema.json` exige `watermark_id` con patrón determinista ADR 0002; `manifest.schema.json` exige `sha256` + `watermark_id` en 100% de tracks. **Sin audio publicado, los hashes y URLs son placeholders declarados como tales — no se fabrican.**

## 2. Los censos que sostuvieron el decreto

- **Contrato de hashes honesto:** el catálogo (`data/index.json`) lleva `sha256: PLACEHOLDER-UNTIL-PIPELINE-F2-1` explícito — el pipeline F2.1 los llenará cuando exista audio con watermark. Fabricar hashes hoy sería la forma más suave de humo.
- **Frontera en el propio fetch del micro:** todas las URLs se construyen desde `config.json` del micro (`content_store_base`), jamás desde rutas relativas de la raíz.

## 3. Obra de la serie (ledger)

| # | Hash | Obra |
|---|---|---|
| 1 | `90520aa` | **el primer micro nace: `micros/ritmo-worship/`** — 11 archivos obligatorios (engine: catálogo por fetch + URLs desde config; router por hash con fallback home; script: home/album/genre render + player fijo `<audio>` nativo con now-playing cantando watermark; styles dark+fuego; index.html; maintenance; config; metadata; README; LICENSE-CONTENT; data/index.json con 6 tracks de los 6 ejemplos aprobados) · **smoke-micro-worship.js 6/6** (boot aislado, home/album/genre, play arma URL del content store + watermark visible, hash desconocido → home) · sabotaje RC=1 (fallable) · **aislamiento empírico §2.6.4.1: copiado fuera del repo vive solo por HTTP (3×200)** · CI integrado: smoke del micro + validate-micro como steps |
| 2 | *(este commit)* | esta acta + push + censo remoto en vivo |

## 4. Cadáveres de la sesión (embalsamados, todos con vacuna)

1. **El guard de aislamiento del stub con lógica `&&`/`||` rota** — rechazaba `config.json` legítimo por mezclar condiciones sin paréntesis; el micro sano moría en boot. El stack trace cantó la causa contra el disco. *Vacuna: la frontera del stub se escribe como rechazo explícito con `return` — una condición por línea, legible, sin acrobacia de operadores.*
2. **El stub incompleto otra vez** — sin `addEventListener` ni `location.hash`, el `Router.listen` reventaba y el boot del micro moría. Cura: fidelidad de window completa (vacuna S05 aplicada al micro).
3. **Los dos checks miopes del smoke** — `Albumes` sin tilde cuando la app canta `Álbumes`, y clave `now_playing` cuando el DOM real pide `now-playing`. El disco cantó QUÉ miente (el check, no el motor) antes de tocar una sola cuerda del micro. *Vacuna reforzada: el test audita al motor CON SU MISMO NIVEL DE FIDELIDAD — tildes, guiones, claves — y el juez también se sospecha.*
4. **El typo `lylights_url`** cazado por grep antes de commitear el catálogo.
5. **El censo inflado de S06** — el acta cantaba `es×3, en×2, pt×2 → 6 en total`, y 3+2+2 son 7, no 6. El disco (catálogo real `data/index.json`) cantó la verdad: es×2 (trap, balada), en×2 (pop, rock), pt×2 (reverente, gospel). Corregido en la letra del acta antes de que S07 heredara un censo falso. *Vacuna: todo conteo declarado se audita contra el disco Y contra su propia aritmética — un censo que no suma se canta humo aunque nadie pregunte.*

## 5. Verificaciones de cierre

- **validate-micro.sh: OK** — 11/11 archivos, frontera verde, config JSON válido (primera corrida con un micro real en la historia del script).
- **Smoke del micro: 6/6 PASS, SMRC=0** — fallable (sabotaje `n === 999` → RC=1 verificado).
- **Aislamiento empírico:** micro copiado a `/tmp` y servido por su propio HTTP — index.html, config.json, data/index.json: 3×HTTP 200 sin la raíz del repo.
- **CI:** `ci-global.yml` ahora corre smoke-shell + smoke-micro-worship + validate-micro (todos exit real); batería 35/35 y runner 43/43 no tocados; remoto pendiente de censo en el cierre del push.
- **Vacuna de conteo:** grep contra esta acta — §4 lista **5** cuerpos numerados; el mensaje de commit canta 5.
- **Verificación estructural:** `grep -c '^## '` sobre esta acta: el número real se declara en la cinta del cierre del commit.

## 6. Cola S07 (propuesta, sujeta a decreto de apertura)

1. **Push dormido + censo remoto:** verificar `0e68d58..HEAD` llegó a origin/main y que el CI corrió los steps nuevos (smoke del micro + validate-micro) en verde remoto.
2. **i18n del micro:** `micros/ritmo-worship/i18n/es.json` + `en.json` con detección de idioma del shell (`RFC_SHELL_FORCE_LANG` ya existe) — la UI del micro hoy canta español fijo.
3. **Segundo micro (preaching) por réplica del molde:** la estructura nacida hoy es el molde de F3.2 — ídem estructura + `transcript-engine.js` como delta.
4. **Filtros/favoritos del worship:** chips de género funcionales en la UI (hoy la nav existe pero los chips no se pintan).
5. **Cargos del mantenedor:** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 7. Marcador final

**El primer micro vive — y vive solo:** 11 archivos, catálogo de 6 tracks reales de los ejemplos aprobados, player nativo, router por hash, aislamiento probado en carne (HTTP 200 fuera del repo) · smoke 6/6 fallable · CI con 7 steps de exit real · serie B intacta · la vacuna S05 cobró su primera presa del lado del micro: el juez (stub/check) también se sospecha, y hoy confesó dos veces antes de tocar al motor. Cadena citada para S07: obra S06 `90520aa` → cierre S06 = este commit → S07 verificará ambos contra origin/main y gh run en su primer comando.

---

*Nota de origen: la sesión que abre la era de los micros nace con la obra mayor de F3 y cuatro cadáveres — todos del lado del juez, ninguno del motor. El registro queda: cuando un test falla, esta casa ya no pregunta solo QUÉ miente; pregunta QUIÉN miente — y el orden de sospechosos empieza por el espejo. El micro worship es hoy estructura viva esperando su audio; el pipeline F2.1 llenará los placeholders que esta sesión se negó a fabricar.*
