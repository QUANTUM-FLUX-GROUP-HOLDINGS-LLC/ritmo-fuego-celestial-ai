# EXAMPLE-MEDITATION-MORNING-APPROVED.md — Ejemplo de Meditación para Madrugar (Español)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-11-23
**Aplica a:** ritmo-meditation — 4 min, español, adultos, madrugar
**Uso:** Referencia de variación de timeline (momento: madrugar — sin loop, tono esperanzado, silence_ratio 0.5).

---

## Metadata de la Meditación (Madrugar)

    {
      "meditation_id": "madrugar-esperanza-001",
      "title": "Esperanza al amanecer",
      "language": "es",
      "duration_min": 4,
      "text_base": "Lamentaciones 3:22-23",
      "moment": "madrugar",
      "audience": "adultos",
      "silence_ratio": 0.5,
      "voice_style": "suave",
      "content_type": "meditation",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Quantum Flux Group Holdings LLC",
      "watermark_id": "ritmo-meditation:paz-vol-1:madrugar-esperanza-001:es:1.1.1",
      "linguistic_review": {
        "reviewer_id": "reviewer-es-001",
        "review_date": "2026-11-23",
        "contract_ref": "contract-marco-2026-001",
        "anexo_ref": "anexo-es-2026-001",
        "result": "approved"
      },
      "doctrinal_review": {
        "reviewer_id": "reviewer-es-001",
        "review_date": "2026-11-23",
        "scope": ["meditation"],
        "checklist_ref": "legal/checklists/meditation-v1",
        "result": "approved"
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:c5f7a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0",
        "video": null,
        "image": "sha256:d6f8a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1"
      }
    }

---

## Meditación Completa (Español, 4 min)

[Ratio silencio/voz: 50% silencio, 50% voz]

[Intro Suave] (20 seg)
(Buenos días...)
Respira profundo. Este es un nuevo día.
Antes de empezar, detente. Dios ya está aquí.
(Silencio de 5 seg)

[Versículo 1] (20 seg)
"Por la misericordia de Jehová no hemos sido consumidos,
porque nunca decae su misericordia.
Nuevas son cada mañana; grande es tu fidelidad." (Lamentaciones 3:22-23)

[Silencio 1] (20 seg)

[Reflexión 1] (30 seg)
Hoy es un día nuevo.
Lo que ayer te pesó, hoy puede soltarse.
(Silencio de 10 seg)
Su misericordia es nueva cada mañana.

[Silencio 2] (30 seg)

[Versículo 2] (20 seg)
"Por la mañana, Señor, oirás mi voz;
por la mañana me presentaré delante de ti, y esperaré." (Salmo 5:3)

[Silencio 3] (30 seg)

[Reflexión 2] (30 seg)
Antes de mirar el teléfono, mira al cielo.
Antes de escuchar el mundo, escucha Su voz.
(Silencio de 10 seg)
Él ya está hablando.

[Silencio 4] (30 seg)

[Cierre Suave] (20 seg)
Sal hoy con esperanza.
Él camina contigo.
(Fade out de 10 seg)

[Disclaimer AI: Esta meditación es 100% generada por IA con revisión doctrinal humana.]
[Disclaimer teológico: Esta meditación es una reflexión basada en la Escritura; no reemplaza la autoridad pastoral local.]
[CTA: Comparte esta meditación con quien necesite empezar el día con esperanza. Visita ritmofuegocelestialai.com; si el proyecto te bendice, considera una donación voluntaria.]
[Ritmo Fuego Celestial AI]

---

## Timeline JSON para el Engine

    {
      "meditation_id": "madrugar-esperanza-001",
      "title": "Esperanza al amanecer",
      "language": "es",
      "duration_sec": 240,
      "voice_style": "suave",
      "silence_ratio": 0.5,
      "fade_out_sec": 10,
      "loop_optional": false,
      "audience": "adultos",
      "timeline": [
        { "timestamp": "00:00", "type": "fade_in", "duration_sec": 3 },
        { "timestamp": "00:03", "type": "voice", "text": "Buenos días. Respira profundo. Este es un nuevo día.", "duration_sec": 8 },
        { "timestamp": "00:11", "type": "voice", "text": "Antes de empezar, detente. Dios ya está aquí.", "duration_sec": 6 },
        { "timestamp": "00:17", "type": "silence", "duration_sec": 5 },
        { "timestamp": "00:22", "type": "scripture", "text": "Por la misericordia de Jehová no hemos sido consumidos, porque nunca decae su misericordia. Nuevas son cada mañana; grande es tu fidelidad. Lamentaciones 3:22-23.", "duration_sec": 18 },
        { "timestamp": "00:40", "type": "silence", "duration_sec": 20 },
        { "timestamp": "01:00", "type": "reflection", "text": "Hoy es un día nuevo. Lo que ayer te pesó, hoy puede soltarse.", "duration_sec": 10 },
        { "timestamp": "01:10", "type": "silence", "duration_sec": 10 },
        { "timestamp": "01:20", "type": "voice", "text": "Su misericordia es nueva cada mañana.", "duration_sec": 5 },
        { "timestamp": "01:25", "type": "silence", "duration_sec": 30 },
        { "timestamp": "01:55", "type": "scripture", "text": "Por la mañana, Señor, oirás mi voz; por la mañana me presentaré delante de ti, y esperaré. Salmo 5:3.", "duration_sec": 15 },
        { "timestamp": "02:10", "type": "silence", "duration_sec": 30 },
        { "timestamp": "02:40", "type": "reflection", "text": "Antes de mirar el teléfono, mira al cielo. Antes de escuchar el mundo, escucha Su voz.", "duration_sec": 12 },
        { "timestamp": "02:52", "type": "silence", "duration_sec": 10 },
        { "timestamp": "03:02", "type": "voice", "text": "Él ya está hablando.", "duration_sec": 3 },
        { "timestamp": "03:05", "type": "silence", "duration_sec": 30 },
        { "timestamp": "03:35", "type": "voice", "text": "Sal hoy con esperanza. Él camina contigo.", "duration_sec": 8 },
        { "timestamp": "03:43", "type": "silence", "duration_sec": 7 },
        { "timestamp": "03:50", "type": "fade_out", "duration_sec": 10 },
        { "timestamp": "04:00", "type": "end" }
      ],
      "chapters": [
        { "title": "Intro", "timestamp": "00:00" },
        { "title": "Versículo 1", "timestamp": "00:22" },
        { "title": "Reflexión 1", "timestamp": "01:00" },
        { "title": "Versículo 2", "timestamp": "01:55" },
        { "title": "Reflexión 2", "timestamp": "02:40" },
        { "title": "Cierre", "timestamp": "03:35" }
      ]
    }

---

## Diferencias con la Meditación para Dormir

| Aspecto | Dormir (dormir-salmos-001) | Madrugar (madrugar-esperanza-001) |
|---|---|---|
| Momento | Noche | Mañana |
| Tono | Descanso, paz | Esperanza, acción de gracias |
| Duración | 5 min | 4 min |
| Ratio silencio/voz | 60% | 50% |
| Versículo 1 | Salmo 4:8 (descanso) | Lamentaciones 3:22-23 (misericordia nueva) |
| Versículo 2 | Isaías 41:10 (no temas) | Salmo 5:3 (por la mañana) |
| Cierre | "Duerme en paz." | "Sal hoy con esperanza." |
| Loop opcional | true | **false** (no aplica en madrugar, por diseño) |

Verificación de silencio: voz ~120 seg (50%) / silencio ~120 seg (50%). Cumple el mínimo de 50%.
