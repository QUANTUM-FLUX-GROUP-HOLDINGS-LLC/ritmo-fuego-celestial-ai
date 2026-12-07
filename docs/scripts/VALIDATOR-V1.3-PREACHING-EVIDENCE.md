# VALIDATOR-V1.3-PREACHING-EVIDENCE.md — Serie B09: población 4/5 + dialecto preaching en el validador
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-07 · **Instrumento:** `validate_timeline.py` v1.3.0 · **Batería:** 35/35 · **Runner:** 22/22

## 1. STAGE 0 y el recenso que movió el suelo

Censo de apertura verificado: cabeza `67f95ed` en HEAD y origin/main (la aserción de cierre B08 era verdad en disco), árbol limpio, schema válido. El sondeo de población destapó que **la métrica B08 midió minutos en prosa y jamás contó bloques JSON embebidos**: JOB-40MIN y PORTUGUESE ya traían timeline bajo el brazo (`## Timeline JSON para el Engine`), y el expediente B08 certificó "0/5 ejemplares" sin verlos. Diagnóstico: métrica equivocada, no descuido — su propia evidencia (líneas 53-55) muestra las sumas de prosa como base de la sentencia. Registrado aquí como errata del expediente B08; el acta cerrada no se toca.

## 2. Estados finales del censo (verificación, no fe)

| Ejemplar | Estado | Detalle |
|---|---|---|
| JOB-40MIN | **verificado** | 23 checkpoints → 39:40, techo 2400 s, 5 capítulos; existía y cuadraba al enum desde nacimiento |
| PORTUGUESE | **normalizado** | 22 checkpoints, techo 1500 s; errata `ponto_*`→`punto_*` al enum (commit `650b7c9`); su línea 131 reclamaba validación que nunca corrió |
| APPROVED (base) | **nacido** | fronterista desde prosa, 7 eventos → 29:00, techo 1800 s, Daniel 3 (commit `4167db1`) |
| CHILDREN-ENGLISH | **nacido** | fronterista desde prosa, 7 eventos → 11:30, techo 720 s, textos en inglés (commit `1de98c6`) |
| ARABIC | **expediente abierto → B10** | única afirmación B08 que sobrevive el recenso: sin reloj en ningún instrumento. El validador lo diagnostica: `bloque timeline preaching no encontrado`, y la batería lo exige como fail esperado |

## 3. Criterios del dialecto (P1-P6, hermanos nominales de W1-W6)

- **P1** — exactamente un bloque ` ```json ` con `preaching_id`+`timeline`, JSON compilable.
- **P2** — relojes MM:SS **estrictamente crecientes**, primero `00:00`, cierre ≤ `duration_sec`. Los eventos preaching son *checkpoints*, no *duraciones*: el invariante es monotonía y cierre bajo techo — la contigüidad dura es de las otras tres familias.
- **P3** — enums del schema: section (intro/punto_1..3/application/conclusion/outro), type (voice/illustration/application/prayer/cta), text ≤ 1000.
- **P4** — `duration_sec` en rango 600-2700 s.
- **P5** — capítulos con reloj válido, dentro de rango, coincidiendo con inicio de evento.
- **P6** — patterns de identidad: `preaching_id ^[a-z0-9-]+$`, `language ^[a-z]{2}$`, title ≤ 200.
- **Colisión de firmas resuelta por orden:** preaching comparte firma de reloj con meditation; `preaching_id` discrimina ANTES del regex de meditation en `main()`. La batería 25/25 previa sigue verde tras el reordenamiento.

## 4. Doctrina de transcripción (decreto del mantenedor, cuarto uso de la tarjeta)

Fronterista: un evento por frontera de sección certificada en prosa; relojes acumulados contra las sumas del propio ejemplar (JOB 4+9+10+10+3+4=40:00; BASE 3+7+7+6+3+4=30:00; CHILDREN 2+3+3+2+1+1=12:00); solo minutos que la prosa certifica. Los stamps `outro` (29:00, 11:30) quedan en el expediente como elección de transcripción: los disclaimers/CTA están certificados como contenido, no con reloj propio.

## 5. Cadáveres de la sesión (embalsamados, no enterrados)

1. **Draft JSON electrocutado en bash** — un bloque de chat escapó al terminal; murió a la primera línea (`Orden «timeline:» no encontrada`), sin daño en disco. Lección: de la sesión solo salen heredocs ejecutables.
2. **Fichero fantasma APPROVED-APPROVED** — sufijo duplicado del operador fabricó un nombre inexistente; el instrumento lo dijo sin ambages. Reparado en la ronda siguiente.
3. **Ancla gemela sin censo** — el parche de tests citó `v1.1.0` como ancla única sin censar las líneas 1-44: había dos. El `assert` disparó ANTES del `open(..., 'w')` — falló cerrado, la batería quedó intacta. La regla de la casa aplica al propio autor de la ancla: el censo manda sobre la cita, aunque la cita sea mía.
4. **Fingerprint corregido por el instrumento** — el análisis del piloto leyó JOB con último reloj 23:40; el validador de verdad dice 39:40. La entrega del veredicto es del instrumento.

## 6. Decretos y pendientes

- **Id `job-fe-001-es` (BASE):** errata de cuna (nació en `f224f41`, texto dice Daniel 3) — **deferida**: acoplada a `watermark_id: ritmo-preaching:fe-vol-1:job-fe-001:es:1.1.1`; radio de explosión = 2 techos, ambos en el mismo fichero. Sentencia requiere decreto con los manifests C2PA pendientes.
- **ARABIC:** candidato B10 — requiere reloj del master aportado como dato externo verificado o su propia anotación.
- **Cierre B10 (2026-12-07):** ARABIC cerrado — reloj hallado en su propia prosa (25 min = 3+7+7+5+2+1, techo 1500 s, `35ad120`); la linea de arriba muere por recenso, anotada sin borrar. Errata `job-fe-001-es` sentenciada a `daniel3-fuego-001-es` (`6abad18`), prerrequisito C2PA demolido (0/5 en ADR 0003). Bateria 35/35 · runner 23/23 · preaching 5/5 por primera vez en la casa.
- **Cargos del mantenedor heredados:** asesoría zh/hi (bloqueo real de N1 a 5/5), C2PA real, namespace GitHub, escaneo del PDF de firma.

## 7. Corridas

- Batería: `Ran 35 tests — OK` (25→35; conteo 35 gritado antes del vuelo, aterrizó exacto).
- Runner: 22/22 (18→22). Regresión sagrada intacta: meditation 9/9, study 3/3, worship 6/6.
- ARABIC: FAIL con diagnóstico exacto, exit=1 — contrato en pie en la batería.
