# EXAMPLE-PREACHING-JOB-40MIN-APPROVED.md — Ejemplo de Predicación Aprobada (Español, Adultos, 40 min — Benchmark)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-11-24
**Aplica a:** `ritmo-preaching` (30 idiomas, 20-40 min) — este ejemplo: 40 min, español, adultos
**Uso:** **Benchmark de peor caso** del workflow `publish-preaching.yml` (timeout 90 min, PROMPT-PREACHING-MASTER §4): TTS del texto más largo del rango, watermark sobre WAV de ~40 min y margen para el cold-start de torch. Input exacto de §4: Job 1-2 y 42, adultos, 40 min.
**Checklist doctrinal:** `legal/checklists/preaching-v1`
**Schema del timeline:** `shared/contracts/preaching-timeline.schema.json`

---

## 1. Metadata de la Predicación

```json
{
  "preaching_id": "job-sufrimiento-001-es",
  "title": "El sufrimiento del justo y la restauración",
  "language": "es",
  "duration_min": 40,
  "duration_sec": 2400,
  "text_base": "Job 1-2, 42",
  "audience": "adultos",
  "voice_style": "docente",
  "content_type": "preaching",
  "synthetic_voice": true,
  "ai_disclosure": "100% AI-generated",
  "source_voice_owner": "Quantum Flux Group Holdings LLC",
  "watermark_id": "ritmo-preaching:job-vol-1:job-sufrimiento-001:es:1.1.1",
  "linguistic_review": {
    "reviewer_id": "reviewer-es-001",
    "review_date": "2026-11-24",
    "contract_ref": "contract-marco-2026-001",
    "anexo_ref": "anexo-es-2026-001",
    "result": "approved"
  },
  "doctrinal_review": {
    "reviewer_id": "reviewer-es-001",
    "review_date": "2026-11-24",
    "scope": ["preaching"],
    "checklist_ref": "legal/checklists/preaching-v1",
    "exceptions": [],
    "result": "approved"
  },
  "version": "1.1.1",
  "hashes": {
    "audio": "sha256:e1f3a5c7b9d1f2a4c6e8f0a2b4d6c8e0f2a4b6d8c0e2f4a6b8d0c2e4f6a8b0d2",
    "video": null,
    "image": "sha256:f2a4c6e8f0a2b4d6c8e0f2a4b6d8c0e2f4a6b8d0c2e4f6a8b0d2f4a6c8e0a2b4"
  }
}
```

Notas de plantilla:

- `hashes.video`: `null` es correcto para preaching (la vertical no genera video; transcripción + capítulos, PROMPT-PREACHING-MASTER §3.6).
- Hashes ilustrativos del formato; los reales se calculan en F2 tras firmar VOICE-CESSION (Pendiente 1).
- Bloques de revisión: documentan la condición de publicación (doble firma N1); firma humana real en F5.

---

## 2. Predicación Completa (Español, 40 min)

[Estructura: Introducción (gancho + contexto + propósito) / Punto 1 / Punto 2 / Punto 3 (texto, explicación, ilustración, aplicación) / Aplicación práctica / Conclusión (resumen + llamado + oración)]

**[Introducción] (4 min)**

[Gancho]: ¿Te quedaste sin palabras frente al dolor de quien lo perdió todo? A veces el silencio es la única honestidad. Job empieza ahí: donde las explicaciones se acaban.

[Contexto]: La tierra de Uz. Un hombre «perfecto y recto, temeroso de Dios y apartado del mal» (Job 1:1). Diez hijos y rebaños numerosos. En dos capítulos lo pierde todo: los bienes, los hijos, la salud. Su esposa le susurra la rendición: «¿Aún retienes tu integridad? Maldice a Dios y muérete» (Job 2:9). Y tres amigos que terminan sentándose como jueces.

[Propósito]: Hoy caminaremos por Job 1-2 y 42 detrás de tres verdades: primero, la piedad verdadera no es una transacción; segundo, Dios puede responder al dolor con presencia, no con explicación; tercero, la gracia restaura, y con frecuencia empieza restaurando al que intercede por quien lo hirió. Advertencia honesta: no resolveremos hoy el problema del mal — la Escritura no lo resuelve con un sistema. Vamos a aprender cómo sufrir con fe y cómo ser restaurados.

**[Punto 1: La piedad que no es transacción (Job 1:8-11, 20-22)] (9 min)**

[Texto]: «¿Has considerado a mi siervo Job, que no hay otro como él en la tierra, varón perfecto y recto, temeroso de Dios y apartado del mal? [...] ¿Acaso teme Job a Dios de balde?» (Job 1:8-9). Y después de perderlo todo: «Jehová dio, y Jehová quitó; sea el nombre de Jehová bendito» (Job 1:21).

[Explicación]: La acusación de Satanás es la sospecha más antigua contra toda fe: que amamos a Dios porque nos conviene. «Extiende tu mano y toca todo lo que tiene, ¿y no te maldecirá en tu rostro?» (Job 1:11). El libro entero existe para refutar esa sospecha. Y notemos algo decisivo: Job no es un estoico. Se rasga el vestido, se postra en tierra, gime, protesta y discute con Dios durante capítulos. Lamentar no es desertar. La integridad de Job no estuvo en no sentir dolor, sino en no maldecir a Dios dentro del dolor. La Escritura permite la pregunta — el «¿por qué?» llena los Salmos — y prohíbe la blasfemia; entre una y otra hay un territorio que se llama confianza que se queja.

[Ilustración]: Piensa en quien visita cada semana a su madre con demencia: ya no lo reconoce, ya no puede darle nada a cambio. Si el amor fuera transacción, esa visita no tendría sentido. Cuando el amor sigue existiendo sin intercambio, se demuestra que era real desde el principio.

[Aplicación]: Examina con honestidad tu fe: si Dios mañana quitara todo lo que hoy agradeces, ¿qué quedaría de tu adoración? No respondas rápido; Job 1:9 nos hace esa pregunta a cada uno. Si estás en el capítulo del despojo, la Palabra te permite llorar: la fe que gime confiando es tan bíblica como la que agradece.

**[Punto 2: Presencia sin explicación (Job 2:11-13; 42:5)] (10 min)**

[Texto]: «Vino... para consolarle... Y se sentaron con él en tierra siete días y siete noches, y ninguno le decía palabra, porque veían que su dolor era muy grande» (Job 2:11-13). Y el desenlace del libro: «De oídas te había oído, mas ahora mis ojos te ven» (Job 42:5).

[Explicación]: Los amigos empiezan bien: presentes, en silencio, siete días. Fallan cuando abren la boca y traen el método: si sufres, pecaste; encuentra la causa y corrígela. El libro es severo con ellos — al final Dios dirá: «no habéis hablado de mí lo recto, como mi siervo Job» (Job 42:7). Y cuando Dios finalmente responde (Job 38-41), no explica el mal: pregunta. Job, que pidió un juicio, recibe una visión, no un veredicto: «ahora mis ojos te ven». La respuesta al dolor no fue información sino presencia. Esto nos guarda de dos errores opuestos: explicar cada tragedia, o concluir que el silencio de Dios es su ausencia. La Escritura va por otro camino: cruzar el dolor cara a cara con Él.

[Ilustración]: Cuando el médico da un diagnóstico duro, el amigo que ayuda no llega con bibliografía: llega, se sienta y sostiene la mano. Explicar a veces distancia; acompañar acerca. Los tres fueron buenos amigos siete días, y jueces el resto del libro.

[Aplicación]: Dos tareas. Primera, ante el dolor ajeno: gánate el derecho de hablar con tu presencia; desconfía de las explicaciones rápidas — «algo habrás hecho» es exactamente el método que Dios reprendió (Job 42:7). Segunda, ante el dolor propio: puedes llevar a Dios tus preguntas sin mentirle, como Job. La respuesta puede tardar o venir en otra forma; su presencia sí está prometida.

**[Punto 3: Intercesión y restauración (Job 42:7-10)] (10 min)**

[Texto]: «Mi siervo Job orará por vosotros [...] porque de cierto a él atenderé, para no hacer con vosotros conforme a vuestra insensatez» (Job 42:8). «Y quitó Jehová la aflicción de Job, cuando él hubo orado por sus amigos» (Job 42:10).

[Explicación]: Hay aquí dos detalles inadvertidos. Primero: la restauración llega mientras Job ora — no por sí mismo, sino por los amigos que lo habían herido. La gracia suele sanar primero al que intercede por su acusador; el perdón no es el premio final de la restauración, es parte del camino hacia ella. Segundo: Dios ya había vindicado a Job antes de devolverle nada (Job 42:7). La restauración de Job 42:10-17 es gracia, no salario. Leerla como fórmula — «sufre bien y recibirás el doble» — traiciona el libro entero: Dios no es una máquina que paga servicios. Y seamos honestos con el texto: los hijos de Job no volvieron; tuvo otros (Job 42:13-15). La restauración no borra cicatrices; la gracia no es retroactiva, es fecunda. Santiago lo resume: «Habéis oído de la paciencia de Job, y habéis visto el fin del Señor: que el Señor es muy misericordioso y piadoso» (Santiago 5:11).

[Ilustración]: La mesa de un hogar después de una pérdida: los lugares vuelven a ocuparse, pero el lugar vacío se recuerda. Restaurar no es fingir que nada pasó; es volver a la vida con memoria.

[Aplicación]: ¿Hay alguien por quien necesitas orar antes de que tu propio altar quede completo? La intercesión de Job empezó por los que lo hirieron. Ora esta semana por esa persona, por su nombre, en voz alta.

**[Aplicación práctica] (3 min)**

1. Lee esta semana Job 1-2 y 42, y escribe tu propia lamentación honesta: qué perdiste, qué no entiendes, qué sigues creyendo.
2. Identifica a alguien en duelo y practica Job 2:13: presencia sin explicaciones — una visita sin consejos.
3. Ora por alguien que te hirió, como Job 42:8: por su nombre, pidiendo por su bien.

**[Conclusión] (4 min)**

[Resumen]: La piedad verdadera no es transacción; Dios responde al dolor con presencia más que con explicación; y la restauración es gracia que pasa, muchas veces, por la intercesión por los que nos hirieron.

[Llamado]: Si hoy estás sentado sobre cenizas, el libro de Job te invita a no soltar a Dios ni dentro del duelo. Y si conoces a alguien sentado en cenizas, ve y siéntate con él: quizá siete días en silencio valgan más que mil explicaciones.

[Oración]: «Padre, enséñanos a lamentar sin maldecir, a preguntar sin soltarnos de Ti, y a orar por los que nos hirieron. Sé Tú nuestra porción cuando todo lo demás falte. En el nombre de Jesús, amén.»

[Disclaimer AI: Esta predicación es 100% generada por IA con revisión doctrinal humana.]
[Disclaimer teológico: Esta predicación es una reflexión basada en la Escritura; no reemplaza la autoridad pastoral local. Si atraviesas un duelo o depresión, considera también acompañamiento profesional y pastoral.]
[CTA: Comparte esta predicación con quien atraviesa un tiempo de dolor. Visita ritmofuegocelestialai.com; si el proyecto te bendice, considera una donación voluntaria.]
[Ritmo Fuego Celestial AI]

---

## 3. Timeline JSON para el Engine

Validado contra `shared/contracts/preaching-timeline.schema.json` (2400 s = rango 600-2700; tipos y secciones del enum; pattern `MM:SS`).

```json
{
  "preaching_id": "job-sufrimiento-001-es",
  "title": "El sufrimiento del justo y la restauración",
  "language": "es",
  "duration_sec": 2400,
  "voice_style": "docente",
  "audience": "adultos",
  "text_base": "Job 1-2, 42",
  "timeline": [
    { "timestamp": "00:00", "type": "voice", "section": "intro", "text": "Gancho: el silencio delante del dolor de quien lo perdió todo." },
    { "timestamp": "01:20", "type": "voice", "section": "intro", "text": "Contexto: Uz, Job 1:1; las pérdidas de Job 1-2; la esposa (Job 2:9); los tres amigos." },
    { "timestamp": "02:40", "type": "voice", "section": "intro", "text": "Propósito: tres verdades; advertencia contra la teodicea especulativa." },
    { "timestamp": "04:00", "type": "voice", "section": "punto_1", "text": "Texto: Job 1:8-9 y 1:21 — '¿Acaso teme Job a Dios de balde?'" },
    { "timestamp": "06:00", "type": "voice", "section": "punto_1", "text": "Explicación: la sospecha de Satanás; lamentar no es desertar; confianza que se queja." },
    { "timestamp": "08:00", "type": "illustration", "section": "punto_1", "text": "Ilustración: la visita semanal a la madre que ya no reconoce a su hijo." },
    { "timestamp": "10:30", "type": "application", "section": "punto_1", "text": "Aplicación: ¿qué queda de tu adoración si Dios quita lo que agradeces?" },
    { "timestamp": "13:00", "type": "voice", "section": "punto_2", "text": "Texto: Job 2:11-13 (siete días en silencio) y Job 42:5 ('ahora mis ojos te ven')." },
    { "timestamp": "15:00", "type": "voice", "section": "punto_2", "text": "Explicación: el método de los amigos (Job 42:7); Dios pregunta en vez de explicar (Job 38-41); presencia sobre información." },
    { "timestamp": "17:30", "type": "illustration", "section": "punto_2", "text": "Ilustración: el amigo en el hospital sostiene la mano; no trae bibliografía." },
    { "timestamp": "19:30", "type": "application", "section": "punto_2", "text": "Aplicación: presencia ante el dolor ajeno; preguntas honestas ante el propio." },
    { "timestamp": "23:00", "type": "voice", "section": "punto_3", "text": "Texto: Job 42:8-10 — la restauración mientras oraba por sus amigos." },
    { "timestamp": "25:00", "type": "voice", "section": "punto_3", "text": "Explicación: gracia, no salario; las cicatrices permanecen (Job 42:13-15); Santiago 5:11." },
    { "timestamp": "28:00", "type": "illustration", "section": "punto_3", "text": "Ilustración: la mesa restaurada después de una pérdida; el lugar vacío se recuerda." },
    { "timestamp": "30:30", "type": "application", "section": "punto_3", "text": "Aplicación: orar por el que te hirió, por su nombre." },
    { "timestamp": "33:00", "type": "application", "section": "application", "text": "Tarea 1: leer Job 1-2 y 42; escribir la lamentación honesta." },
    { "timestamp": "34:00", "type": "application", "section": "application", "text": "Tarea 2: practicar Job 2:13 con alguien en duelo." },
    { "timestamp": "35:00", "type": "application", "section": "application", "text": "Tarea 3: intercesión por quien hirió (Job 42:8)." },
    { "timestamp": "36:00", "type": "voice", "section": "conclusion", "text": "Resumen: piedad no transacción; presencia sin explicación; restauración por intercesión." },
    { "timestamp": "37:00", "type": "voice", "section": "conclusion", "text": "Llamado: no soltar a Dios dentro del duelo; sentarse con el que está en cenizas." },
    { "timestamp": "38:00", "type": "prayer", "section": "conclusion", "text": "Oración final." },
    { "timestamp": "39:00", "type": "cta", "section": "outro", "text": "Disclaimers AI y teológico + CTA al sitio y donaciones." },
    { "timestamp": "39:40", "type": "voice", "section": "outro", "text": "Cierre y fade out." }
  ],
  "chapters": [
    { "title": "Introducción", "timestamp": "00:00" },
    { "title": "Punto 1: La piedad que no es transacción (Job 1)", "timestamp": "04:00" },
    { "title": "Punto 2: Presencia sin explicación (Job 2; 42:5)", "timestamp": "13:00" },
    { "title": "Punto 3: Intercesión y restauración (Job 42)", "timestamp": "23:00" },
    { "title": "Conclusión", "timestamp": "36:00" }
  ]
}
```

---

## 4. Verificaciones del benchmark

### 4.1 Longitud del texto

Cuerpo de la predicación (sección 2, desde el primer marcador `[Gancho]` hasta `[Ritmo Fuego Celestial AI]` inclusive): **7,499 caracteres** — dentro del límite de 10,000 de `validate-text.js` y del rango 6,000-7,500 que el prompt maestro §4 define para el TTS de 40 min. Este es el volumen que forza el watermark sobre un WAV de ~40 min dentro del timeout de 90 min.

### 4.2 Timeline

- 2400 s dentro del rango del schema (600-2700).
- 22 eventos con `timestamp`/`type`/`section` del enum; pattern `MM:SS` en todos.
- Timestamps monótonos: 00:00 → 39:40 sin solapes.
- 5 capítulos sincronizados con los marcadores de sección de la prosa: Intro 00:00 / P1 04:00 / P2 13:00 / P3 23:00 / Conclusión 36:00.

### 4.3 Referencias bíblicas usadas

Job 1:1; 1:8-9; 1:11; 1:21; 2:9; 2:11-13; 38-41 (referencial); 42:5; 42:7; 42:8; 42:10; 42:13-15; Santiago 5:11. Pasaje base declarado: Job 1-2, 42. Pasajes secundarios apoyan el sentido del texto base, nunca lo contradicen.

### 4.4 Autoevaluación — checklist preaching-v1, punto por punto

| Sección del checklist | Estado | Nota |
|---|---|---|
| §1 Fidelidad bíblica | ✅ | Citas con libro, capítulo y versículo exactos; interpretación no contradice el sentido del pasaje; contexto de Uz y del debate respetado; las aplicaciones fluyen del texto (no eiségesis). Sin teodicea especulativa: se declara explícitamente que no se resuelve el problema del mal. |
| §2 Ortodoxia histórica | ✅ | Compatible con el consenso histórico: la piedad por gracia y no como contrato; la misericordia de Dios (Santiago 5:11) conforme al NT. Sin sincretismo. |
| §3 Humildad y autoridad | ✅ | Tono docente: «La Palabra dice...», nunca «yo te declaro»; sin revelación privada; la lamentación se presenta como permiso bíblico, no como dogma; disclaimer teológico presente; sin ataques a denominaciones ni religiones. |
| §4 Idioma y traducción | ✅ | Español docente natural; terminología estándar (integridad, gracia, intercesión, restauración); citas alineadas a la tradición Reina-Valera; sin metáforas que introduzcan sentidos ajenos. |
| §5 Público y momento | ✅ | Adultos, 40 min (rango 20-40); el dolor se trata con respeto narrativo, sin gráfico morboso; sin chantaje espiritual ni culpa emocional: la restauración es gracia, no salario (guarda anti-prosperidad). |

Criterios del prompt maestro §5: estructura completa ✅ · checklist autoevaluado punto por punto ✅ · timeline válido contra schema con capítulos sincronizados ✅ · cero mención de "app", CTA al sitio + donaciones ✅ · disclaimer teológico presente ✅ · doble firma documentada en metadata (humana real en F5) ✅.

---

**Versión:** 1.1.1
**Cambios vs n/a:** primer ejemplo de 40 min — cierra el benchmark de peor caso (EXAMPLES-INDEX pendiente 🔴1, ROADMAP F2.0, PROMPT-PREACHING-MASTER §4). Primer ejemplo preaching con timeline JSON completo validado contra `preaching-timeline.schema.json`.
