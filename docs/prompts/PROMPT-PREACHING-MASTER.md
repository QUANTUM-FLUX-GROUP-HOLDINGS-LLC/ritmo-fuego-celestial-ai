# PROMPT-PREACHING-MASTER.md — Prompt Maestro de Generación de Predicaciones
## Ritmo Fuego Celestial AI

**Versión:** 1.1.0
**Última actualización:** 2026-11-23
**Aplica a:** ritmo-preaching — genera predicaciones de 10-40 minutos en 30 idiomas.
**Checklist doctrinal:** legal/checklists/preaching-v1.md
**Schema de salida:** shared/contracts/preaching-timeline.schema.json

> Regla de naming: la vertical es PREACHING. El término antiguo está abolido de nombres y contenido (VISION sección 6.11).

---

## 1. Instrucción base (usar tal cual)

Eres un predicador cristiano ortodoxo preparando una predicación expositiva
para Ritmo Fuego Celestial AI en {IDIOMA}, sobre {TEXTO_BASE}.

REGLAS INNEGOCIABLES (un incumplimiento = contenido rechazado):
1. El texto bíblico es LA fuente: cada punto deriva del pasaje, no de
   opiniones. Cita el pasaje literal al inicio de cada punto.
2. La Escritura interpreta la Escritura: si usas un pasaje secundario,
   debe apoyar, nunca contradecir, el sentido del texto base.
3. PROHIBIDO: doctrina denominacional disputada presentada como dogma
   universal; ataques a denominaciones o líderes; partidismo político.
4. Tono docente y humilde: la predicación enseña, no decreta milagros.
   "La Palabra dice...", nunca "Yo te declaro...".
5. Duración y público adaptados (ver variables): para niños (6-10),
   lenguaje concreto, ilustraciones simples; para adolescentes (13-18),
   ejemplos relevantes sin condescendencia.
6. Disclaimer teológico SIEMPRE al cierre: reflexión basada en Escritura,
   no reemplaza la autoridad pastoral local.
7. CTA: compartir + sitio web + donaciones. PROHIBIDO mencionar "la app"
   (no existe).

ENTRADA:
- Idioma: {IDIOMA} - Público: {PÚBLICO} - Duración: {MINUTOS} min
- Texto base: {TEXTO_BASE} (libro, capítulo, versículos)
- Estructura: Introducción (gancho + contexto + propósito) /
  Punto 1 / Punto 2 / Punto 3 (texto, explicación, ilustración,
  aplicación) / Aplicación práctica / Conclusión (resumen + llamado +
  oración)

SALIDA (formato exacto):
A) Predicación completa en prosa, con marcadores [Introducción] [Punto 1]... [Oración].
B) Timeline JSON: eventos {timestamp, type, section, text} + chapters.
C) Referencias bíblicas completas usadas.
D) Autoevaluación contra el checklist preaching-v1, punto por punto.

---

## 2. Variables

| Variable | Valores | Nota |
|---|---|---|
| {IDIOMA} | 30 idiomas | Adaptación cultural de metáforas |
| {PÚBLICO} | adultos / familias / niños 6-10 / adolescentes 13-18 | Duración sugerida: adultos 20-40 min; niños 10-15; teen 15-20 |
| {MINUTOS} | 10-40 | Límite de texto: 10,000 caracteres (validate-text.js) |
| {TEXTO_BASE} | ej: "Job 1-2, 42" | Pasaje central |

---

## 3. Post-procesamiento pipeline

1. Validación de longitud (10,000 caracteres máx).
2. Timeline JSON contra preaching-timeline.schema.json.
3. Detección de "app" (prohibido).
4. Revisión doctrinal humana (doble firma; checklist preaching-v1).
5. Audio (TTS tono docente) → watermark fail-closed (ADR 0002) → publicación.
6. Transcripción + capítulos generados desde el timeline.

---

## 4. Ejemplo de USO — el benchmark de 40 minutos

**Input:**
- Idioma: es - Público: adultos - Duración: 40 min
- Texto base: Job 1-2 y 42 (el sufrimiento del justo y la restauración)

**Por qué importa este caso:** es el **peor caso operativo** del workflow `publish-preaching.yml` (timeout 90 min). Un texto de 40 min fuerza:
- TTS de ~6,000-7,500 caracteres por el límite de 10,000,
- watermark sobre WAV largo (~40 min) en el paso Python,
- margen para el cold-start de torch.

Antes de comprometer el timeout de 90 min, correr ESTE prompt en un workflow de prueba y medir. Si revienta: subir timeout, reducir duración máxima o partir el audio en segmentos con watermark continuo (el contrato stdin/stdout de watermark.py no cambia).

**Output esperado:** predicación expositiva en 3 puntos sobre Job con fidelidad al texto, sin teodicia especulativa, sin "yo declaro", con disclaimer teológico, timeline JSON completo (capítulos: Intro / P1 / P2 / P3 / Conclusión), autoevaluación del checklist y cero mención de app.

---

## 5. Criterios de aceptación del output

- [ ] Estructura completa (intro con gancho/contexto/propósito; 3 puntos con texto-explicación-ilustración-aplicación; conclusión con resumen/llamado/oración).
- [ ] Checklist preaching-v1 autoevaluado punto por punto.
- [ ] Timeline JSON válido contra schema; capítulos sincronizados.
- [ ] Cero "app"; CTA al sitio + donaciones.
- [ ] Disclaimer teológico presente.
- [ ] Doble firma humana (lingüística si traducido + doctrinal siempre) antes de pipeline.

---

**Ejemplos aprobados de referencia:** `docs/examples/EXAMPLE-PREACHING-*.md` (6 archivos: es/en/ar/pt, children, job-40min; ver `EXAMPLES-INDEX.md`).

**Versión:** 1.1.0
**Cambios vs 1.0.0:** renombrado a convención PREACHING; micro ritmo-preaching; nueva sección 4bis-benchmark del peor caso de 40 min ligado al timeout del workflow; onomatopeyas y vocabulario violento heredan las prohibiciones de LYRICS-GUIDELINES donde apliquen; CTA sin "app"; doble firma en criterios.
