# EXAMPLES-INDEX.md — Índice de Ejemplos Aprobados
## Ritmo Fuego Celestial AI

**Versión:** 1.1.4
**Última actualización:** 2026-11-24
**Uso:** Referencia canónica del pipeline de generación, revisión y publicación. Cada ejemplo aquí listado APRUEBA de verdad sus propios filtros (los v1.0.0 de la conversación previa violaban sus tablas — fueron reemplazados).

---

## 1. Inventario REAL de ejemplos

> Regla anti-fantasma: esta lista solo incluye archivos que existen. Nada de coberturas aspiracionales presentadas como hechas.

### 1.1 Vertical Preaching (5)

| # | Archivo | Idioma | Nivel | Público | Duración | Nota |
|---|---|---|---|---|---|---|
| 1 | `docs/examples/EXAMPLE-PREACHING-APPROVED.md` | es | N1 | Adultos | 30 min | Base (Daniel 3) |
| 2 | `docs/examples/EXAMPLE-PREACHING-JOB-40MIN-APPROVED.md` | es | N1 | Adultos | 40 min | **Benchmark de peor caso** (Job 1-2, 42): rango alto de TTS, timeline validado contra schema |
| 3 | `docs/examples/EXAMPLE-PREACHING-ARABIC-APPROVED.md` | ar | **N2** | Familias | 25 min | Firmado contra acuerdo voluntario N2 + `maintainer_approval` |
| 4 | `docs/examples/EXAMPLE-PREACHING-CHILDREN-ENGLISH-APPROVED.md` | en | N1 | Niños 6-10 | 12 min | Adaptación simultánea público + idioma |
| 5 | `docs/examples/EXAMPLE-PREACHING-PORTUGUESE-APPROVED.md` | pt | N1 | Adultos | 25 min | Salmo 23; primer preaching N1 pt; timeline validado contra schema |

### 1.2 Vertical Meditation (9)

| # | Archivo | Idioma | Nivel | Público/Momento | Duración | Nota |
|---|---|---|---|---|---|---|
| 6 | `docs/examples/EXAMPLE-MEDITATION-APPROVED.md` | es | N1 | Adultos / dormir | 5 min | Base; silence_ratio 0.6 |
| 7 | `docs/examples/EXAMPLE-MEDITATION-MORNING-APPROVED.md` | es | N1 | Adultos / madrugar | 4 min | Variación de timeline; sin loop |
| 8 | `docs/examples/EXAMPLE-MEDITATION-CHILDREN-APPROVED.md` | es | N1 | Niños 4-8 / dormir | 3 min | silence_ratio 0.5; lenguaje sencillo |
| 9 | `docs/examples/EXAMPLE-MEDITATION-TEEN-APPROVED.md` | es | N1 | Adolescentes 13-18 | 5 min | `audience_note` con rigor extra (menores) |
| 10 | `docs/examples/EXAMPLE-MEDITATION-ENGLISH-APPROVED.md` | en | N1 | Adultos / noche | 5 min | — |
| 11 | `docs/examples/EXAMPLE-MEDITATION-PORTUGUESE-APPROVED.md` | pt | N1 | Adultos / dormir | 5 min | Cierra N1 de meditaciones 5/5 |
| 12 | `docs/examples/EXAMPLE-MEDITATION-HINDI-APPROVED.md` | hi | N1 | Adultos / noche | 5 min | Anexo con asesoría legal local obligatoria |
| 13 | `docs/examples/EXAMPLE-MEDITATION-MANDARIN-APPROVED.md` | zh | N1 | Adultos / noche | 5 min | — |
| 14 | `docs/examples/EXAMPLE-MEDITATION-ARABIC-APPROVED.md` | ar | **N2** | Adultos / noche | 5 min | Firmado contra acuerdo N2 (NO anexo N1) |

### 1.3 Vertical Worship (1)

| # | Archivo | Idioma | Nivel | Género | Duración | Nota |
|---|---|---|---|---|---|---|
| 15 | `docs/examples/EXAMPLE-WORSHIP-APPROVED.md` | es | N1 | Trap (piloto #1) | 3 min | Primer ejemplo worship; base Daniel 3 + Isaías 43:2; `hashes.video` poblado; desarrolla el fragmento aprobado de LYRICS-GUIDELINES §4 |

---

## 2. Qué certifica cada ejemplo

Todos los ejemplos de este índice comparten plantilla v1.1.x, que garantiza:

| Elemento | Requisito | Referencia |
|---|---|---|
| `watermark_id` | Determinista: `{micro}:{album}:{track}:{lang}:{version}` | ADR 0002 |
| `source_voice_owner` | `"Quantum Flux Group Holdings LLC"` | COMPLIANCE §2.2 |
| `linguistic_review` | Bloque estructurado (reviewer, fecha, contract_ref) | Anexo 5bis |
| `doctrinal_review` | Bloque estructurado (reviewer, fecha, scope, checklist_ref, result) — NO un booleano | Anexo 5bis + `legal/checklists/` |
| CTA | Al sitio + donaciones — sin apps inexistentes | — |
| Silencio (meditaciones) | ≥ 50% del total | `timeline.schema.json` |
| Fences Markdown | Válidos, sin residuo de chat | — |

---

## 3. Reglas del índice

1. **Naming:** nombres de archivo en inglés; la vertical de predicación es PREACHING en todos los nombres nuevos (VISION §6.11). Los archivos históricos con "SERMON" fueron renombrados a PREACHING — el término está abolido del proyecto.
2. **Anti-fantasma:** si un archivo no existe en disco, no se lista como hecho. Pendientes van a §4.
3. **Niveles:** N1 (es,en,pt,zh,hi — contratados, firman contra anexo) vs. N2 (ar,fr,ru,ja,de — voluntarios, firman contra acuerdo N2 + `maintainer_approval`). El árabe es N2: cualquier metadata árabe con `anexo_ref` N1 es un error.
4. **Cobertura completa:** cada ejemplo debe poder reproducirse de punta a punta por el pipeline y pasar todos sus propios filtros — si el ejemplo viola una regla que él mismo declara, no es un ejemplo aprobado.

---

## 4. Ejemplos pendientes (priorizados)

| Prioridad | Ejemplo faltante | Bloquea | Cobertura que cierra |
|---|---|---|---|
| 🔴 1 | Preaching zh / hi | Referencias N1 del MVP (F5) — **bloqueados por Pendiente 2 (asesoría legal)** | Preaching N1 4/5 |
| 🟡 2 | Meditación fr / ru / ja / de | N2 de Fase 6 | Meditation N2 1→5 |
| 🟡 3 | Preaching fr / ru / ja / de | N2 de Fase 6 | Preaching N2 1→5 |
| 🟢 4 | Worship en / pt / zh / hi (otros géneros piloto) | Referencias multilingües del pipeline de música (F6) | Worship N1 1→5 |

> Nota: preaching pt quedó cubierto el 2026-11-24 (fila 5). zh/hi dependen de resolución del Pendiente 2 (asesoría legal local + registro de marca).

---

## 5. Mapa de cobertura actual (instantánea 2026-11-24)

```
             es     en     pt     zh     hi     ar(N2)
Preaching    30+40  12min  25min  ⏳¹    ⏳¹    25min
Meditation   5x4²   5min   5min   5min   5min   5min
Worship      3min   ⏳     ⏳     ⏳     ⏳     ⏳
```
¹ Bloqueado por Pendiente 2 (asesoría legal zh/hi).
² Español tiene 4 variantes: base, madrugar, niños, teen.

---

**Versión:** 1.1.4
**Última actualización:** 2026-11-24
**Referencias:** ADR 0002 · VISION §9.5 · `legal/checklists/` · Anexos N1 / Acuerdo N2
