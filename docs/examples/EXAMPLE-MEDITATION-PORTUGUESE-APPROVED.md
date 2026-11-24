# EXAMPLE-MEDITATION-PORTUGUESE-APPROVED.md — Exemplo de Meditação Aprovada (Português)
## Ritmo Fuego Celestial AI

**Versão:** 1.1.1
**Última atualização:** 2026-11-23
**Aplica a:** ritmo-meditation — 5 min, português, adultos, dormir (Nível 1)

---

## Metadata da Meditação (Português)

    {
      "meditation_id": "descanso-001-pt",
      "title": "Descanso na Presença Dele",
      "title_es": "Descanso en Su presencia",
      "language": "pt",
      "duration_min": 5,
      "text_base": "Salmo 4:8",
      "text_base_es": "Salmo 4:8",
      "moment": "dormir",
      "moment_es": "dormir",
      "audience": "adultos",
      "silence_ratio": 0.6,
      "voice_style": "sussurro",
      "content_type": "meditation",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Quantum Flux Group Holdings LLC",
      "watermark_id": "ritmo-meditation:paz-vol-1:descanso-001:pt:1.1.1",
      "linguistic_review": {
        "reviewer_id": "reviewer-pt-001",
        "review_date": "2026-11-23",
        "contract_ref": "contract-marco-2026-001",
        "anexo_ref": "anexo-pt-2026-001",
        "result": "approved"
      },
      "doctrinal_review": {
        "reviewer_id": "reviewer-pt-001",
        "review_date": "2026-11-23",
        "scope": ["meditation"],
        "checklist_ref": "legal/checklists/meditation-v1",
        "result": "approved"
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8",
        "video": null,
        "image": "sha256:c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9"
      }
    }

---

## Meditação Completa (Português, 5 min)

[Proporção silêncio/voz: 60% silêncio, 40% voz]

[Intro Suave] (30 seg)
(Respire fundo...)
Bem-vindo. Este é um momento para você e para Deus.
Hoje vamos descansar na paz dEle.
(Silêncio de 5 seg)

[Versículo 1] (20 seg)
"Em paz me deito e logo pego no sono,
porque só tu, Senhor, me fazes viver em segurança." (Salmo 4:8)

[Silêncio 1] (30 seg)

[Reflexão 1] (40 seg)
O que tira a tua paz hoje?
(Silêncio de 10 seg)
Entrega isso. Ele te sustenta.

[Silêncio 2] (40 seg)

[Versículo 2] (20 seg)
"Não temas, porque eu sou contigo;
não te assombres, porque eu sou o teu Deus." (Isaías 41:10)

[Silêncio 3] (40 seg)

[Reflexão 2] (40 seg)
Descansa. Amanhã há esperança.
(Silêncio de 10 seg)
Não estás só.

[Silêncio 4] (60 seg)

[Fecho Suave] (30 seg)
Dorme em paz. Ele cuida de ti.
(Fade out de 10 seg)

[Aviso de IA: Esta meditação é 100% gerada por IA com revisão doutrinária humana.]
[Aviso teológico: Esta meditação é uma reflexão baseada na Escritura; não substitui a autoridade pastoral local. Se atravessas ansiedade ou luto, considera também acompanhamento profissional e pastoral.]
[CTA: Partilha esta meditação com alguém que precise de descanso. Visita ritmofuegocelestialai.com; se o projeto te abençoa, considera uma doação voluntária.]
[Ritmo Fuego Celestial AI]

---

## Timeline JSON para o Engine

    {
      "meditation_id": "descanso-001-pt",
      "title": "Descanso na Presença Dele",
      "language": "pt",
      "duration_sec": 300,
      "voice_style": "sussurro",
      "silence_ratio": 0.6,
      "fade_out_sec": 10,
      "loop_optional": true,
      "audience": "adultos",
      "timeline": [
        { "timestamp": "00:00", "type": "fade_in", "duration_sec": 5 },
        { "timestamp": "00:05", "type": "voice", "text": "Respire fundo. Este é um momento para você e para Deus.", "duration_sec": 8 },
        { "timestamp": "00:13", "type": "voice", "text": "Hoje vamos descansar na paz dEle.", "duration_sec": 5 },
        { "timestamp": "00:18", "type": "silence", "duration_sec": 5 },
        { "timestamp": "00:23", "type": "scripture", "text": "Em paz me deito e logo pego no sono, porque só tu, Senhor, me fazes viver em segurança. Salmo 4:8.", "duration_sec": 15 },
        { "timestamp": "00:38", "type": "silence", "duration_sec": 30 },
        { "timestamp": "01:08", "type": "reflection", "text": "O que tira a tua paz hoje?", "duration_sec": 5 },
        { "timestamp": "01:13", "type": "silence", "duration_sec": 10 },
        { "timestamp": "01:23", "type": "voice", "text": "Entrega isso. Ele te sustenta.", "duration_sec": 5 },
        { "timestamp": "01:28", "type": "silence", "duration_sec": 40 },
        { "timestamp": "02:08", "type": "scripture", "text": "Não temas, porque eu sou contigo; não te assombres, porque eu sou o teu Deus. Isaías 41:10.", "duration_sec": 15 },
        { "timestamp": "02:23", "type": "silence", "duration_sec": 40 },
        { "timestamp": "03:03", "type": "reflection", "text": "Descansa. Amanhã há esperança.", "duration_sec": 5 },
        { "timestamp": "03:08", "type": "silence", "duration_sec": 10 },
        { "timestamp": "03:18", "type": "voice", "text": "Não estás só.", "duration_sec": 3 },
        { "timestamp": "03:21", "type": "silence", "duration_sec": 60 },
        { "timestamp": "04:21", "type": "voice", "text": "Dorme em paz. Ele cuida de ti.", "duration_sec": 5 },
        { "timestamp": "04:26", "type": "silence", "duration_sec": 24 },
        { "timestamp": "04:50", "type": "fade_out", "duration_sec": 10 },
        { "timestamp": "05:00", "type": "end" }
      ],
      "chapters": [
        { "title": "Intro", "timestamp": "00:00" },
        { "title": "Versículo 1", "timestamp": "00:23" },
        { "title": "Reflexão 1", "timestamp": "01:08" },
        { "title": "Versículo 2", "timestamp": "02:08" },
        { "title": "Reflexão 2", "timestamp": "03:03" },
        { "title": "Fecho", "timestamp": "04:21" }
      ]
    }

---

## Cambios Culturales (Adaptación Portugués)

| Elemento | Español | Português | Razón |
|---|---|---|---|
| "Duerme en paz" | — | "Dorme em paz" | Expresión natural |
| "Él te sostiene" | — | "Ele te sustenta" | Expresión natural |
| "Cierre Suave" | — | "Fecho Suave" | Lenguaje natural (no espanglish) |
| Referencias | Salmo/Isaías | Salmo/Isaías | Coinciden en portugués |

Verificación de silencio: voz ~120 seg (40%) / silencio ~180 seg (60%). Cumple el mínimo de 50%. Con este ejemplo, la cobertura Nivel 1 de meditaciones queda 5/5 (es, en, pt, zh, hi).
