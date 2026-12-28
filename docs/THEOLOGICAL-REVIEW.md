# THEOLOGICAL-REVIEW.md — Los 5 Filtros de Revisión y la Doble Firma
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Aplica a:** las 4 verticales (preaching / meditation / worship / study).
**Justificación:** VISION §9.5 — "errores de matiz teológico introducidos por traducción IA son invisibles para un lingüista y letales para la comunidad objetivo. El badge 'AI' es transparencia, no escudo doctrinal."

---

## 1. Los 5 Filtros (en orden de evaluación)

### Filtro 1 — Teológico
La pieza es fiel a la Escritura que cita o inspira. La autoridad es el texto bíblico, nunca la herramienta ni el usuario. Prohibido: atribuir poder espiritual a la IA o la tecnología; doctrina denominacional disputada presentada como dogma universal.

### Filtro 2 — Humildad
La voz guía, testifica, enseña — no decreta. Prohibido: "yo te sano/salvo/libero/declaro". La fórmula correcta: "La Palabra dice...", "El Señor..."

### Filtro 3 — Plataforma
Prohibido: violencia gráfica o glorificada (incluidas onomatopeyas de armas), contenido sexual, blasfemia, ataques a personas/denominaciones/religiones, partidismo político, "flexing" materialista. Violencia narrativa bíblica solo referencial, nunca celebrada.

### Filtro 4 — Cultural
Metáforas naturales del idioma destino, no calcos del español. Términos bíblicos estándar de cada tradición lingüística. Respeto a la segunda persona culturalmente correcta (tú/usted/ustedes).

### Filtro 5 — Marca
Disclaimers AI + teológicos en cada pieza. CTA al sitio + donaciones — PROHIBIDO mencionar "la app" (no existe). El nombre del proyecto vive en metadata, no dentro del contenido espiritual.

---

## 2. Doble Firma por Idioma

```
Contenido generado por IA (PROMPT-*-MASTER)
        ↓ auto-chequeo programático (vocabulario, "app", schemas)
        ↓
Revisión LINGÜÍSTICA — aprueba el idioma
        firma: _meta.linguistic_review (via PR al repo hijo)
        ↓
Checkpoint DOCTRINAL — aprueba el contenido
        firma: _meta.doctrinal_review (checklist_ref por vertical)
        ↓
Merge del mantenedor = publicable
```

**Checklists por vertical** (`legal/checklists/`):
| Checklist | Cubre | Guardas especiales |
|---|---|---|
| `preaching-v1.md` | Predicaciones | Fidelidad expositiva, sin teodicia especulativa, niños sin material atemorizante |
| `meditation-v1.md` | Meditaciones | Sin promesas de curación, sin consejos médicos encubiertos, remisión a ayuda profesional |
| `worship-v1.md` | Letras | Cross-ref LYRICS-GUIDELINES; red flag "el poder de la AI..." PROHIBIDO |

**Quién firma:** Nivel 1 = contratado (puede cubrir ambos checkpoints si acredita perfil teológico; si no, segundo revisor pagado). Nivel 2 = voluntario + `maintainer_approval`. Nivel 3 = muestreo ≥ 5% tracks/idioma/semestre.

## 3. Ejemplos de aplicación (del corpus real)

| Caso | Filtro violado | Corrección aplicada |
|---|---|---|
| "el poder de la AI te detrona" | 1 (teológico) | La única agente espiritual es Dios: "Él detrona a mi orgullo" |
| "Dios destruirá tus demonios" (meditación niños) | 3 (plataforma) | "Dios disipa la oscuridad" |
| "Yo te digo que descanses" | 2 (humildad) | "La Palabra dice: descansa" |
| Metralleta / cuchillo / ¡Blam! | 3 (plataforma) | Prohibición de vocabulario en LYRICS-GUIDELINES §2 |
| "Descarga la app" | 5 (marca) | CTA al sitio + donaciones |

Estos casos provienen de la corrección real de los ejemplos v1.0.0 — quedan como material de entrenamiento del revisor.

## 4. Escalado y auditoría

- N3 con error grave en muestreo → idioma baja a revisión humana hasta corrección.
- Muestreo N3 documentado en reporte semestral (repo maestro).
- Auditoría trimestral de watermark es asunto de seguridad (SECURITY), no de doctrina — separadas.

---

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Licencia del contenido:** CC BY-NC-ND 4.0 + addendum anti-voz
