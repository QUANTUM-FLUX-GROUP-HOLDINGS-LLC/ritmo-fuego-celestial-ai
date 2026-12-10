# HANDOFF-SHELL-S07.md — Serie S07: dos micros vivos, i18n con doble acento, la era de las réplicas
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-10
**Versión:** 1.0 (séptima sesión de la serie S. Cadena propia: abre verificada contra el cierre S06 `4ae98ff` en origin/main.)

## 0. Decreto de apertura

1. **Stage 0 triple VERDE:** cierre S06 `4ae98ff` en HEAD y origin/main; batería 35/35 (BRC=0); runner 43/43 (RRC=0); smoke 6/6 (SMRC=0); CI remoto verde (runs `48455015890` security y `48455015894` ci-global success, con los steps nuevos smoke-micro + validate-micro en verde). Sexta verificación consecutiva de la cadena S. Item 1 de la cola S06 muere por cumplimiento; no se reabre.
2. **Decreto de obra (mantenedor, "procede en orden"):** la cola S06 §6 en orden — censo remoto, i18n del micro, segundo micro por réplica, chips de género.
3. **Cargos del mantenedor (recordamiento):** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 1. Censo de arranque

- **Discrepancia heredada de S06 resuelta contra el disco ANTES de abrir obra:** el acta S06 cantaba `es×3, en×2, pt×2 → 6 en total` — 3+2+2 son 7, no 6. El catálogo real (`micros/ritmo-worship/data/index.json`) canta es×2 (trap, balada), en×2 (pop, rock), pt×2 (reverente, gospel) = 6. Corregido en la letra del acta S06, registrado como quinto cadáver en su §4, enmendado en commit `b86bc80` con CI remoto verde (`48455009477`). S07 abrió contra la cadena corregida, no contra el recuerdo defectuoso.
- **Censo preaching:** 5 ejemplos aprobados del disco (`docs/examples/EXAMPLE-PREACHING-*.md`): 5 sermones reales (es×2, ar×1, en×1, pt×1 → 5, aritmética verificada), 5 series de 1 sermón cantadas por los propios `watermark_id` (fe-vol-1, job-vol-1, amana-vol-1, heroes-vol-1, pastor-vol-1).
- **Contrato de hashes honesto (heredado):** sin audio publicado, `sha256` y URLs siguen siendo placeholders declarados `PLACEHOLDER-UNTIL-PIPELINE-F2-1` — el pipeline F2.1 los llenará. No se fabrican.

## 2. Los censos que sostuvieron el decreto

- **Patrón i18n del shell censado del disco antes de replicar:** `engine.js` de la raíz resuelve idioma con prioridad inyección (`RFC_SHELL_FORCE_LANG`) > navegador, y `setForceLang` escribe la variable y re-renderiza. El micro copió esa semántica, no su leyenda.
- **Molde worship censado íntegro antes de la réplica:** 11 archivos + contratos de validate-micro (frontera: cero `../`, cero refs a la raíz) + smoke con stub de fidelidad DOM y fetch frontera.
- **La réplica es de los 5 sermones del disco, no de la memoria:** el primer borrador del catálogo preaching salió de la cabeza (títulos inventados, `AAI-generated`, `PIPEFLOW`, duration 2) y murió antes de tocar el disco — guard de directorio. Los metadatos reales (títulos, watermark_ids, text_base, audiencia, duración) se extrajeron con grep de los 5 ejemplos aprobados y de ahí nació el catálogo fiel.

## 3. Obra de la serie (ledger)

| # | Hash | Obra |
|---|---|---|
| 1 | `b86bc80` | **enmienda S06** — censo inflado corregido contra el disco; quinto cadáver con vacuna en §4 del acta S06 |
| 2 | `dea9db7` | **i18n del micro worship** (item 2 de la cola S06) — `i18n/es.json` + `en.json` propios; engine gana `resolveLang` (RFC_SHELL_FORCE_LANG > forzado > localStorage > navegador > default_language), `setForceLang` con guard, `t()` por claves; script gana `applyHeader` + `setLang` (re-resuelve y re-rutea, molde S05); index.html con ids traducibles; smoke worship 6→8 |
| 3 | `a0e94a6` | **nace `micros/ritmo-preaching/`** (item 3, F3.2) — réplica del molde worship + delta `transcript-engine.js` (la predicación se lee mientras suena: transcript_url por fetch desde el content store, contrato segments, fail-graceful con mensaje traducido hasta F2.1); catálogo de 5 sermones de los 5 ejemplos aprobados con watermark_ids reales; i18n propio es/en heredado del item 2; router `#/`, `#/series/:id`, `#/audience/:aud`; smoke-micro-preaching 9/9; CI gana step; `micros/README.md` 1.1.0 (2 de 4 slots vivos) |
| 4 | `50c56cb` | **chips de género funcionales en worship** (item 4) — `renderGenreNav` pinta desde `config.genres` los 6 chips con links `#/genre/:g` (antes nav y estilos existían pero nadie pintaba); re-pintado en boot y `setLang`; smoke worship 8→9 |
| 5 | *(este commit)* | esta acta + push + censo remoto en vivo |

## 4. Cadáveres de la sesión (embalsamados, todos con vacuna)

1. **El censo inflado heredado de S06** — el acta cantaba es×3, en×2, pt×2 → 6 (7≠6). La aritmética del propio censo lo delató; el disco confirmó es×2. *Vacuna: todo conteo declarado se audita contra el disco Y contra su propia aritmética — un censo que no suma se canta humo aunque nadie pregunte.*
2. **La referencia `engine` fantasma en tres renders del worship** — mis ediciones de i18n usaban `engine.t(...)` en `renderHome`/`renderAlbum`/`renderGenre` sin declarar `var engine` local: ReferenceError en cada render. Cazado por lectura del archivo antes de correr, antes de que el smoke cantara. *Vacuna: cada función resuelve su propia referencia al motor — no heredar nombres del aire.*
3. **El stub del juez desactualizado** — el smoke worship no servía `i18n/<lang>.json` (boot moría en el fetch) y además el navegador del runner cantaría en-US, haciendo el veredicto dependiente del humo del ambiente. Cura: el stub sirve los i18n del micro con frontera intacta e inyecta `RFC_SHELL_FORCE_LANG = 'es'` — escenario determinista. *Vacuna reforzada: cuando el motor gana un contrato nuevo (archivo, variable, entorno), el stub del juez se audita primero — el sospechoso número uno sigue siendo el espejo.*
4. **El smoke que auditaba por la puerta equivocada** — TEST 7/8 llamaban `setForceLang` crudo en vez de `App.setLang`, así que el re-render que el test exigía nunca corría. El motor estaba sano; el juez miraba otro cuarto. *Vacuna: el test llama a la pieza que la UI realmente usa, con su mismo nivel de fidelidad.*
5. **El sabotaje de utilería** — primer intento de sabotaje con una variable `SABOTAGE` que no existía en runtime: RC=0, humo total, el "sabotaje" evaluó la rama honesta. Recomprado con el patrón de la casa (`n === 999` en copia) → RC=1 real. *Vacuna: un sabotaje que no sabotea es teatro; el sabotaje se verifica con RC≠0 en el output en vivo o no se canta.*
6. **`pgrep` cazando su propia sombra** — durante la limpieza de los servidores de prueba, `pgrep -f "http.server"` devolvía PIDs que cambiaban cada vez: el patrón coincidía con procesos efímeros del propio entorno de herramientas, no con mis servidores. `ps aux` y un probe por socket (curl → 000 en ambos puertos) cerraron la verdad: nada quedó vivo. *Vacuna: antes de matar un proceso fantasma, se identifica contra fuentes independientes — ps y sockets, no el mismo patrón que lo nombra.*

## 5. Verificaciones de cierre

- **validate-micro.sh: OK** — 2/2 micros, 11/11 archivos cada uno, frontera verde, config JSON válido.
- **Smoke worship: 9/9 PASS, SMRC=0** — fallable (sabotaje `children.length === 999` → RC=1 verificado en copia).
- **Smoke preaching: 9/9 PASS, SMRC=0** — fallable (sabotaje `n === 999` → RC=1 verificado en copia); TEST 6 del delta transcript: el fetch al content store falla (audio aún no existe) y el panel canta indisponibilidad traducida sin morir — el stack trace cantó exactamente el contrato declarado.
- **Smoke shell: 6/6 PASS** — no tocado, sigue verde.
- **Batería 35/35 (BRC=0) y runner 43/43 (RRC=0)** — no tocados, verdes en remoto.
- **Aislamiento empírico:** worship 4×200 (index, data, es.json, en.json), preaching 6×200 (index, data, es.json, en.json, engine, transcript-engine) — copiados fuera del repo, servidos por su propio HTTP.
- **CI remoto en vivo (censo de cada push):** `48455009477` (enmienda), `48458511404`/`48460822558` (i18n, preaching — 8 steps ✓), `48461402418` (chips, 17s ✓). Todos success contra el headSha correspondiente.
- **Vacuna de conteo:** grep contra esta acta — §4 lista **6** cuerpos numerados; el mensaje de commit canta 6.
- **Verificación estructural:** `grep -c '^## '` sobre esta acta: el número real se declara en la cinta del cierre del commit.

## 6. Cola S08 (propuesta, sujeta a decreto de apertura)

1. **Push dormido + censo remoto:** verificar `50c56cb..HEAD` llegó a origin/main y CI verde con los 9 steps de exit real (incluye acta). Primer comando de S08, antes de abrir obra.
2. **Tercer micro (meditation) por réplica del molde:** 9 ejemplos aprobados ya en disco (`EXAMPLE-MEDITATION-*`), delta propio: timer/loop/fade. El molde worship ya replicó una vez y cobró su vacuna — la segunda réplica debe ser más barata que la primera.
3. **Favoritos en worship:** chips de género ya viven; los favoritos (localStorage) son el siguiente paso de la misma UI.
4. **Auditoría del micro preaching:** sus 5 series de 1 sermón son fieles a los ejemplos, pero los ejemplos cantan series que merecen crecer (fe-vol-1 tiene más sermones aprobados en el pipeline de ejemplos según ROADMAP F3.2). Censo y crecimiento solo desde ejemplos aprobados reales del disco.
5. **Cargos del mantenedor:** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma — tres citas que el teclado no puede pagar por ti.

## 7. Marcador final

**Dos micros vivos y aislados:** worship (6 tracks, i18n es/en, chips de género, smoke 9/9) y preaching nacido por réplica del molde (5 sermones, transcript-engine con fail-graceful, smoke 9/9) · ambos fuera del repo por HTTP propio · CI remoto con 9 steps de exit real, todos verdes en censo en vivo · serie B intacta · seis cadáveres embalsamados, dos del motor (fantasma de referencia, borrador de memoria), cuatro del juez y del ambiente (stub desactualizado, puerta equivocada, sabotaje de utilería, pgrep cazando su sombra). Cadena citada para S08: obra S07 `50c56cb` → cierre S07 = este commit → S08 verificará ambos contra origin/main y gh run en su primer comando.

---

*Nota de origen: la sesión que abrió con un censo inflado heredado terminó cobrándose seis cadáveres propios. El registro queda: la réplica es la prueba real del molde — el segundo micro costó menos que el primero y enseñó más, y cada contrato nuevo que gana el motor (i18n, transcript, chips) nació con su juez actualizado en el mismo commit, no después. Y el acta S06 corregida demuestra la vacuna funcionando hacia atrás: esta casa también embalsama sus errores pasados, no solo los del día.*
