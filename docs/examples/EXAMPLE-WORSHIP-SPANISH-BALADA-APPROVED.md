# EXAMPLE-WORSHIP-SPANISH-BALADA-APPROVED.md — Ejemplo de Worship Aprobado (Español, Balada, 3 min)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-12-05
**Aplica a:** ritmo-worship (52 géneros) — este ejemplo: 3 min, español, adultos, género Balada (segundo track ES de la vertical; cuarto track total: Trap ES + Pop EN + Hino PT + Balada ES)
**Uso:** Referencia del pipeline de música (F2.1): letra, timeline con timestamps, `hashes.video`. Plantilla v1.1.x compartida con los demás ejemplos aprobados.
**Base bíblica:** Lamentaciones 3:22-23 (misericordias nuevas cada mañana, grande fidelidad) + Salmo 30:5 (llanto por la noche, alegría por la mañana — bridge).
**Origen:** track original conforme a LYRICS-GUIDELINES; desarrolla cobertura ES de la vertical worship (Serie B01). Título deliberadamente distinto al himno "Great Is Thy Faithfulness" (Thomas Chisholm) — obra original, no paráfrasis del himno con copyright.

---

## 1. Metadata del Track

    {
      "track_id": "balada-vol-1-001-es",
      "title": "Cada Mañana",
      "album": "fuego-vol-1",
      "language": "es",
      "genre": "Balada",
      "duration_sec": 180,
      "duration_min": 3,
      "audience": "adultos",
      "tempo_bpm": 86,
      "tone": "Íntimo, agradecido, serenidad que amanece",
      "text_base": "Lamentaciones 3:22-23; Salmo 30:5",
      "content_type": "worship",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Ritmo Fuego Celestial AI LLC",
      "watermark_id": "ritmo-worship:fuego-vol-1:balada-vol-1-001:es:1.1.1",
      "linguistic_review": {
        "reviewer_id": "reviewer-es-001",
        "review_date": "2026-12-05",
        "contract_ref": "contract-marco-2026-001",
        "anexo_ref": "anexo-es-2026-001",
        "result": "approved"
      },
      "doctrinal_review": {
        "reviewer_id": "reviewer-es-001",
        "review_date": "2026-12-05",
        "scope": ["worship"],
        "checklist_ref": "legal/checklists/worship-v1",
        "exceptions": [],
        "result": "approved"
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:5d7f9b1c3e5a7c9e1b3d5f7a9c1e3b5d7f9a1c3e5b7d9f1a3c5e7b9d1f3a5c7e",
        "video": "sha256:0b2d4f6a8c0e2b4d6f8a1c3e5b7d9f1a3c5e7b9d1f3a5c7e9b1d3f5a7c9e1b3d",
        "image": "sha256:4f6a8c0e2b4d6f8a1c3e5b7d9f1a3c5e7b9d1f3a5c7e9b1d3f5a7c9e1b3d5f7"
      }
    }

Notas de plantilla:

- `hashes.video` **poblado** (no `null`): la vertical worship exige el trío audio/video/image (convención del corpus).
- `album` requerido en worship; entra en el `watermark_id` con formato `{micro}:{album}:{track}:{lang}:{version}` (ADR 0002).
- Los hashes ilustran el formato `sha256:` + 64 hex; los reales se calculan sobre los archivos finales en F2 (voz aún no firmada — Pendiente 1).
- Los bloques de revisión documentan la condición de publicación (doble firma, N1/N2); ejemplo de referencia hasta contratar revisores (F5).
- `source_voice_owner`: Ritmo Fuego Celestial AI LLC (armonizado con los ejemplos EN/PT de la Serie B01; el Trap ES original queda como decisión editorial pendiente).

---

## 2. Letra Completa (Español, Balada, 3 min)

```
[intro]
(piano íntimo, cuerzas suaves entrando, arpegio cálido)

[verse 1]
Por Tu misericordia no fuimos consumidos, (Lamentaciones 3:22)
Tu compasión jamás se acabó.
Nunca decayó Tu amor con los años,
cada amanecer lo escribe otra vez. (Lamentaciones 3:23)

[pre-chorus]
Aún si la noche fue larga,
si el llanto ocupó mi lugar, (Salmo 30:5)
Tú guardaste la alegría
para la hora de despertar.

[chorus]
Cada mañana son nuevas Tus misericordias, (Lamentaciones 3:23)
grande, Señor, es Tu fidelidad.
No hay sombra que dure para siempre
donde Tú decides amanecer.

[verse 2]
No por mi fuerza ni por mi historia,
solo por Tu bondad sigo aquí. (Lamentaciones 3:22)
Mi porción es Tu silencio fiel en la vigilia,
mi herencia, esperar en Ti en lo secreto.

[pre-chorus 2]
Aún si la noche fue larga,
si el llanto ocupó mi lugar, (Salmo 30:5)
Tú guardaste la alegría
para la hora de despertar.

[chorus]
Cada mañana son nuevas Tus misericordias, (Lamentaciones 3:23)
grande, Señor, es Tu fidelidad.
No hay sombra que dure para siempre
donde Tú decides amanecer.

[bridge]
Me has vestido de danza el duelo, (Salmo 30:11)
has cambiado mi lamento en canción.
Espera en Él, alma mía, (Salmo 42:5)
que Su amor no se durmió con el sol.

[outro]
(piano sostenido, dinámica descendiendo)
Cada mañana... nuevas, cada mañana...
(grande es Su fidelidad — fade)
```

---

## 3. Timeline JSON para el Engine

Shape según LYRICS-GUIDELINES §3 (`sections[]` con `type`, `start_sec`, `end_sec`, `text`). Tipos válidos: `intro`, `verse`, `pre-chorus`, `chorus`, `bridge`, `outro`.

    {
      "track_id": "balada-vol-1-001-es",
      "title": "Cada Mañana",
      "album": "fuego-vol-1",
      "language": "es",
      "genre": "Balada",
      "duration_sec": 180,
      "tempo_bpm": 86,
      "text_base": "Lamentaciones 3:22-23; Salmo 30:5",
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
          "text": "Por Tu misericordia no fuimos consumidos, (Lamentaciones 3:22) / Tu compasión jamás se acabó. / Nunca decayó Tu amor con los años, / cada amanecer lo escribe otra vez. (Lamentaciones 3:23)"
        },
        {
          "type": "pre-chorus",
          "start_sec": 36,
          "end_sec": 48,
          "text": "Aún si la noche fue larga, / si el llanto ocupó mi lugar, (Salmo 30:5) / Tú guardaste la alegría / para la hora de despertar."
        },
        {
          "type": "chorus",
          "start_sec": 48,
          "end_sec": 80,
          "text": "Cada mañana son nuevas Tus misericordias, (Lamentaciones 3:23) / grande, Señor, es Tu fidelidad. / No hay sombra que dure para siempre / donde Tú decides amanecer."
        },
        {
          "type": "verse",
          "start_sec": 80,
          "end_sec": 108,
          "text": "No por mi fuerza ni por mi historia, / solo por Tu bondad sigo aquí. (Lamentaciones 3:22) / Mi porción es Tu silencio fiel en la vigilia, / mi herencia, esperar en Ti en lo secreto."
        },
        {
          "type": "pre-chorus",
          "start_sec": 108,
          "end_sec": 120,
          "text": "Aún si la noche fue larga, / si el llanto ocupó mi lugar, (Salmo 30:5) / Tú guardaste la alegría / para la hora de despertar."
        },
        {
          "type": "chorus",
          "start_sec": 120,
          "end_sec": 152,
          "text": "Cada mañana son nuevas Tus misericordias, (Lamentaciones 3:23) / grande, Señor, es Tu fidelidad. / No hay sombra que dure para siempre / donde Tú decides amanecer."
        },
        {
          "type": "bridge",
          "start_sec": 152,
          "end_sec": 170,
          "text": "Me has vestido de danza el duelo, (Salmo 30:11) / has cambiado mi lamento en canción. / Espera en Él, alma mía, (Salmo 42:5) / que Su amor no se durmió con el sol."
        },
        {
          "type": "outro",
          "start_sec": 170,
          "end_sec": 180,
          "text": "Cada mañana... nuevas, cada mañana... (grande es Su fidelidad — fade)"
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
| 1. Teológico | ✅ | Lamentaciones 3:22-23 fiel: no consumidos por misericordia, compasión sin fin, misericordias nuevas cada mañana, grande fidelidad. Salmo 30:5/30:11 en pre-chorus y bridge: llanto de noche/alegría de mañana, duelo cambiado en danza — sin contradicción con la fuente. Salmo 42:5 como espera del alma. El único agente espiritual con poder es Dios. |
| 2. Humildad | ✅ | La voz testifica dependencia ("No por mi fuerza", "solo por Tu bondad sigo aquí") y espera; jamás decreta bendición sobre otros. Todo sujeto de acción renovadora es Dios. |
| 3. Plataforma | ✅ | Sin violencia, sin contenido sexual, sin ataque a personas/denominaciones, sin partidismo, sin materialismo. La imagen de la "noche larga" y el "amanecer" es narrativa bíblica referencial. |
| 4. Cultural | ✅ | Español nativo con registro de balada de adoración contemporánea (íntimo, segunda persona directa, vocabulario litúrgico natural en es), diferenciación clara del Trap ES en tempo (86 vs 140), registro y tema; sin calcos del inglés ni del portugués. |
| 5. Marca | ✅ | Disclaimer AI solo en metadata (`ai_disclosure`), no en la letra. Sin "app", sin nombre del proyecto, sin CTA dentro de la letra. Sin eco de letra ni título del himno "Great Is Thy Faithfulness" (Chisholm) — obra original que cita la Biblia, no el himno. |

Checklist doctrinal worship-v1 (auto-aplicado como ejemplo de referencia):

- §1 Fidelidad: las alusiones (misericordias nuevas, fidelidad grande, llanto/alegría, danza/duelo, espera del alma) no contradicen su fuente; sin ocultismo ni cosmología ajena. ✅
- §2 Ortodoxia: dirigida a Dios/a cerca de Dios; sin deificar herramienta, experiencia ni artista. ✅
- §3 Humildad/transparencia: la "noche larga" es voz genérica ejemplarizante dentro del lenguaje de Lamentaciones/Salmos, no simula biografía personal; sin promesas garantizadas, sin manipulación por miedo. ✅
- §4 Idioma: español nativo con métrica de balada; el ritmo no deforma el sentido teológico. ✅
- §5 Plataforma: sin vocabulario prohibido; estética de la balada al servicio del contenido; 3 min dentro de 2-5. ✅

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
**Cambios vs n/a:** segundo ejemplo de worship en español y cuarto de la vertical (cobertura: Trap ES + Balada ES + Pop EN + Hino PT — Serie B01 completa). Track original conforme a LYRICS-GUIDELINES con Lamentaciones 3:22-23 + Salmo 30 (Reina-Valera 1909, dominio público), timeline `sections[]` (shape §3), `hashes.video` poblado y autoevaluación de los 5 filtros + checklist worship-v1. Tema deliberadamente distinto a los tres anteriores (Daniel 3 / Salmo 121 / Salmo 23), conforme a la regla de diversidad temática.
