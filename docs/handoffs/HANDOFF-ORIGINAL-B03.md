# HANDOFF-ORIGINAL-B03.md — Serie B del repositorio original: deuda legal y apertura de ritmo-study

**Fecha:** 2026-12-05
**Tipo:** Handoff de rama de trabajo (Serie B — frente de contenido del repositorio original) — **charter de apertura, escrito ANTES de ejecutar**.
**Antecedente:** HANDOFF-ORIGINAL-B02.md (cabeza `a905f11`; cola §7 de 5 puntos — este handoff la convierte en misión).
**Estado:** ⏳ B03 EN PREPARACIÓN — **enmienda honesta v1.1 incorporada tras el STAGE 0 (ver §1b)**. El ledger (§7) se llena durante la sesión; nada de lo listado en misión cuenta como hecho hasta que viva en origin/main con verificación a la vista.

---

## 0. Continuidad de la Serie B

- La regla de las dos series sin cambios: **Serie A** (pipeline, `SESION-*`) en `ritmo-fuego-celestial-ai-pipeline/docs/handoffs/` con cola propia; **Serie B** (original, `HANDOFF-ORIGINAL-B*`) documenta el frente de contenido.
- B02 cerró en verde (`a905f11`): purga Quantum Flux ejecutada, cola B01 5/5, worship 6 tracks, LYRICS-GUIDELINES v1.3.0, índice v1.1.6. Sus tres lecciones (find de radio corto, grep que cuenta menciones, verificador-gritando-mientras-commit) son ley de esta sesión desde el arranque.
- Convención: append-only, `grep -c '^## '` estructural, commits granulares, `ls`/`cat` antes de escribir, **el "DEBE dar" que falla es un freno, no una curiosidad**.

## 1. Contexto verificado (al 2026-12-05, cabeza `a905f11` — sin preflight nuevo: TODO lo citado proviene de discos y pushes verificados de B02)

- **Corpus worship: 6 tracks** (ES-2, EN-2, PT-2) × 6 géneros × 6 fundaciones — N2 mínima cubierta en los 3 idiomas con worship. Regla x1/x2 escrita (LG §7) y estrenada.
- **Legal:** contratos purgados por sed (`cbe14e4`) pero **sin notas de versión ni Enmienda 2 del ADR 0003** — el texto completo duerme entregado (panel de la sesión B02), esperando pegado y commit. Los 3 contratos siguen 🔴 sin firmar (Pendiente 1 — mantenedor).
- **`ritmo-study`:** en pausa desde el ADR 0004 (2026-11-24, `5471aa4`). En disco YA existen: `legal/checklists/study-v1.md` (suelo niceno, disputas etiquetadas, N3 prohibido) y `PROMPT-STUDY-MASTER.md` (derivado del de preaching: pasaje → contexto → exégesis → aplicación). Falta exactamente una cosa: el primer ejemplo vivo.
- **Namespace GitHub:** org sigue llamándose `QUANTUM-FLUX-GROUP-HOLDINGS-LLC` (hardcodeado en `config.json` + 4 scripts + remote). Prohibido sed hasta migrar el org en GitHub — TODO del mantenedor.
- **Deuda confesada B02 §4.3:** LYRICS-GUIDELINES §3 tiene cortes internos no canónicos (reconstruidos) frente al molde vivo (8/36/48/80/108/120/152/170).

> ⚠️ **Tres aserciones de esta sección quedan CORREGIDAS por §1b** (corpus total, existencia del suelo del estudio). El texto se conserva como registro del error, no como verdad — el patrón B01 §1a/§1b.

## 1b. Enmienda honesta (2026-12-05, v1.1 — tras el STAGE 0: el disco habló primero)

Hallazgos del preflight que corrigen §1 y §3 en vivo:

1. **Corpus real: 20 EXAMPLE-*** (5 preaching + 9 meditation + 6 worship). El "22 esperados" del STAGE 0 (§3) era drift mío heredado del B02 §1 — que a su vez lo heredó ya contaminado del B01 §6. El índice v1.1.6, con sus filas numeradas 1-20, era el contador honesto del repo. **Lección ed.18 nº4: los totales se cuentan por familias contra el disco, no se citan de acta en acta — un índice numerado es el contador más honesto del repo.**
2. **`study-v1.md` y `PROMPT-STUDY-MASTER.md` NUNCA existieron.** `find` en árbol + `git log --all -- "*study*"` = único rastro: el propio ADR 0004 (`5471aa4`) — que decía EN LETRA "(por crear en F4)". Los resúmenes de sesión del 11-24 los registraban como entregados; eran intención con sello de correo. **Lección ed.18 nº5: la entrega vive en el hash del commit, no en el resumen de sesión.**
3. **Tanda 2 reestructurada en fases:** (a) **fase suelo** — checklist `study-v1.md` + `PROMPT-STUDY-MASTER.md`, derivados de los padres verificados en esta sesión (preaching-v1 completo, esqueleto + §1-2 del PROMPT-PREACHING-MASTER, ADR 0004 con regla dura de copyright bíblico y tabla PD por idioma); (b) **fase ejemplo** — solo contra suelo ya comiteado. La vertical se abre por fases; si la sesión alcanza ambas, mejor.
4. **Fila §6 "`ritmo-study`: checklist + prompt master en disco" queda igualmente corregida:** 0 ejemplos, 0 suelo en disco al arranque — el suelo nace en esta sesión.

La misión no cambia: liquidar la deuda legal y abrir `ritmo-study` — ahora con el suelo como paso explícito y verificado, no como supuesto.

## 2. La misión B03 (definida)

**Liquidar la deuda documental legal y abrir la cuarta vertical con su primer ejemplo.**

Criterio de cierre propuesto: (a) pack legal comiteado (Enmienda 2 ADR 0003 + notas de versión en 7 contratos), (b) suelo del estudio comiteado (checklist study-v1 + PROMPT-STUDY-MASTER — *ampliado respecto del charter v1.0 conforme §1b*) y primer `EXAMPLE-STUDY-*-APPROVED.md` conforme a ADR 0004/checklist study-v1 en disco con verificaciones, (c) decisión tomada sobre LG §3 (alinear al molde o declarar shape válido). La misión NO incluye: firma de contratos (mantenedor), namespace (operación GitHub), nuevos tracks de worship.

## 3. Plan de ejecución (tandas, en orden — Tanda 2 reestructurada conforme §1b)

**STAGE 0 — preflight SIEMPRE:**

```bash
cd ~/projects-repo/ritmo-fuego-celestial-ai
git log --oneline -3 && git status --short   # limpio, cabeza f0e6a06
git pull --rebase
ls docs/examples/ | wc -l                     # 20 EXAMPLE-* (corregido por §1b — el "22" era drift)
cat legal/checklists/study-v1.md              # SOLO existe tras la Tanda 2a — antes de eso, No such file es lo ESPERADO
grep -n "^#" docs/prompts/PROMPT-STUDY-MASTER.md   # ídem
```

**Tanda 0 — enmienda honesta (este archivo, §1b):** commit antes de cualquier contenido. Una acta que miente ni una hora es una deuda.

**Tanda 1 — pack legal (🔴 primero, texto ya entregado en B02):**
1. Enmienda 2 → apéndice de `docs/decisions/0003-c2pa-content-credentials.md`.
2. Línea de enmienda de decisores → ADRs 0001/0002/0004/0005.
3. Notas de versión → VOICE-CESSION (v1.0.1), LEVEL-1 (v1.1.1), LEVEL-2 (v1.1.1), 5 anexos (en sus idiomas). **Regla del pack: `grep` de versiones reales antes del bump — las cifras se someten al disco.**
4. Verificación: `grep -c "previo a firma" legal/` = 7; commit único `docs(legal):`; push.

**Tanda 2 — apertura de `ritmo-study` (🟢 el corazón de la sesión; reestructurada por §1b):**
- **2a — fase suelo:** `legal/checklists/study-v1.md` (hereda preaching-v1 §§1-5 + extensiones ADR 0004: suelo niceno, disputas etiquetadas, consejos pastorales individualizados prohibidos, N3 prohibido, disclaimer extendido, regla dura de copyright bíblico con tabla PD) y `docs/prompts/PROMPT-STUDY-MASTER.md` (derivado del de preaching: pasaje → contexto → exégesis → aplicación, multi-parte, variables de serie). Commit `feat(study):` o `feat(legal):` según archivo.
- **2b — fase ejemplo:** elegido pasaje de suelo niceno sin disputas que etiquetar (riesgo §4.2), español, conforme al master recién comiteado + checklist auto-aplicado verso a verso. Verificaciones estructuralmente heredadas + commit `feat(study):` de un archivo + push con índice en el MISMO push (§3.5 del índice: la lección de B02 no caduca).

**Tanda 3 — decisión LG §3 (🟢 commit de 9 líneas o decisión de letra):**
Alinear el JSON ilustrativo al corte canónico del molde (8/36/48/80/108/120/152/170/180) o declarar en una línea que §3 ilustra un shape válido no canónico. Recomendación de arranque: alinear — la guía enseña mejor lo que el corpus practica.

**Tanda 4 — arrastres de cierre:**
1. `EXAMPLES-INDEX.md` v1.1.6 → v1.1.7: fila 21 (study), nota de cambios, mapa §5 con la fila Study (o columna de vertical nueva).
2. CHANGELOG: entrada `[fecha] — Serie B03`.
3. Enmienda honesta adicional de ESTE handoff (si la ejecución corrige el plan, como siempre corrige).
4. Commit final del handoff `docs(handoff):` + push. El hash del cierre lo cita la sesión siguiente — nunca el propio handoff (patrón registrado, sesión -06).

## 4. Riesgos conocidos al arranque

1. **El checklist study-v1 y el PROMPT-STUDY-MASTER no han sido vistos enteros por esta cadena de sesiones** — el STAGE 0 es obligatorio antes de diseñar el ejemplo: no repetir el error B01 v1.0 (handoff contra layout imaginario). Si su forma real exige más de lo que esta carta supone, el plan cede al disco y la enmienda honesta lo registra. **[Actualizado por §1b: el riesgo se materializó — los archivos no existían. Resuelto por la fase suelo 2a.]**
2. **La nota "N3 prohibido" del study-v1** anticipa contenido doctrinalmente disputado (escuelas, disputas etiquetadas): el ejemplo fundación debe elegir un pasaje de suelo niceno sin necesidad de etiquetar disputas — demostrar el mínimo viable limpio.
3. **Fatiga de sesión:** B03 hereda una B02 larga; tandas cortas y atómicas, un verificador a la vez, el freno es sagrado.

## 5. Qué NO es la Serie B03

- No es firma de contratos (Pendiente 1), asesoría zh/hi (Pendiente 2) ni validación C2PA real (Pendiente 3) — todo mantenedor.
- No es migración de namespace GitHub (operación en Settings, con redirects; el commit de remote/scripts/config va DESPUÉS, no antes).
- No es worship adicional: la vertical está en 6 y sana; el próximo track worship sale de la cola de F6 o de una decisión nueva del mantenedor, no de esta carta.
- No es publicación: todo lo que nazca es ejemplo de referencia con el estatuto `-APPROVED` del índice §2.

## 6. Estado al arranque de B03 (corregido por §1b donde aplica)

| Item | Estado |
|---|---|
| Repositorio original | Cabeza `f0e6a06` en origin/main — limpio |
| Worship | 6 tracks (cerrado para esta sesión) |
| Preaching / Meditation | 5 + 9 (sin cambios previstos) |
| Corpus total | **20 EXAMPLE-*** (corregido — era "22" con drift) |
| `ritmo-study` | Vertical declarada (ADR 0004), **suelo inexistente al arranque** (checklist + master nacen en Tanda 2a — corrección §1b), 0 ejemplos |
| Pack legal | Texto entregado, **sin commit** — Tanda 1 |
| ADR 0003 | Enmienda 2 pendiente de apéndice |
| LYRICS-GUIDELINES | v1.3.0; §3 con deuda de alineación — Tanda 3 |
| Índice | v1.1.6, sincrónico; esperará study con §3.5 |
| Namespace GitHub | ⏸ TODO mantenedor — fuera de misión |

## 7. Ledger de la sesión B03 (vacío — se llena durante la ejecución)

| # | Commit | Contenido |
|---|---|---|
| — | *(ninguno todavía)* | — |

## 8. Créditos y mea culpas (vacío — se llena al cierre)

- *(pendiente de sesión)*

---

**Verificación estructural de este handoff:** `grep -c '^## '` = 10 (secciones 0-8 + §1b de enmienda). Escrito como charter previo a ejecución, enmendado honestamente tras el STAGE 0 conforme a su propia cláusula: todo lo previsto está en futuro o en cola verificada; nada figura como hecho. **Al cierre de la sesión, este archivo se enmienda en vivo (append-only) con ledger, mea culpas y estado final — el patrón B01 §1a/§1b es el molde.**
