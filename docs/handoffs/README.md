# docs/handoffs/ — Archivo de Sesiones de Este Repo
## Ritmo Fuego Celestial AI

**Convención de este repo (corregida por errata, Serie B29+):** TODO handoff de este repo nace y vive en `docs/handoffs/` — jamás en la raíz del repo y jamás en una segunda carpeta. Una sola carpeta, prefijo por obra en el nombre, numeración independiente por serie:

| Prefijo | Serie | Numeración |
|---|---|---|
| `HANDOFF-ORIGINAL-B##` | sesiones de corpus/contenido | B01-B29 (la serie madre, cadena de hashes propia) |
| `HANDOFF-SHELL-S##` | shell global (ROADMAP F3.4) | S01, S02... numeración propia |
| `HANDOFF-MICRO-WORSHIP-##` | micro ritmo-worship (F3.1) | W01... |
| `HANDOFF-MICRO-PREACHING-##` | micro ritmo-preaching (F3.2) | P01... |
| `HANDOFF-MICRO-MEDITATION-##` | micro ritmo-meditation (F3.3) | M01... |
| `HANDOFF-MICRO-STUDY-##` | micro ritmo-study (F6.5) | ST01... |
| `SESSION-YYYY-MM-DD[-NN]` | sesiones de la era del repo unificado | archivo histórico |

**Errata embalsamada (no se reescribe, se registra):** este README cantó desde la sesión 16 que «la serie de actas continúa en el repo pipeline; actas nuevas NO van aquí» — mientras las series B16-B26 nacían aquí y las B27-B29 nacían extraviadas en la raíz del repo. La práctica real de la casa decidió: las actas de contenido de ESTE repo viven en ESTA carpeta. Las actas de SESIONES del repo pipeline viven en el repo pipeline (convención `SESSION-YYYY-MM-DD`), con su propia numeración y su propio índice — dos archivos históricos hermanos, no una serie migrada.

PIPELINE-OPS.md: la versión canónica vive ahora en el repo pipeline (docs/PIPELINE-OPS.md).

**Qué va en cada acta:** estado del repo al cierre (commits, archivos pendientes), decisiones tomadas, errores encontrados/corregidos, pendientes oficiales y hoja de ruta de continuación — ver `HANDOFF-ORIGINAL-B29.md` como plantilla de referencia de la serie madre.

**Reglas:**
1. Nunca sobreescribir un acta existente — la historia es append-only.
2. Cada handoff nuevo se escribe al CIERRE de la sesión y se commitea con su propio commit.
3. El handoff más reciente de cada serie es el punto de entrada de la siguiente sesión de esa serie; leer primero el más reciente de la propia serie.
4. Lo que ya está en VISION/ROADMAP/REVIEW-CHECKLIST no se duplica — cada acta referencia, no copia.
5. El grep-verify de cada serie canta contra SU carpeta única: contar cadáveres, secciones `##` y hashes SOLO contra `docs/handoffs/` de este repo.

## Índice de la serie madre (más reciente primero)

| Acta | Sesión | Resumen |
|---|---|---|
| B29 | 2026-12-10 | study-romans-07 PT + reconstrucción integral: la decimoséptima generación (el primer humo comiteado dos días) — parte 7 existe en es+en+pt |
| B28 | 2026-12-09 | study-romans-08 EN — EL HITO: serie completa 8/8 en es+en+pt; generaciones 15 y 16 (cinta fantasma + confesión-humo) |
| B27 | 2026-12-09 | study-romans-08 PT — cierre de serie 8/8 en pt; decimocuarta generación; ventana del maestro tomada |
| B26 | 2026-12-09 | study-romans-07 EN; decimotercera generación (cinta de memoria con llamadas fantasma) |

*(Índice completo de la serie madre en las propias actas — cada una cita su cierre y su cola siguiente. Las SESSION-* de la era unificada conservan su índice abajo.)*

## Índice SESSION-* (era del repo unificado, más reciente primero)

**Qué va en cada SESSION-*.md:** estado del repo al cierre (commits, archivos pendientes), decisiones tomadas, errores encontrados/corregidos, pendientes oficiales y hoja de ruta de continuación — ver `SESSION-2026-11-24.md` como plantilla de referencia.

**Reglas:**
1. Nunca sobreescribir un SESSION existente — la historia es append-only.
2. Cada handoff nuevo se escribe al CIERRE de la sesión y se commitea con su propio commit `feat(handoffs): SESSION-...`.
3. El handoff más reciente es el punto de entrada de la siguiente sesión; leer primero el más reciente, luego VISION → REVIEW-CHECKLIST.
4. Lo que ya está en VISION/ROADMAP/REVIEW-CHECKLIST no se duplica — cada SESSION referencia, no copia.

## Índice (más reciente primero)

| Fecha | Archivo | Resumen |
|---|---|---|
| 2026-12-02 | SESSION-2026-12-02-11.md | Migración al repo pipeline ejecutada (torch real activo). Parche mono 3D para AudioSeal. Cacería de la marca débil: runs 8-12, telemetría debug_pre_io/raw/delta (`d025368`); PCM_16 descartado, gain inerte; run 12 (delta_max) decide causa raíz. |
| 2026-11-26 | SESSION-2026-11-26-10.md | C2PA fail-open (ADR 0003) completo: c2pa.py + config + 17 tests (55 globales), smoke verde en Actions. Par EC P-256 de prueba fuera del repo. Lecciones: auto-import y acentos en strings asertados. |
| 2026-11-24 | SESSION-2026-11-24-09.md | derive.py (preview/instrumental, stdlib pura, 18 tests, triple criterio de cancelación) + esqueletos benchmark 40-min y retención derivados (auto-skip sin torch). 4 rechazos de toolcall: fatiga de aprobación -> llamadas atómicas. |
| 2026-11-24 | SESSION-2026-11-24-08.md | watermark.py (ADR 0002 §2.1, fail-closed, 20 tests) + track-state.js SQLite (7 tests) + bootstrap 12/12 repos. Rulesets BLOQUEADOS por plan (403 en privados): decisión de negocio documentada. |
| 2026-11-24 | SESSION-2026-11-24-07.md | Integración física del mantenedor: R2 activo (tier gratuito), bucket `ritmo-fuego-content` (ENAM), token S3 con scope solo al bucket, secrets R2 4/4 cargados y verificados en el repo pipeline. F2-código DESBLOQUEADO. Falta branch protection (rulesets en lote pendientes). Errores del proceso documentados (página equivocada de tokens, comentario inline en gh, TTL Forever). |
| 2026-11-24 | SESSION-2026-11-24-06.md | STAGING.md v1.1.0: flujo F1.7 con `source_hash` anti-drift (check como Action en el hijo), doble firma técnica en branch protection y publicación vía GitHub App. §6 refleja repos ya creados. F2-documentación listo; F2-código espera secrets R2 del mantenedor. |
| 2026-11-24 | SESSION-2026-11-24-05.md | Contraste A/B con dos dictámenes externos ciegos: convergencia estructural total con la arquitectura multi-repo. 3 ajustes adoptados vía ADR 0005 (doble firma = 2 identidades por hijo + regla 2 aprobaciones; `source_hash` anti-drift; GitHub App en vez de PAT). Cifra canónica: 13 repos. Scripts y README de docs/scripts v1.1.0. |
| 2026-11-24 | SESSION-2026-11-24-04.md | Mantenedor ejecutó F1.3-F1.5: 12/12 repos privados creados y verificados en GitHub (pipeline, staging maestro, 10 hijos). REVIEW-CHECKLIST actualizado (👻→✅ repo creado, contenido ⏳). Pasos manuales pendientes: branch protection ×12 + secrets R2 en pipeline. |
| 2026-11-24 | SESSION-2026-11-24-03.md | Sesión de verificación y cierre: pasos 6.2(a)/(b) del handoff -02 confirmados resueltos (commits `3501198`/`ea89bc6`), CI-equivalente local en verde (JSON + bash -n), pendientes físicos sin cambio. Cierre formal del corpus N1 ejecutable; siguiente acción = ejecución de scripts gh por el mantenedor. |
| 2026-11-24 | SESSION-2026-11-24-02.md | Sprint de contenido: 3 commits (worship 0→1, benchmark 40-min, preaching N1 pt). Corpus 12→15 ejemplos, todos validados contra sus schemas/checklists. EXAMPLES-INDEX v1.1.4 renumerado. Registro de errores de la sesión (fs_write truncado, duplicación de filas) y método anti-truncado documentado. |
| 2026-11-24 | SESSION-2026-11-24.md | Construcción de la base Fase 0 documental completa: 30 commits, corpus consolidado (12 ejemplos, 5 anexos, 3 contratos, 3 checklists), 77/82 archivos con contenido, gobernanza + docs operativos, Pendientes 1-2-3 oficiales. Solo quedan los 5 archivos del shell (F3). |
