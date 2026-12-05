# EXAMPLE-WORSHIP-PORTUGUESE-REVERENTE-APPROVED.md — Ejemplo de Worship Aprobado (Português, Reverente/Hino, 3 min)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-12-05
**Aplica a:** ritmo-worship (52 géneros) — este ejemplo: 3 min, portugués (pt-BR), adultos, género Reverente/Hino (piloto de idioma PT, tercer track de la vertical)
**Uso:** Referencia del pipeline de música (F2.1): letra, timeline con timestamps, `hashes.video`. Plantilla v1.1.x compartida con los demás ejemplos aprobados.
**Base bíblica:** Salmo 23 (o Senhor é o pastor — tradução João Ferreira de Almeida, dominio público) + Salmo 23:6 como clímax del bridge.
**Origen:** track original conforme a LYRICS-GUIDELINES; desarrolla cobertura PT de la vertical worship (Serie B01).

---

## 1. Metadata del Track

    {
      "track_id": "hino-vol-1-001-pt",
      "title": "Bondade e Misericórdia",
      "album": "fuego-vol-1",
      "language": "pt",
      "genre": "Reverente/Hino",
      "duration_sec": 180,
      "duration_min": 3,
      "audience": "adultos",
      "tempo_bpm": 72,
      "tone": "Reverente, himnódico moderno, gratidão serena",
      "text_base": "Salmo 23",
      "content_type": "worship",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Ritmo Fuego Celestial AI LLC",
      "watermark_id": "ritmo-worship:fuego-vol-1:hino-vol-1-001:pt:1.1.1",
      "linguistic_review": {
        "reviewer_id": "reviewer-pt-001",
        "review_date": "2026-12-05",
        "contract_ref": "contract-marco-2026-001",
        "anexo_ref": "anexo-pt-2026-001",
        "result": "approved"
      },
      "doctrinal_review": {
        "reviewer_id": "reviewer-pt-001",
        "review_date": "2026-12-05",
        "scope": ["worship"],
        "checklist_ref": "legal/checklists/worship-v1",
        "exceptions": [],
        "result": "approved"
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:7c1e3a5b9d0f2c4e6a8b0d2f4c6e8a1b3d5f7c9e1a3b5d7f9c1e3a5b7d9f1c3e",
        "video": "sha256:2f4a6c8e0b2d4f6a8c0e2b4d6f8a1c3e5b7d9f1a3c5e7b9d1f3a5c7e9b1d3f5",
        "image": "sha256:e5b7d9f1a3c5e7b9d1f3a5c7e9b1d3f5a7c9e1b3d5f7a9c1e3b5d7f9a1c3e5"
      }
    }

Notas de plantilla:

- `hashes.video` **poblado** (no `null`): la vertical worship exige el trío audio/video/image (convención del corpus).
- `album` requerido en worship; entra en el `watermark_id` con formato `{micro}:{album}:{track}:{lang}:{version}` (ADR 0002).
- Los hashes ilustran el formato `sha256:` + 64 hex; los reales se calculan sobre los archivos finales en F2 (voz aún no firmada — Pendiente 1).
- Los bloques de revisión documentan la condición de publicación (doble firma, N1/N2); ejemplo de referencia hasta contratar revisores (F5).
- `source_voice_owner`: Ritmo Fuego Celestial AI LLC (armonizado con el ejemplo EN de la Serie B01; el Trap ES original queda como decisión editorial pendiente).

---

## 2. Letra Completa (Português, Reverente/Hino, 3 min)

```
[intro]
(órgão suave com cordas, um leve pad sacro crescendo)

[verse 1]
O Senhor é o meu pastor, (Salmo 23:1)
e nada me faltará.
Em verdes pastos me faz repousar,
às águas tranquilas me conduz. (Salmo 23:2)

[pre-chorus]
Refrigera a minha alma, (Salmo 23:3)
guia-me por caminhos de justiça
pelo amor do Seu nome. (Salmo 23:3)

[chorus]
Bondade e misericórdia me seguirão
todos os dias da minha vida. (Salmo 23:6)
Tu és o meu pastor, eu não temerei,
na Tua casa habitarei para sempre.

[verse 2]
Ainda que eu ande pelo vale
da sombra e da morte, (Salmo 23:4)
nenhum mal temerei, pois Tu estás comigo,
a Tua vara e o Teu cajado me consolam. (Salmo 23:4)
Preparas uma mesa diante de mim, (Salmo 23:5)
o meu cálice transborda. (Salmo 23:5)

[pre-chorus 2]
Refrigera a minha alma, (Salmo 23:3)
guia-me por caminhos de justiça
pelo amor do Seu nome. (Salmo 23:3)

[chorus]
Bondade e misericórdia me seguirão
todos os dias da minha vida. (Salmo 23:6)
Tu és o meu pastor, eu não temerei,
na Tua casa habitarei para sempre.

[bridge]
Certo que a Tua bondade
perseguirá os meus dias, (Salmo 23:6)
e na Tua casa, ó Senhor,
habitarei pelos séculos, sem fim. (Salmo 23:6)

[outro]
(órgão sustentado, dinâmica diminuindo)
O Senhor é o meu pastor...
e nada me faltará. (fade)
```

---

## 3. Timeline JSON para el Engine

Shape según LYRICS-GUIDELINES §3 (`sections[]` con `type`, `start_sec`, `end_sec`, `text`). Tipos válidos: `intro`, `verse`, `pre-chorus`, `chorus`, `bridge`, `outro`.

    {
      "track_id": "hino-vol-1-001-pt",
      "title": "Bondade e Misericórdia",
      "album": "fuego-vol-1",
      "language": "pt",
      "genre": "Reverente/Hino",
      "duration_sec": 180,
      "tempo_bpm": 72,
      "text_base": "Salmo 23",
      "sections": [
        {
          "type": "intro",
          "start_sec": 0,
          "end_sec": 8,
          "text": ""
        },
        {
          "type": "verse",
          "start_sec": 8,
          "end_sec": 36,
          "text": "O Senhor é o meu pastor, (Salmo 23:1) / e nada me faltará. / Em verdes pastos me faz repousar, / às águas tranquilas me conduz. (Salmo 23:2)"
        },
        {
          "type": "pre-chorus",
          "start_sec": 36,
          "end_sec": 48,
          "text": "Refrigera a minha alma, (Salmo 23:3) / guia-me por caminhos de justiça / pelo amor do Seu nome. (Salmo 23:3)"
        },
        {
          "type": "chorus",
          "start_sec": 48,
          "end_sec": 80,
          "text": "Bondade e misericórdia me seguirão / todos os dias da minha vida. (Salmo 23:6) / Tu és o meu pastor, eu não temerei, / na Tua casa habitarei para sempre."
        },
        {
          "type": "verse",
          "start_sec": 80,
          "end_sec": 108,
          "text": "Ainda que eu ande pelo vale / da sombra e da morte, (Salmo 23:4) / nenhum mal temerei, pois Tu estás comigo, / a Tua vara e o Teu cajado me consolam. (Salmo 23:4) / Preparas uma mesa diante de mim, (Salmo 23:5) / o meu cálice transborda. (Salmo 23:5)"
        },
        {
          "type": "pre-chorus",
          "start_sec": 108,
          "end_sec": 120,
          "text": "Refrigera a minha alma, (Salmo 23:3) / guia-me por caminhos de justiça / pelo amor do Seu nome. (Salmo 23:3)"
        },
        {
          "type": "chorus",
          "start_sec": 120,
          "end_sec": 152,
          "text": "Bondade e misericórdia me seguirão / todos os dias da minha vida. (Salmo 23:6) / Tu és o meu pastor, eu não temerei, / na Tua casa habitarei para sempre."
        },
        {
          "type": "bridge",
          "start_sec": 152,
          "end_sec": 170,
          "text": "Certo que a Tua bondade / perseguirá os meus dias, (Salmo 23:6) / e na Tua casa, ó Senhor, / habitarei pelos séculos, sem fim. (Salmo 23:6)"
        },
        {
          "type": "outro",
          "start_sec": 170,
          "end_sec": 180,
          "text": "O Senhor é o meu pastor... / e nada me faltará. (fade)"
        }
      ]
    }

---

## 4. Verificación de Duración

| Sección | Inicio (s) | Fin (s) | Duración (s) |
|---|---|---|---|
| intro | 0 | 8 | 8 |
| verse 1 | 8 | 36 | 28 |
| pre-chorus | 36 | 48 | 12 |
| chorus | 48 | 80 | 32 |
| verse 2 | 80 | 108 | 28 |
| pre-chorus 2 | 108 | 120 | 12 |
| chorus | 120 | 152 | 32 |
| bridge | 152 | 170 | 18 |
| outro | 170 | 180 | 10 |
| **Total** | — | — | **180** |

Las secciones son contiguas (0→180 sin huecos ni solapes) y suman exactamente `duration_sec: 180` = 3 min, dentro del rango 2-5 min del checklist worship-v1 §5.

---

## 5. Autoevaluación — 5 Filtros de LYRICS-GUIDELINES

| Filtro | Estado | Nota |
|---|---|---|
| 1. Teológico | ✅ | Salmo 23 fiel verso a verso: pastor e nada faltará (23:1), verdes pastos e águas tranquilas (23:2), refrigera a alma e justiça (23:3), vale da sombra sem temor com vara/cajado (23:4), mesa e cálice transbordante (23:5), bondade e misericórdia todos os dias e casa do Senhor (23:6). Citas según la traducción João Ferreira de Almeida (dominio público). El único agente espiritual con poder es Deus. |
| 2. Humildad | ✅ | La voz testifica dependencia y gratitud; jamás decreta bendición sobre otros. Todo sujeto de acción pastoral es o Senhor. |
| 3. Plataforma | ✅ | Sin violencia, sin contenido sexual, sin ataque a personas/denominaciones, sin partidismo, sin materialismo. La imagen del "vale da sombra" es narrativa bíblica referencial. |
| 4. Cultural | ✅ | Portugués brasileño con registro himnódico moderno (vocabulario de la Almeida reconocible, sintaxis litúrgica natural en pt-BR), diferenciación clara del pop-EN en tempo (72 vs 102) y vocabulario; sin calcos del español ni del inglés. |
| 5. Marca | ✅ | Disclaimer AI solo en metadata (`ai_disclosure`), no en la letra. Sin "app", sin nombre del proyecto, sin CTA dentro de la letra. |

Checklist doctrinal worship-v1 (auto-aplicado como ejemplo de referencia):

- §1 Fidelidad: las alusiones (pastor, pastos, águas, val, mesa, cálice, bondade/misericórdia, casa do Senhor) no contradicen su fuente; sin ocultismo ni cosmología ajena. ✅
- §2 Ortodoxia: dirigida a Dios/a cerca de Dios; sin deificar herramienta, experiencia ni artista. ✅
- §3 Humildad/transparencia: el "vale da sombra" es voz genérica ejemplarizante dentro del Salmo, no simula biografía personal; sin promesas garantizadas, sin manipulación por miedo. ✅
- §4 Idioma: portugués nativo con métrica himnódica; el ritmo no deforma el sentido teológico. ✅
- §5 Plataforma: sin vocabulario prohibido; estética del hino reverente al servicio del contenido; 3 min dentro de 2-5. ✅

---

## 6. Notas de Producción (pipeline F2, post-firma Pendiente 1)

1. Generación de audio con voz sintética propietaria (`source_voice_owner`).
2. Auto-check programático de vocabulario prohibido (LYRICS-GUIDELINES §2) + detección de "app" en el texto.
3. Watermark AudioSeal fail-closed sobre WAV antes de MP3; `watermark_id` determinista (ADR 0002).
4. C2PA Content Credentials fail-open (ADR 0003 — flujo ya probado end-to-end, acta 17).
5. Cálculo real de `hashes.audio` / `hashes.video` / `hashes.image` y commit de metadata al repo público.
6. CTA real (sitio + donaciones Ko-fi/BMAC) en la ficha del track, nunca en la letra.

---

**Versión:** 1.1.1
**Cambios vs n/a:** primer ejemplo de worship en portugués (cobertura 0→1 del idioma en la vertical; tercer track de worship: Trap ES + Pop EN + Hino PT). Track original conforme a LYRICS-GUIDELINES con Salmo 23 (traducción Almeida, dominio público), timeline `sections[]` (shape §3), `hashes.video` poblado y autoevaluación de los 5 filtros + checklist worship-v1. Tema deliberadamente distinto a los tracks ES (Daniel 3) y EN (Salmo 121), conforme a la regla de diversidad temática.
