# EXAMPLE-MEDITATION-APPROVED.md — Ejemplo de Meditación Aprobada (Español, Dormir)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-11-23
**Aplica a:** ritmo-meditation (30 idiomas, 3-7 min) — este ejemplo: 5 min, español, adultos, dormir
**Uso:** Referencia base del pipeline de meditación (silence_ratio 0.6, loop opcional).

---

## Metadata de la Meditación

    {
      "meditation_id": "dormir-salmos-001",
      "title": "Descanso en Salmos",
      "language": "es",
      "duration_min": 5,
      "text_base": "Salmo 4:8",
      "moment": "dormir",
      "audience": "adultos",
      "silence_ratio": 0.6,
      "voice_style": "susurro",
      "content_type": "meditation",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Quantum Flux Group Holdings LLC",
      "watermark_id": "ritmo-meditation:paz-vol-1:dormir-salmos-001:es:1.1.1",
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
        "audio": "sha256:b4e6d9f0c3e2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6",
        "video": null,
        "image": "sha256:d6f8e1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0"
      }
    }

---

## Meditación Completa (Español, 5 min)

[Ratio silencio/voz: 60% silencio, 40% voz]

[Intro Suave] (30 seg)
(Respira profundo...)
Bienvenido. Este es un momento para ti y para Dios.
Hoy vamos a descansar en Su paz.
(Silencio de 5 seg)

[Versículo 1] (20 seg)
"En paz me acostaré y así mismo dormiré,
porque solo tú, Señor, me haces vivir confiado." (Salmo 4:8)

[Silencio 1] (30 seg)

[Reflexión 1] (40 seg)
¿Qué te quita la paz hoy?
(Silencio de 10 seg)
Suéltalo. Él te sostiene.

[Silencio 2] (40 seg)

[Versículo 2] (20 seg)
"No temas, porque yo estoy contigo;
no desmayes, porque yo soy tu Dios." (Isaías 41:10)

[Silencio 3] (40 seg)

[Reflexión 2] (40 seg)
Descansa. Mañana hay esperanza.
(Silencio de 10 seg)
No estás solo.

[Silencio 4] (60 seg)

[Cierre Suave] (30 seg)
Duerme en paz. Él te cuida.
(Fade out de 10 seg)

[Disclaimer AI: Esta meditación es 100% generada por IA con revisión doctrinal humana.]
[Disclaimer teológico: Esta meditación es una reflexión basada en la Escritura; no reemplaza la autoridad pastoral local. Si atraviesas ansiedad o duelo, considera también acompañamiento profesional y pastoral.]
[CTA: Comparte esta meditación con quien necesite descanso. Visita ritmofuegocelestialai.com; si el proyecto te bendice, considera una donación voluntaria.]
[Ritmo Fuego Celestial AI]

---

## Timeline JSON para el Engine

    {
      "meditation_id": "dormir-salmos-001",
      "title": "Descanso en Salmos",
      "language": "es",
      "duration_sec": 300,
      "voice_style": "susurro",
      "silence_ratio": 0.6,
      "fade_out_sec": 10,
      "loop_optional": true,
      "audience": "adultos",
      "timeline": [
        { "timestamp": "00:00", "type": "fade_in", "duration_sec": 5 },
        { "timestamp": "00:05", "type": "voice", "text": "Respira profundo. Este es un momento para ti y para Dios.", "duration_sec": 8 },
        { "timestamp": "00:13", "type": "voice", "text": "Hoy vamos a descansar en Su paz.", "duration_sec": 5 },
        { "timestamp": "00:18", "type": "silence", "duration_sec": 5 },
        { "timestamp": "00:23", "type": "scripture", "text": "En paz me acostaré y así mismo dormiré, porque solo tú, Señor, me haces vivir confiado. Salmo 4:8.", "duration_sec": 15 },
        { "timestamp": "00:38", "type": "silence", "duration_sec": 30 },
        { "timestamp": "01:08", "type": "reflection", "text": "¿Qué te quita la paz hoy?", "duration_sec": 5 },
        { "timestamp": "01:13", "type": "silence", "duration_sec": 10 },
        { "timestamp": "01:23", "type": "voice", "text": "Suéltalo. Él te sostiene.", "duration_sec": 5 },
        { "timestamp": "01:28", "type": "silence", "duration_sec": 40 },
        { "timestamp": "02:08", "type": "scripture", "text": "No temas, porque yo estoy contigo; no desmayes, porque yo soy tu Dios. Isaías 41:10.", "duration_sec": 15 },
        { "timestamp": "02:23", "type": "silence", "duration_sec": 40 },
        { "timestamp": "03:03", "type": "reflection", "text": "Descansa. Mañana hay esperanza.", "duration_sec": 5 },
        { "timestamp": "03:08", "type": "silence", "duration_sec": 10 },
        { "timestamp": "03:18", "type": "voice", "text": "No estás solo.", "duration_sec": 3 },
        { "timestamp": "03:21", "type": "silence", "duration_sec": 60 },
        { "timestamp": "04:21", "type": "voice", "text": "Duerme en paz. Él te cuida.", "duration_sec": 5 },
        { "timestamp": "04:26", "type": "silence", "duration_sec": 24 },
        { "timestamp": "04:50", "type": "fade_out", "duration_sec": 10 },
        { "timestamp": "05:00", "type": "end" }
      ],
      "chapters": [
        { "title": "Intro", "timestamp": "00:00" },
        { "title": "Versículo 1", "timestamp": "00:23" },
        { "title": "Reflexión 1", "timestamp": "01:08" },
        { "title": "Versículo 2", "timestamp": "02:08" },
        { "title": "Reflexión 2", "timestamp": "03:03" },
        { "title": "Cierre", "timestamp": "04:21" }
      ]
    }

---

## Verificación de Silencio

| Tipo | Duración | Porcentaje |
|---|---|---|
| Voz (intro, versículos, reflexiones, cierre) | ~120 seg | 40% |
| Silencio (silencios 1-4, fade out) | ~180 seg | 60% |
| Total | 300 seg | 100% |

Ratio silencio/voz: 60% silencio, 40% voz. Cumple el mínimo de 50%.
