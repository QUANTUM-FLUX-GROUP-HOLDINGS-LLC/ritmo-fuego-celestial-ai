# EXAMPLE-MEDITATION-CHILDREN-APPROVED.md — Ejemplo de Meditación Infantil (Español, 4-8 años)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-11-23
**Aplica a:** ritmo-meditation — 3 min, español, niños 4-8, dormir
**Uso:** Referencia de adaptación de lenguaje, duración y ratio para público infantil.

---

## Metadata de la Meditación (Infantil)

    {
      "meditation_id": "dios-me-cuida-001-ninos",
      "title": "Dios me cuida",
      "series": "Meditaciones para niños",
      "language": "es",
      "duration_min": 3,
      "text_base": "Salmo 121:1-2",
      "moment": "dormir",
      "audience": "niños",
      "age_range": "4-8",
      "silence_ratio": 0.67,
      "voice_style": "suave_infantil",
      "content_type": "meditation",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Ritmo Fuego Celestial AI LLC",
      "watermark_id": "ritmo-meditation:ninos-vol-1:dios-me-cuida-001:es:1.1.1",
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
        "result": "approved",
        "audience_note": "Contenido para menores (4-8): rigor extra aplicado — lenguaje concreto, sin conceptos abstractos, sin imágenes que atemoricen."
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
        "video": null,
        "image": "sha256:b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3"
      }
    }

---

## Meditación Completa (Infantil, Español, 3 min)

[Público: Niños de 4 a 8 años]
[Ratio silencio/voz: 67% silencio, 33% voz]

[Intro Suave] (20 seg)
(Hola, amiguito...)
Respira profundo. ¿Estás listo para descansar?
Dios te ama mucho. Él está contigo.
(Silencio de 5 seg)

[Versículo 1] (15 seg)
"Levanto mis ojos a los montes;
¿de dónde vendrá mi socorro?
Mi socorro viene de Jehová." (Salmo 121:1-2)

[Silencio 1] (20 seg)

[Reflexión 1] (20 seg)
Dios te cuida como un pastor cuida a sus ovejitas.
(Silencio de 5 seg)
Él nunca duerme. Él siempre te mira.

[Silencio 2] (25 seg)

[Versículo 2] (15 seg)
"Jehová te guardará de todo mal;
él guardará tu alma." (Salmo 121:7)

[Silencio 3] (25 seg)

[Reflexión 2] (20 seg)
Cuando tengas miedo, recuerda:
Dios está contigo. No estás solo.
(Silencio de 5 seg)
Él te cuida siempre.

[Silencio 4] (30 seg)

[Cierre Suave] (20 seg)
Duerme tranquilo. Dios te cuida.
(Fade out de 10 seg)

[Disclaimer AI: Esta meditación es 100% generada por IA con revisión doctrinal humana.]
[Disclaimer teológico: Esta meditación es una reflexión basada en la Escritura; no reemplaza la autoridad pastoral local.]
[CTA: Comparte esta meditación con un amiguito. Visita ritmofuegocelestialai.com con tu familia; si el proyecto los bendice, consideren una donación voluntaria.]
[Ritmo Fuego Celestial AI]

---

## Cambios Aplicados para Público Infantil

| Elemento | Original (Adultos) | Adaptado (Niños) | Razón |
|---|---|---|---|
| Duración | 5 min | 3 min | Atención infantil limitada |
| Lenguaje | Teológico | Sencillo, concreto | Comprensión infantil |
| Metáforas | Pastor, ovejas | Pastor, ovejitas | Familiar para niños |
| Preguntas | "¿Qué te quita la paz?" | "Cuando tengas miedo..." | Conexión emocional |
| Tono | Susurro adulto | Susurro cálido infantil | Engagement infantil |
| Versículos | Salmo 4:8, Isaías 41:10 | Salmo 121:1-2, 121:7 | Más cortos y concretos |
| Ratio silencio/voz | 76% silencio | 67% silencio | Más voz para mantener atención |
| Cierre | "Duerme en paz" | "Duerme tranquilo. Dios te cuida." | Lenguaje infantil |

---

## Timeline JSON para el Engine

    {
      "meditation_id": "dios-me-cuida-001-ninos",
      "title": "Dios me cuida",
      "language": "es",
      "duration_sec": 190,
      "voice_style": "suave_infantil",
      "silence_ratio": 0.67,
      "fade_out_sec": 10,
      "loop_optional": true,
      "audience": "niños",
      "age_range": "4-8",
      "timeline": [
        { "timestamp": "00:00", "type": "fade_in", "duration_sec": 3 },
        { "timestamp": "00:03", "type": "voice", "text": "Hola, amiguito. Respira profundo. ¿Estás listo para descansar?", "duration_sec": 7 },
        { "timestamp": "00:10", "type": "voice", "text": "Dios te ama mucho. Él está contigo.", "duration_sec": 4 },
        { "timestamp": "00:14", "type": "silence", "duration_sec": 5 },
        { "timestamp": "00:19", "type": "scripture", "text": "Levanto mis ojos a los montes; ¿de dónde vendrá mi socorro? Mi socorro viene de Jehová. Salmo 121:1-2.", "duration_sec": 12 },
        { "timestamp": "00:31", "type": "silence", "duration_sec": 20 },
        { "timestamp": "00:51", "type": "reflection", "text": "Dios te cuida como un pastor cuida a sus ovejitas.", "duration_sec": 6 },
        { "timestamp": "00:57", "type": "silence", "duration_sec": 5 },
        { "timestamp": "01:02", "type": "voice", "text": "Él nunca duerme. Él siempre te mira.", "duration_sec": 5 },
        { "timestamp": "01:07", "type": "silence", "duration_sec": 25 },
        { "timestamp": "01:32", "type": "scripture", "text": "Jehová te guardará de todo mal; él guardará tu alma. Salmo 121:7.", "duration_sec": 10 },
        { "timestamp": "01:42", "type": "silence", "duration_sec": 25 },
        { "timestamp": "02:07", "type": "reflection", "text": "Cuando tengas miedo, recuerda: Dios está contigo. No estás solo.", "duration_sec": 8 },
        { "timestamp": "02:15", "type": "silence", "duration_sec": 5 },
        { "timestamp": "02:20", "type": "voice", "text": "Él te cuida siempre.", "duration_sec": 3 },
        { "timestamp": "02:23", "type": "silence", "duration_sec": 30 },
        { "timestamp": "02:53", "type": "voice", "text": "Duerme tranquilo. Dios te cuida.", "duration_sec": 5 },
        { "timestamp": "02:58", "type": "silence", "duration_sec": 2 },
        { "timestamp": "03:00", "type": "fade_out", "duration_sec": 10 },
        { "timestamp": "03:10", "type": "end" }
      ],
      "chapters": [
        { "title": "Intro", "timestamp": "00:00" },
        { "title": "Versículo 1", "timestamp": "00:19" },
        { "title": "Reflexión 1", "timestamp": "00:51" },
        { "title": "Versículo 2", "timestamp": "01:32" },
        { "title": "Reflexión 2", "timestamp": "02:07" },
        { "title": "Cierre", "timestamp": "02:53" }
      ]
    }

---

Verificación de silencio: voz ~63 seg (33%) / silencio ~127 seg (67%). Cumple el mínimo de 50%. Doctrinal review con `audience_note` de rigor extra por tratarse de menores.
