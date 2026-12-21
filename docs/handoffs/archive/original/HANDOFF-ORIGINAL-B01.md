# HANDOFF-ORIGINAL-B01.md — Serie B del repositorio original: reactivación del frente de contenido

**Fecha:** 2026-12-05
**Tipo:** Handoff de rama de trabajo (Serie B — frente de contenido del repositorio original)
**Antecedente estructural:** Handoffs del pipeline (serie 01–17); serie original 02–16 archivada como museo en `docs/handoffs/` del repo histórico.
**Estado:** ✅ B01 COMPLETADA (worship ES-2, EN-1, PT-1) — enmienda honesta v1.1 incorporada (ver §1b).

---

## 0. La regla de las dos series (de dónde nace esta Serie B)

- **Serie A (pipeline, SESIÓN-*)**: continúa en `ritmo-fuego-celestial-ai-pipeline/docs/handoffs/`. Es la serie "operativa": cada sesión empuja código/CI y su acta vive junto al código que movió. Última: acta 17 (cierre `2c56a07`).
- **Serie B (original, HANDOFF-ORIGINAL-B*)**: NACE con este documento. El repositorio original (`ritmo-fuego-celestial-ai`) vuelve al trabajo activo como **frente de contenido y doctrina**. Sus handoffs documentan LO QUE SE CONSTRUYE AHÍ, y referencian la Serie A cuando el contexto técnico del pipeline sea necesario.
- Convención: archivos `HANDOFF-ORIGINAL-B<NN>.md` en `docs/handoffs/` del repo original. Append-only, verificación estructural (`grep -c '^## '`), disciplina de tandas de la casa.

**Justificación:** el repositorio original dejó de ser "solo museo": el frente de contenido necesita ciclos propios de obra (worship en extinción con 1 track, cobertura de idiomas incompleta, legal como cuello de botella persistente). El B01 reactiva el frente con una misión inicial clara, un plan de 4 fases y las reglas de gobernanza que heredan de la cultura del pipeline.

---

## 1a. Contexto del repositorio original — LO SUPUESTO (v1.0, escrito antes del preflight)

La primera versión de este handoff describía el corpus desde resúmenes de sesiones previas, con tres errores que el STAGE 0 (verificación contra disco) destapó y que se corrigen en §1b. Se conservan aquí como registro honesto del error, no como verdad: se asumía un layout jerárquico por vertical (`docs/examples/worship/`), un único ejemplo worship de trap, índices EXAMPLES-INDEX.md/index.json "desincronizados" y una predicación 40-min ES inexistente en el corpus del original.

## 1b. Contexto real (v1.1 — verificado con `ls`/`cat` el 2026-12-05, antes de escribir contenido)

- **Layout plano, no jerárquico**: `docs/examples/` contiene archivos `EXAMPLE-*.md` con sufijo `-APPROVED`, nombrados por vertical+idioma+audiencia (ej. `EXAMPLE-WORSHIP-APPROVED.md`, `EXAMPLE-PREACHING-JOB-40MIN-APPROVED.md`). Sin subdirectorios por vertical.
- **La predicación 40-min ES YA EXISTE** como ejemplo aprobado del corpus original: la "ruta (b)" pendiente desde el handoff del 24-nov estaba resuelta desde hacía días.
- **No hay EXAMPLES-INDEX.md ni index.json** en el repo: el `find` del preflight no los encontró. No existía "desincronización" — existía ausencia. La misión de "sanear índices" se reformuló como decisión de producto: crear el índice que falta (propuesto para B02) o declararlo pospuesto.
- **Worship real al arranque de B01: 1 track** (`EXAMPLE-WORSHIP-APPROVED.md`, Trap ES, "Fuego Que No Consume", Daniel 3 — plantilla v1.1.1 canónica de 245 líneas que sirvió de molde para los nuevos).
- Checklists doctrinales: `legal/checklists/{meditation,preaching,worship}-v1.md` — el worship-v1 fue auto-aplicado en cada track nuevo.

**Lección institucional de la §1a/§1b (candidata al mapa de canales que mienten, edición 18):** *un handoff que describe un layout sin haberlo visto es un plan de errores con calendario. La regla de la casa — grep al consumidor antes de parchear — aplica también a la documentación: `ls` y `cat` antes de escribir una sola línea de misión.*

---

## 2. La misión B01 (ejecutada)

**Equilibrar la vertical worship: llevarla de 1 track (ES/Trap) a cobertura tri-idioma con géneros y temas diversos.**

Criterio de cierre definido en v1.0: worship ES-2, EN-1, PT-1, con regla de diversidad temática aplicada (cada track, un pasaje bíblico distinto) — **cumplido al pie de la letra**.

---

## 3. Lo ejecutado (ledger de la sesión B01)

| # | Commit | Contenido |
|---|---|---|
| 1 | `cbaac6d` | `EXAMPLE-WORSHIP-ENGLISH-POP-APPROVED.md` — "Lift My Eyes" (Pop EN, Salmo 121 + Sofonías 3:17, 102 bpm) |
| 2 | `099ea61` | `EXAMPLE-WORSHIP-PORTUGUESE-REVERENTE-APPROVED.md` — "Bondade e Misericórdia" (Hino PT, Salmo 23 Almeida, 72 bpm) |
| 3 | `2500514` | `EXAMPLE-WORSHIP-SPANISH-BALADA-APPROVED.md` — "Cada Mañana" (Balada ES, Lamentaciones 3:22-23 + Salmo 30 RV 1909, 86 bpm) |

**Estado final de la vertical worship: 4 tracks** — Trap ES (Daniel 3), Pop EN (Salmo 121), Hino PT (Salmo 23), Balada ES (Lamentaciones 3). Cuatro géneros, cuatro pasajes, tres idiomas, cero repetición temática — la regla x1/x2 de diversidad practicada desde el diseño.

**Protocolo usado por track (herencia de la casa):** molde v1.1.1 clonado del Trap ES canónico (secciones 1–6 idénticas en estructura); timeline `sections[]` contiguo 0→180 sin huecos; `watermark_id` determinista `{micro}:{album}:{track}:{lang}:{version}`; 5 filtros + checklist worship-v1 auto-aplicados con notas teológicas verso a verso; verificación estructural antes del commit (`wc -c`, `grep -c '^## '` = 7, `grep -ri "sermon"` = 0, `grep -n '"start_sec"' | wc -l` = 9); commits de un archivo con mensaje `feat(worship):`.

**Traducciones bíblicas usadas (dominio público exclusivamente):** RV 1909 (ES), Almeida (PT), y en EN citas breves del Salmo 121/ Sofonías 3:17 en paráfrasis litúrgica directa del texto hebreo-inglés estándar. El track ES evitó deliberadamente el himno "Great Is Thy Faithfulness" (Chisholm, con copyright) — obra original que cita la Biblia, no el himno.

---

## 4. Decisiones editoriales ABIERTAS (documentadas, no resueltas por decreto)

1. **`source_voice_owner` del Trap ES**: el canónico dice `Quantum Flux Group Holdings LLC`; los tres tracks B01 dicen `Ritmo Fuego Celestial AI LLC` conforme a la transferencia de titularidad del README (`a84c026`). Armonizar retroactivamente (commit de una línea + nota de versión) o dejar la divergencia documentada hasta F5 — decisión del mantenedor.
2. **Índice del corpus**: no existe. Propuesta para B02: crear `docs/examples/INDEX.md` (lista plana: archivo, vertical, idioma, género, track_id, estado doctrinal) — 20 líneas, cero mantenimiento automático hasta que exista generación en F2.
3. **Regla x1/x2 por escrito**: practicada esta sesión por diseño; falta su formalización como sección de LYRICS-GUIDELINES (propuesta: máximo 2 tracks por pasaje-obvio por idioma; los dos primeros de un idioma pueden compartir fundación, después diversificación obligatoria). Candidato a commit de B02.
4. **`-APPROVED` vs revisión real**: los tres tracks llevan bloques de revisión "approved" como EJEMPLOS DE REFERENCIA (mismo estatuto que el Trap ES canónico: "hasta contratar revisores, F5"). Ningún track es publication-ready: la publicación sigue supeditada a doble firma real (Pendientes 1-2-3).

---

## 5. Qué NO es la Serie B (reafirmado)

- No es la reliquia `pipeline/` del original — ya purgada de hecho (`3244c2b`, "la verdad viva vive en el pipeline").
- No es legal (Pendientes 1-2-3 siguen en el mantenedor: VOICE-CESSION, zh/hi, marca).
- No es publicación pública de los ejemplos: RTM y publication-ready son estados distintos; publication supeditada a cierre legal.
- No sustituye a la Serie A: el pipeline sigue su propia cola (acta 17 §8: R2, nocturno, billing, Node 24, .bak, PIPELINE-OPS, CA presupuestaria).

---

## 6. Estado al cierre de B01

| Item | Estado |
|---|---|
| Repositorio original | Reactivado como frente de contenido; cabeza `2500514` en origin/main |
| Corpus worship | **4 tracks** (ES-2, EN-1, PT-1) × 4 géneros × 4 pasajes — criterio B01 cumplido |
| Corpus total examples | 20 archivos `EXAMPLE-*.md` planos |
| Predicación 40-min ES | Ya existía (`EXAMPLE-PREACHING-JOB-40MIN-APPROVED.md`) — supuesto corregido en §1b |
| Índices | Inexistentes — creación propuesta para B02 |
| Legal (Pendientes 1-2-3) | Sin cambio — mantenedor |
| Pipeline (Serie A) | Cerrada s17 en verde (`2c56a07`, manifiesto `embedded`); cola §8 vigente |
| `ritmo-study` | En pausa con ADR 0004 — candidato natural a B02/B03 |

---

## 7. Cola de la sesión B02 (en orden)

1. 🟢 **Crear el índice del corpus** (`docs/examples/INDEX.md`): 20 líneas, un registro por ejemplo — la deuda estructural que el preflight destapó.
2. 🟢 **Formalizar la regla x1/x2** en LYRICS-GUIDELINES (sección + bump v1.3.0) — la regla ya existe en práctica; falta la letra.
3. 🟡 **Decisión editorial: `source_voice_owner` del Trap ES** (armonizar vs documentar).
4. 🟢 **Segundo track EN y PT de worship** (cobertura N2 mínima por idioma) o **apertura de `ritmo-study`** (primer ejemplo conforme ADR 0004) — decide el mantenedor la dirección.
5. 📝 Revisión de contradicciones documentales detectables ahora que el layout es conocido (ej. EXAMPLES-INDEX §2 referenciado en notas de plantilla del Trap ES — el índice que no existe; decidir en B02 si las notas de plantilla se corrigen o si el índice se crea y las notas vuelven a ser verdad).

---

## 8. Créditos y mea culpas

- Crédito al preflight de la casa: `ls`/`cat`/`find` antes de escribir evitaron comitear contenido contra un layout imaginario. La plantilla viva (Trap ES, 245 líneas) fue el molde exacto.
- Mea culpa principal: la v1.0 de este handoff describía un corpus que no existía (jerárquico, con índices, sin 40-min). Tres supuestos erróneos heredados de resúmenes de sesión, corregidos en §1b con el método de siempre: mirar el disco.
- Crédito al protocolo de tracks: tres commits de un archivo, cada uno con sus cuatro verificaciones estructurales, cero push roto, cero sorpresa en `git status`.

*Escrito al cierre de la Serie B01. El museo sigue intacto; la obra nueva ya canta en tres idiomas.*
