# HANDOFF-SHELL-S03.md — Serie S03: la primera corrida remota canta — el humo verde de locale, cazado por el runner
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-10
**Versión:** 1.0 (tercera sesión de la serie S. Cadena propia: abre verificada contra el cierre S02 `24e7bc0`.)

## 0. Decreto de apertura

1. **Stage 0 triple VERDE:** cierre S02 `24e7bc0` en HEAD y origin/main; batería 35/35 (BRC=0); runner 43/43 (RRC=0); smoke 4/4 (SMRC=0 local); árbol limpio. Segunda verificación consecutiva de la cadena S.
2. **Decreto de obra (mantenedor):** «procede» sobre la cola S03 §6.1 — push dormido + censo de la primera corrida remota del CI.
3. **Cargos del mantenedor (recordamiento):** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 1. Censo de arranque

- **El censo remoto cazó la deuda que el disco local no podía ver:** `gh run list` cantó que la primera corrida remota del CI integrado (S02) terminó **FAILURE** — `ci-global` en el push del cierre S02, 13s, smoke 2/4 PASS en el runner. La advertencia del cierre S02 («este push acaba de disparar la primera corrida remota; la próxima sesión la censan») era la única razón por la que la deuda no fue sorpresa.
- **Diagnóstico contra el log remoto (gh run view --log-failed):** Tests 1 y 3 fallaban con render en INGLÉS («The micros...») — el engine cargaba `i18n/en.json` en el runner. El smoke stubbeaba `navigator.languages: ['es-ES']` pero el runner (en-US) resolves por su propio camino: la asignación de navigator era frágil entre entornos Node. Verde local, rojo remoto: acoplamiento ambiental en un test.
- Los otros dos steps nuevos del CI (runner de timelines, batería) PASSED en remoto — la deuda era solo del smoke.

## 2. Los censos que sostuvieron el decreto

- **La causa raíz es de diseño, no de stub:** el engine decidía su idioma por el entorno (`navigator.languages`). Un shell determinista en pruebas no puede delegar esa decisión al runner — la cura es una variable inyectable, no un stub más fuerte.
- `RFC_SHELL_FORCE_LANG` es además la semilla del selector manual de idioma de la cola S03 §6.3 — la cura del test y la feature del usuario comparten la misma pieza.

## 3. Obra de la serie (ledger)

| # | Hash | Obra |
|---|---|---|
| 1 | `bdfaf91` | **cura de locale:** engine.js gana `RFC_SHELL_FORCE_LANG` inyectable (supported check, por encima de navigator) · smoke fuerza 'es' por la variable inyectable + defineProperty del navigator stub · verificado: 4/4 local SMRC=0 · simulacro en-US (LC_ALL/LANGUAGE) verde · sabotaje de regresión RC=1 (fallable) |
| 2 | *(este commit)* | esta acta + push + **verificación remota del CI en vivo como acto de cierre** |

## 4. Cadáveres de la sesión (embalsamados, todos con vacuna)

1. **El humo verde de locale — verde local, rojo remoto.** El smoke de S01-S02 dependía del locale del entorno que lo ejecutaba. Cazado por la primera corrida remota del CI (gh run 48445937318), no por el disco local. *Vacuna tatuada: el verde local no firma remoto — todo cambio de test se simula contra el escenario que lo rompió (locale, OS, versión) antes de commitear. El test determinista fuerza sus propias condiciones por variable inyectable; el entorno no decide la prueba.*
2. **La asignación frágil de navigator entre Node.** `global.navigator = {...}` funciona en un Node y es ignorada en otro; `Object.defineProperty` con configurable es el camino portable. *Vacuna: los stubs de globals del host se escriben con defineProperty, no con asignación.*
3. **Casi-cadáveres que no nacieron:** el primer sabotaje de idioma ('XXINVALIDXX') devolvía RC=0 — correcto por diseño (el idioma inválido cae al fallback y el smoke sigue verde); el sabotaje válido era el del check mismo (RC=1 verificado). Cazar la diferencia entre «sabotaje que debe fallar» y «entrada inválida que el diseño absorbe» es parte del método.

## 5. Verificaciones de cierre

- **Smoke S03: 4/4 PASS, SMRC=0** — determinista: locale en-US simulado → verde; idioma inyectado inválido → absorbed por diseño; check saboteado → RC=1.
- **node --check** verde en engine.js y smoke-shell.js.
- **Batería 35/35 (BRC=0), runner 43/43 (RRC=0)** — no tocados.
- **El CI remoto:** tras este push, la corrida de este commit se censará en vivo en el cierre — el CI verde remoto es el único cierre verdadero de esta deuda.
- **Vacuna de conteo:** grep contra esta acta — §4 lista **3** cuerpos numerados; el mensaje de commit canta 3.
- **Verificación estructural:** `grep -c '^## '` sobre esta acta: el número real se declara en la cinta del cierre del commit.

## 6. Cola S04 (propuesta, sujeta a decreto de apertura)

1. **Push dormido + censo remoto:** verificar `24e7bc0..HEAD` llegó a origin/main y que el CI de este cierre corrió verde en remoto (gh run list). Si el CI reventó, S04 abre pagando esa deuda.
2. **Schema enum de 3 vs index.json de 4 micros:** resolver por decreto (ritmo-study).
3. **Selector de idioma manual (es/en):** `RFC_SHELL_FORCE_LANG` ya existe — el toggle del header solo lo escribe y re-boota.
4. **Primer micro (molde worship):** cuando el mantenedor lo decrete.

## 7. Marcador final

**El CI remoto existe como juez:** cazó su primer bug real (locale) a las 13 segundos de vida · la cura es una feature en potencia (`RFC_SHELL_FORCE_LANG` = semilla del selector manual) · vacuna tatuada: *el verde local no firma remoto — todo cambio de test se simula contra el escenario que lo rompió* · sabotaje antes de integrar, simulacro de escenario tras curar (vacuna S02 + S03 en cadena) · batería 35/35 · runner 43/43 · smoke 4/4 determinista · serie B intacta. Cadena citada para S04: obra S03 (`bdfaf91`) → cierre S03 = este commit → S04 verificará ambos contra origin/main y gh run en su primer comando.

---

*Nota de origen: sesión que abre censando la deuda que solo existía en el runner de GitHub — la primera corrida remota del CI recién integrado terminó FAILURE, y el render remoto cantaba en inglés la causa. El registro queda: el disco local no ve al remoto; el verde local no firma remoto; y la primera victoria del CI de esta casa fue cazar el bug que su propio integrador había firmado verde. La mejor línea de defensa es la que tiene piernas propias.*
