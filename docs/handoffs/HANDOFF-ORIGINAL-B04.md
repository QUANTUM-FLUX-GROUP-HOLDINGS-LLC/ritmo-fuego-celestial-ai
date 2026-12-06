# HANDOFF-ORIGINAL-B04.md — Charter de la Serie B04: reparación de cadena CHANGELOG + study N1 EN + cascada canónica

**Fecha:** 2026-12-06
**Tipo:** Charter previo a ejecución (Serie B — frente de contenido del repositorio original), escrito **después** del STAGE 0 (tres pasadas: 0 / 0b / 0c).
**Antecedente:** HANDOFF-ORIGINAL-B03.md v1.2 — cabeza `42552bd` citada aquí por esta sesión, conforme al patrón casa (el hash de cierre lo cita la sesión siguiente, nunca el handoff que cierra).
**Estado:** v1.0 — sin §1b de emergencia: el disco confesó tres veces **antes** de redactar, no durante.

---

## 0. Continuidad de la Serie B

- La regla de las dos series sin cambios: **Serie A** (pipeline, `SESION-*`) en `ritmo-fuego-celestial-ai-pipeline/docs/handoffs/` con cola propia; **Serie B** (original, `HANDOFF-ORIGINAL-B*`) documenta el frente de contenido.
- B03 cerró en verde (`42552bd`): deuda legal liquidada, vertical study abierta de punta a punta (suelo + primer ejemplo), LG §3 canónico, índice v1.1.7. Sus seis lecciones ed.18 rigieron el STAGE 0 desde el primer comando — y el STAGE 0 cobró dos más (№7 y №8, ver §1).
- Convención: append-only, `grep -c '^## '` estructural, commits granulares, `ls`/`cat` antes de escribir, **el "DEBE dar" que falla es un freno**, expectativas contadas contra el texto — y a partir de esta sesión: **declarar ausencia exige búsqueda completa; la entrega vive en el diff, no en el mensaje**.

## 1. Contexto verificado (STAGE 0/0b/0c — el disco confesó tres veces)

**Lo verde, contado:**
- Cabeza `42552bd` = origin/main, árbol limpio. Corpus **21 EXAMPLE-*** contado por familias contra `git ls-files`: meditation 9 · preaching 5 · worship 6 · study 1.
- Suelo intacto: `PROMPT-STUDY-MASTER.md` 141 líneas · `legal/checklists/study-v1.md` 78 líneas / 30 casillas.
- Índice v1.1.7 con la cifra 21 corregida en letra. LG §3 canónico. Legal listo para firma. Python 3.14.4 disponible para el validador.

**Las grietas:**
1. **La entrada B03 del CHANGELOG nació enterrada y el "reorden" nunca existió.** `4aba14a` la appendeó al fondo, **debajo del footer "Formato referencia"** (encabezado en línea 214). El commit de cierre `42552bd` **no tocó CHANGELOG** (`git show ... | wc -l` = 0) pese a que su mensaje jura "CHANGELOG reordenado newest-first" y el acta B03 §7 repite "reubicada al tope". Mensaje mentiroso, diff vacío. **Tanda 1 obligatoria: reparar la cadena.**
2. **Encabezado B02 sigue "(en curso)"** a pesar de su cierre formal (cerró en verde con índice v1.1.6). Misma factura, misma tanda.
3. **Cascada medida con precisión:** cero menciones case-insensitive de `study` en VISION, ROADMAP, REPO-MAP, ARCHITECTURE, docs/BRAND, docs/LANGUAGES. ADR 0004 (`0004-study-vertical.md`, Consecuencias l.47) fija lo exigible: VISION habla de tres verticalidades (actualizar a 4, l.50); `index.json` = **añadir entrada, no modificar CI** (l.52). `index.json` hoy solo lista worship y meditation en su tramo visible — sin fila study. Pre-check pendiente: conteo de "estudio" en español antes de jurar el cero.
4. **Namespace sigue `QUANTUM-FLUX-GROUP-HOLDINGS-LLC`** (remote verificado) — TODO del mantenedor sin cambio.

**Lecciones nuevas del mapa de canales que mienten (ed. 18):**
- **№7:** un `grep | head` es un censor, no un contador — declarar ausencia exige la búsqueda completa (diagnosticé "evaporada" cuando la entrada vivía en la línea 214, censurada por mi propio `head -8`).
- **№8:** la entrega vive en el diff, no en el mensaje — `42552bd` prometía "reordenado newest-first" con diff CHANGELOG = 0 líneas.

## 2. La misión B04 (definida)

**Reparar la cadena CHANGELOG-acta, dar a study su N1 en inglés, y liquidar la cascada canónica de la vertical 4 con el validador binario como estándar.**

Criterio de cierre propuesto: (a) entrada B03 al tope del CHANGELOG + B02 des-"(en curso)" ✅; (b) segundo `EXAMPLE-STUDY-*` en EN (KJV, dominio público) comiteado **+ índice v1.1.8 en el MISMO push** (§3.5 del índice, regla estrenada en B03) ✅; (c) cascada ADR 0004 liquidada: VISION (3→4), ROADMAP (F6.1), REPO-MAP, ARCHITECTURE, `index.json` (fila study), docs/BRAND §1, docs/LANGUAGES ✅; (d) validador de contigüedad como **script del repo** (`docs/scripts/`), corrido contra el JSON de los estudios con veredicto binario ✅.

**Gates rojos rastreados, no ejecutables por esta sesión:** firma del VOICE-CESSION-CONTRACT v1.0.1 (🔴 Pendiente 1 — mantenedor; tras ella F2 de verdad) y migración de namespace GitHub (⏸ — rename del org primero, commit de remote/scripts/config solo DESPUÉS).

## 3. Plan de ejecución (tandas, en orden)

- **STAGE 0:** ejecutado al abrir en tres pasadas (hallazgos en §1). Sin commits — solo verdad.
- **Tanda 0:** este charter (`grep -c '^## '` DEBE dar 10).
- **Tanda 1 — CHANGELOG:** mover la entrada B03 al tope (nano directo-a-archivo, **cero heredocs** — lección mecánica B03 §8), cerrar el encabezado B02 ("v1.1.5 (en curso)" → "v1.1.6 (cerrada)"). Contadores: `grep -n '^## \['` con B03 primero; `git diff --stat` con inserciones = eliminaciones (un traslado puro es neto cero). El mensaje mentiroso de `42552bd` NO se reescribe (sin history rewrite): se documenta en la entrada B04 al cierre.
- **Tanda 2 — study N1 EN:** `EXAMPLE-STUDY-ROMANS-01-ENGLISH-APPROVED.md` — Rom 1:1-17 **KJV** (dominio público, tabla PD del ADR 0004), serie `study-romans` 1/8 EN, nacido contra suelo comiteado (checklist 30 casillas + master v1.1.0: disputas etiquetadas, copyright bíblico = NO generación, sin consejos individualizados). Texto bíblico de fuente PD verificada, no de memoria. **+ `EXAMPLES-INDEX.md` v1.1.8 en el MISMO push (§3.5)**.
- **Tanda 2b (stretch, opcional por diseño):** study N1 PT — Rom 1:1-17 Almeida. Corre solo si la sesión llega fresca; freno antes que curiosidad.
- **Tanda 3 — cascada canónica:** pre-check "estudio" en español contra los padres; luego VISION (cobertura 3→4), ROADMAP (registro F6.1), REPO-MAP (fila/micro ritmo-study), ARCHITECTURE (4º micro), `index.json` (entrada `ritmo-study` siguiendo el patrón id/path/health_url de las filas existentes; `python3 -m json.tool` antes de commit), docs/BRAND §1, docs/LANGUAGES. Commits granulares por familia lógica. `cat` antes de escribir en cada archivo — las rutas ya se verificaron en STAGE 0: padres en raíz, BRAND y LANGUAGES en `docs/`.
- **Tanda 4 — validador:** `docs/scripts/validate_timeline.py` (o nombre que el disco prefiera tras `ls docs/scripts/`): aserción binaria de contigüedad sobre el JSON de timeline del master → corrido contra los estudios ES (y EN/PT si existen) con salida `OK: contiguo 0->N, M secciones`. Registro como candidato a subirse al pipeline en la Serie A, sin tocar CI en esta sesión.
- **Tanda 5 — arrastres:** entrada B04 en CHANGELOG (al tope, donde siempre debió vivir todo), acta final B04 v1.1+ con ledger, mea culpas y cola B05.

## 4. Riesgos conocidos al arranque

1. **El paste multilínea** (tres fugas en B03): mitigación ya escrita — nano o archivo-directo-a-ruta, cero heredocs, contadores en cada tanda.
2. **El traslado del CHANGELOG puede romper el footer o duplicar separadores**: verificar `grep -n '^## \['` y `grep -n 'Formato referencia'` antes y después; el footer debe terminar al fondo del archivo, no al medio.
3. **Texto KJV de memoria** = invención con acento isabelino: citar de fuente PD verificada; fidelidad bíblica es §1 del checklist y no admite aproximación.
4. **`index.json` puede tener esquema no documentado**: `python3 -m json.tool` + mimetismo estricto de las filas existentes antes de tocar.
5. **Fatiga de sesión** (se materializó tres veces en B03): Tanda 2b es opcional por diseño; cada "DEBE dar" que grite es freno, no curiosidad.

## 5. Qué NO es la Serie B04 (reafirmado)

- No es firma de contratos (🔴 Pendiente 1, mantenedor — el papeleo quedó limpio en B03; el único obstáculo es la firma misma).
- No es asesoría jurídica zh/hi (Pendiente 2) ni validación C2PA real (Pendiente 3).
- No es migración de namespace GitHub (⏸ mantenedor: rename del org primero, commit después).
- No es worship/preaching/meditation adicionales ni publicación — el ejemplo EN nace con estatuto `-APPROVED` de referencia (índice §2: no publication-ready hasta doble firma real, F5).
- No es tocar CI del pipeline — el validador nace como script del repo original; su ascenso a workflow es asunto de la Serie A con su propio handoff.

## 6. Estado al APERTURA de B04

| Item | Estado |
|---|---|
| Repositorio original | Cabeza `42552bd` (+ este charter) en origin/main, limpio |
| Verticales | CUATRO VIVAS: worship 6 · preaching 5 · meditation 9 · study 1 — corpus 21 EXAMPLE-* |
| Vertical study | Suelo completo + `study-romanos-01` (Rom 1:1-17 RV 1909, 1/8) — N1 ES cubierto |
| CHANGELOG | 🔴 Cadena rota: entrada B03 al fondo bajo el footer; B02 "(en curso)" — Tanda 1 |
| Cascada canónica | 🔴 0 menciones de study en los 7 padres; `index.json` sin fila — Tanda 3 |
| Validador | 🔴 No existe como script; la contigüedad se validó una vez ad hoc en B03 — Tanda 4 |
| Pendientes mantenedor | Firma (1) · asesoría zh/hi (2) · C2PA real (3) · namespace GitHub |

## 7. Ledger de la sesión B04 (abierto — todo en origin/main)

| # | Commit | Contenido |
|---|---|---|
| 1 | *(esta tanda)* | Charter B04 v1.0 — escrito tras STAGE 0 de tres pasadas |
| 2 | — | Tanda 1: CHANGELOG reparado (pendiente) |
| 3 | — | Tanda 2: study N1 EN + índice v1.1.8 (pendiente) |
| 4 | — | Tanda 3: cascada canónica vertical 4 (pendiente) |
| 5 | — | Tanda 4: validador binario a script del repo (pendiente) |
| 6 | — | Tanda 5: acta final B04 (pendiente; hash citado por B05, nunca aquí) |

## 8. Créditos y mea culpas al arranque

**Créditos:**
- Al STAGE 0 de tres pasadas, que sin cometer un solo commit cazó un mensaje de commit mentiroso, un encabezado zombi y cero menciones donde la cascada creyó que había "algo que actualizar".
- A `wc -l` aplicado a `git show` — el contador más barato de la semana: una línea, un veredicto. Que se vuelva costumbre aplicar diff-contra-mensaje en cada cierre.
- A B03, que dejó la cola ordenada (§9) y las lecciones numeradas — esta sesión solo las está gastando.

**Mea culpas (mías, previas al charter):**
1. **Cargo prematuro de "entrada evaporada"** — mi `grep | head -8` censuró la línea 214 y declaré descartada una entrada que vivía enterrada. El instinto (había fuga) era sano; el dictamen era falso. Lección ed.18 №7 nacida de mi propio dedo.
2. **Rutas fantasma en el STAGE 0** — grep contra VISION.md "en docs/" con `2>/dev/null` sepultando el stderr que me lo habría gritado. El censor esta vez fui yo. (En 0b el disco me corrigió: padres en raíz, BRAND/LANGUAGES en docs/.)

## 9. Enmienda de cierre — cola B05 (propuesta, en orden)

1. 🔴 **Mantenedor: firma del VOICE-CESSION-CONTRACT v1.0.1** — persiste hasta que la firme; tras ella F2 habilitado de verdad.
2. ⏸ **Namespace GitHub** (mantenedor, fuera del repo): rename del org → commit único de remote/scripts/config → entrada CHANGELOG.
3. 🟢 **Study N1 PT (Almeida)** si no corrió como Tanda 2b; luego N2 mínima por idioma, como worship ya practica.
4. 🟢 **Ascenso del validador al pipeline** (Serie A, con su propio handoff): del script del repo a check de CI en cada JSON de timeline.
5. 🟢 **Cascada residual de F5/F6** según registre el ROADMAP en la Tanda 3 — sin inventar alcance: lo que el disco diga.

---

**Verificación estructural de este charter:** `grep -c '^## '` = **10** (secciones 0-9). Nació v1.0 **después** del STAGE 0, conforme a la regla que B03 pagó caro para aprender: el disco habla primero, el charter toma nota. **El hash de cierre lo cita la sesión B05 — nunca este charter.**
