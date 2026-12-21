# HANDOFF-SHELL-S05.md — Serie S05: el selector de idioma nace — la cura de locale se hace feature; el stub infiel cazado por su propio test
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-10
**Versión:** 1.0 (quinta sesión de la serie S. Cadena propia: abre verificada contra el cierre S04 `51d998a`.)

## 0. Decreto de apertura

1. **Stage 0 triple VERDE:** cierre S04 `51d998a` en HEAD y origin/main; batería 35/35 (BRC=0); runner 43/43 (RRC=0); smoke 4/4 (SMRC=0); CI remoto verde (run `48450275572` success). Cuarta verificación consecutiva de la cadena S. Item 1 de la cola muere por cumplimiento; no se reabre.
2. **Decreto de obra (mantenedor, por tarjeta):** opción C — solo el selector de idioma, sesión corta que cierra y empuja; el micro worship (opción A) queda citado como primera obra de la próxima sesión.
3. **Cargos del mantenedor (recordamiento):** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 1. Censo de arranque

- `RFC_SHELL_FORCE_LANG` ya existía (nació como cura de locale en S03, cazada por la primera corrida remota del CI): el engine ya respetaba el override — la obra de esta sesión es solo la UI que lo escribe y los tests que lo prueban.
- El engine renderizaba el toggle en ninguna parte; el header no tenía contenedor. Censo del DOM real de index.html antes de editar.

## 2. Los censos que sostuvieron el decreto

- **Sin localStorage por decreto de minimalismo:** el navegador ya habla su idioma; el toggle es override de sesión, no preferencia persistida. Menos estado, menos deuda.
- El toggle pinta en AMBAS ramas de render (lista viva y todos-caídos): un usuario con todos los micros caídos también merece poder leer el mensaje de mantenimiento en su idioma.

## 3. Obra de la serie (ledger)

| # | Hash | Obra |
|---|---|---|
| 1 | `4ac45f3` | **selector de idioma es/en:** engine.js gana `setForceLang` (guard de soportados, re-resuelve i18n+render) + `_renderLangToggle` (dos botones pill, activo marcado) en ambas ramas de render · index.html: `header-right` con `lang-toggle` + badge · styles.css: pill toggle con acento fuego en el activo · smoke 4→6: TEST 5 (clic EN → mensaje re-renderizado en inglés + botón activo EN) y TEST 6 (idioma no soportado `fr` rechazado sin romper render) |
| 2 | *(este commit)* | esta acta + push + censo remoto en vivo |

## 4. Cadáveres de la sesión (embalsamados, todos con vacuna)

1. **El stub infiel de DOM — `innerHTML` de propiedad plana acumulaba hijos.** El TEST 5 nació roto con motor sano: el debug cantó `esOk=true changed=true toggle=false active=ES` — el stub no limpiaba children al asignar `innerHTML=''`, así que el micro-list acumulaba la caja es-ES Y la en, y el lang-toggle acumulaba 4 botones. El diagnóstico contra el disco (grep de la fuente + relectura del flujo de setForceLang) absolvió al motor y acusó al stub. *Vacuna tatuada: EL STUB SE ESCRIBE CON FIDELIDAD DE DOM — `innerHTML` como setter que limpia children; porque un stub infiel hace fallar al motor sano y, peor, haría pasar al motor roto en los tests que cuentan doble.*
2. **Casi-cadáveres que no nacieron:** el toggle pintado solo en la rama de lista viva habría dejado al usuario en mantenimiento sin idioma — cazado en censo previo; el sabotaje del TEST 5 verificado RC=1 (fallable, vacuna S02 en vigor); el simulacro de locale en-US RC=0 (vacuna S03 en vigor: el entorno no decide).
3. **Nota honesta:** el TEST 6 (rechazo de `fr`) mide el contrato de guard, no un sabotaje — el humo verde de S04 (falso success cantado) sigue fresco: esta sesión cada PASS de smoke fue leído del output en vivo contra el disco, y el veredicto del exit es el de process.exit real.

## 5. Verificaciones de cierre

- **Smoke S05: 6/6 PASS, SMRC=0** — Tests 1-4 (los de S01) + TEST 5 (toggle es→en re-renderiza + botón activo) + TEST 6 (idioma inválido rechazado). Fallable: sabotaje del check del TEST 5 → RC=1 verificado.
- **Simulacro de locale:** en-US forzado → RC=0 — el toggle fuerza su propio idioma por la variable inyectable; el runner no decide.
- **node --check** verde en engine.js y smoke-shell.js.
- **Batería 35/35 (BRC=0), runner 43/43 (RRC=0)** — no tocados.
- **Push + censo remoto:** el push de este cierre viaja con la obra `4ac45f3` (§3.5), rev-parse leído tras el push real, y la corrida del CI se censan en vivo contra `gh run list` — el juez remoto es parte del cierre.
- **Vacuna de conteo:** grep contra esta acta — §4 lista **3** cuerpos numerados; el mensaje de commit canta 3.
- **Verificación estructural:** `grep -c '^## '` sobre esta acta: el número real se declara en la cinta del cierre del commit.

## 6. Cola S06 (propuesta, sujeta a decreto de apertura)

1. **Push dormido + censo remoto:** verificar `51d998a..HEAD` llegó a origin/main y que el CI corrió verde en remoto.
2. **El primer micro — molde worship (DECRETADO por el mantenedor):** `micros/ritmo-worship/` con `data/index.json` + player de audio (ADR 0001, ROADMAP F3.1), usando el shell y su CI como espejo de aislamiento — `validate-micro.sh` espera sus 12 archivos obligatorios. La obra mayor de F3; nace por tandas.
3. **Cargos del mantenedor:** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 7. Marcador final

**El shell habla dos idiomas a elección del usuario** — la cura de locale de S03 (`RFC_SHELL_FORCE_LANG`) es hoy un toggle con pill de fuego en el header · smoke 6/6 fallable · el stub de DOM con fidelidad real · vacuna tatuada: *un stub infiel hace fallar al sano y pasar al roto* · batería 35/35 · runner 43/43 · CI remoto con 5 steps + los 2 tests nuevos · serie B intacta. Cadena citada para S06: obra S05 `4ac45f3` → cierre S05 = este commit → S06 verificará ambos contra origin/main y gh run en su primer comando.

---

*Nota de origen: sesión corta por decreto — solo el toggle, cierre y empuje. Y aun así la caza dio: el test nuevo nació roto por el stub viejo, y el diagnóstico contra el disco absolvió al motor antes de tocarlo. El registro queda: cuando un test falla, primero se pregunta QUÉ miente — el motor o el espejo; en esta casa los dos son sospechosos hasta que el disco canta.*
