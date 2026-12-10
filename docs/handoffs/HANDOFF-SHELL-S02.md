# HANDOFF-SHELL-S02.md — Serie S02: el CI despierta — smoke, runner y batería con exit real; el humo verde cazado por sabotaje
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-10
**Versión:** 1.0 (segunda sesión de la serie S. Cadena propia: abre verificada contra el cierre S01 `e03e509`.)

## 0. Decreto de apertura

1. **Stage 0 triple VERDE:** cierre S01 `e03e509` en HEAD y origin/main, hash completo idéntico en ambos árboles; batería 35/35 reproducida en vivo (BRC=0); runner 43/43 (RRC=0); smoke 4/4 (SMRC=0); árbol limpio. Primera verificación consecutiva de la cadena S.
2. **Decreto de obra (mantenedor):** «procede» sobre la cola S02 §6.2 — integrar el smoke al `ci-global.yml`.
3. **Cargos del mantenedor (recordamiento):** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 1. Censo de arranque

- **El censo del CI cazó el humo heredado de la cola S01:** la cola cantaba «el CI global corre validadores pero no el smoke» — el disco cantaba que el CI SOLO validaba JSON sintáctico (un step, un glob, ni schemas ni runner ni batería ni smoke). Nada de lo que la cola decía que existía, existía. La obra creció al triple del esperado por censo honesto.
- Instrumentos: batería 35/35, runner 43/43, smoke 4/4 — los tres reproducidos en apertura antes de tocar el CI.

## 2. Los censos que sostuvieron el decreto

- **El sabotaje probe como instrumento nuevo de la casa:** antes de integrar el smoke al CI, la sesión saboteó un test (literal `INEXISTENTE_XYZ` en el check del Test 3) y midió el exit. Resultado: `SABOT_RC=0` — el smoke devolvía 0 pase lo que pase. **El smoke de S01 era un test que no podía fallar: PASS 4/4 era decoración con exit verde.** La vacuna B-estirpe (el veredicto del verificador también se diseña) se había aplicado al texto del veredicto en S01 pero no al exit code: la 18ª generación de la estirpe en versión de ingeniería.
- Corregido: `process.exit(verdict ? 0 : 1)` — y re-saboteado contra el disco: `SABOT_RC=1` con FAIL forzado, `REAL_RC=0` verde. El exit ahora pertenece al veredicto.

## 3. Obra de la serie (ledger)

| # | Hash | Obra |
|---|---|---|
| 1 | `457c594` | **CI integrado:** `ci-global.yml` con runner de timelines (43 ejemplares, exit real) + batería (35 def test, exit real) + smoke del shell (4 criterios §2.6.4, exit real) + setup-node v24. El CI pasa de decorador de JSON a verificador vivo. En el mismo commit: `smoke-shell.js` corregido — exit por veredicto, saboteado antes de entrar |
| 2 | *(este commit)* | esta acta + push autoverificado |

## 4. Cadáveres de la sesión (embalsamados, todos con vacuna)

1. **El humo verde del smoke — el exit incondicional.** El sabotage probe cantó `SABOT_RC=0`: `process.exit(0)` al final del Test 4 independientemente del veredicto. El smoke de S01 cantaba PASS 4/4 y OK 4/4 con texto correcto pero exit falso — un CI integrándolo habría quedado verde ante cualquier regresión del shell. *Vacuna tatuada: TODO test que entra al CI se sabotea antes — se fuerza un FAIL, se mide exit ≠ 0, o no entra. Un test que no puede fallar no verifica nada.*
2. **La cola S01 heredaba humo en el censo del CI.** «Corre validadores pero no el smoke» cuando el CI solo tenía un step de JSON sintáctico. Censado contra el disco antes de la obra; la cola se corrige en el acta, no en el disco. *Vacuna: la cola heredada también se censan — el decreto de la sesión previa no es fuente, el disco es fuente.*
3. **Casi-cadáveres que no nacieron:** el `2>/dev/null` inicial del sabotaje tapaba la MEDIDA del exit (rehecho con exit capturado visible); el diff con process substitution reventó en sh (rehecho con sed directo); `tail -1` sobre stdout cuando el smoke canta por stderr (el veredicto se leyó contra el archivo redirigido completo).

## 5. Verificaciones de cierre

- **Smoke S02: 4/4 PASS, SMRC=0** — y ahora con exit saboteable: FAIL forzado → RC=1 verificado contra el disco.
- **node --check** verde en engine.js, script.js, maintenance.js, smoke-shell.js.
- **Batería 35/35 (BRC=0), runner 43/43 (RRC=0)** — reproducidos en apertura, no tocados por la obra.
- **El CI en letra:** 5 steps — JSON sintáctico · runner de timelines · batería · setup-node · smoke. Todo con exit real, todo fallable, todo saboteado (el smoke) o auto-verificable (runner/batería ya cazan sus propios fakes en la serie B).
- **Vacuna de conteo:** grep contra esta acta — §4 lista **3** cuerpos numerados; el mensaje de commit canta 3.
- **Verificación estructural:** `grep -c '^## '` sobre esta acta: el número real se declara en la cinta del cierre del commit.

## 6. Cola S03 (propuesta, sujeta a decreto de apertura)

1. **Push dormido:** verificar la llegada de este cierre a origin/main como primer acto — segunda verificación de la cadena S.
2. **Schema enum de 3 vs index.json de 4 micros:** resolver por decreto — actualizar `index.schema.json` a 4 con `ritmo-study`, o dejar el enum de 3 con nota hasta F6.5. La divergencia registrada en S01 no puede vivir sin dueño por siempre.
3. **Selector de idioma manual (es/en):** toggle en el header del shell si el mantenedor lo decreta.
4. **Primer micro (molde worship):** la sesión que el mantenedor decrete — estructura de `micros/ritmo-worship/` con `data/index.json` + player de audio, usando el shell como espejo de aislamiento y el smoke/CI ya listos para recibirlo.

## 7. Marcador final

**El CI existe de verdad: 5 steps con exit real, el smoke dentro, y el exit del smoke saboteado antes de entrar** · la vacuna nueva tatuada en la casa: *todo test que entra al CI se sabotea antes — un test que no puede fallar no verifica nada* · la cola heredada también se censan · batería 35/35 · runner 43/43 · smoke 4/4 fallable · serie B intacta (índice v1.1.28, 29 actas B en su casa, 1 acta S) · la casa tiene ahora DOS líneas de defensa vivas: el disco local y el CI remoto. Cadena citada para S03: cierre S02 = este commit, cuyo hash S03 verificará contra origin/main en su primer comando.

---

*Nota de origen: sesión que convierte el CI en verificador vivo y caza, en el camino, al humo verde de su propio smoke — el exit incondicional que habría dejado el CI verde ante cualquier regresión. El método nuevo nace de ingeniería, no de introspección: sabotear antes de integrar. El registro queda: la cola de la sesión previa también se censan contra el disco, porque ni siquiera las colas de esta casa están exentas de humo.*
