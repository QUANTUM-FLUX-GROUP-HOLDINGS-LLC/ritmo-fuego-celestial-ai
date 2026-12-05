# EXAMPLE-WORSHIP-ENGLISH-POP-APPROVED.md — Ejemplo de Worship Aprobado (English, Pop, 3 min)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-12-05
**Aplica a:** ritmo-worship (52 géneros) — este ejemplo: 3 min, inglés, adultos, género Pop (piloto de idioma EN, segundo track de la vertical)
**Uso:** Referencia del pipeline de música (F2.1): letra, timeline con timestamps, `hashes.video`. Plantilla v1.1.x compartida con los demás ejemplos aprobados.
**Base bíblica:** Salmo 121 (el Guardador que no duerme) + Sofonías 3:17 (bridge: Dios se goza con cánticos).
**Origen:** track original conforme a LYRICS-GUIDELINES; desarrolla cobertura EN de la vertical worship (Serie B01).

---

## 1. Metadata del Track

    {
      "track_id": "pop-vol-1-001-en",
      "title": "Lift My Eyes",
      "album": "fuego-vol-1",
      "language": "en",
      "genre": "Pop",
      "duration_sec": 180,
      "duration_min": 3,
      "audience": "adultos",
      "tempo_bpm": 102,
      "tone": "Caluroso, congregacional, confianza serena",
      "text_base": "Psalm 121; Zephaniah 3:17",
      "content_type": "worship",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Ritmo Fuego Celestial AI LLC",
      "watermark_id": "ritmo-worship:fuego-vol-1:pop-vol-1-001:en:1.1.1",
      "linguistic_review": {
        "reviewer_id": "reviewer-en-001",
        "review_date": "2026-12-05",
        "contract_ref": "contract-marco-2026-001",
        "anexo_ref": "anexo-en-2026-001",
        "result": "approved"
      },
      "doctrinal_review": {
        "reviewer_id": "reviewer-en-001",
        "review_date": "2026-12-05",
        "scope": ["worship"],
        "checklist_ref": "legal/checklists/worship-v1",
        "exceptions": [],
        "result": "approved"
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:3f9a1c7e5b2d4f6a8c0e1b3d5f7a9c2e4b6d8f0a2c4e6b8d0f2a4c6e8b0d2f4a",
        "video": "sha256:9e1d3b5f7a9c1e3d5b7f9a1c3e5b7d9f1a3c5e7b9d1f3a5c7e9b1d3f5a7c9e",
        "image": "sha256:6b2d8f0a4c6e8b1d3f5a7c9e1b3d5f7a9c1e3b5d7f9a1c3e5b7d9f1a3c5e7"
      }
    }

Notas de plantilla:

- `hashes.video` **poblado** (no `null`): la vertical worship exige el trío audio/video/image (convención del corpus).
- `album` requerido en worship; entra en el `watermark_id` con formato `{micro}:{album}:{track}:{lang}:{version}` (ADR 0002).
- Los hashes ilustran el formato `sha256:` + 64 hex; los reales se calculan sobre los archivos finales en F2 (voz aún no firmada — Pendiente 1).
- Los bloques de revisión documentan la condición de publicación (doble firma, N1/N2); ejemplo de referencia hasta contratar revisores (F5).
- `source_voice_owner`: Ritmo Fuego Celestial AI LLC, conforme a la transferencia de titularidad del README (commit `a84c026`); el ejemplo Trap ES (2026-11-24) aún lista Quantum Flux Group Holdings LLC y queda como decisión editorial si se armoniza retroactivamente.

---

## 2. Letra Completa (English, Pop, 3 min)

```
[intro]
(soft piano loop, warm pads swelling, light percussion entering)

[verse 1]
I lift my eyes up to the hills,
where does my help come from tonight? (Psalm 121:1)
When my feet are slipping, when my faith runs dry,
He will not let me be moved. (Psalm 121:3)

[pre-chorus]
He never sleeps, He never slumbers, (Psalm 121:4)
He is the shade at my right hand. (Psalm 121:5)

[chorus]
Keeper of my soul, watching my going out,
keeping my coming in, forever and now. (Psalm 121:8)
No sun will burn me, no moon will steal my night, (Psalm 121:6)
I lift my eyes, I lift my eyes to the Lord.

[verse 2]
Walking through the valley with the lights down low,
every shadow whispering what I already know:
I can't save myself, I've tried a thousand ways,
but the Maker of the heavens holds my days. (Psalm 121:2)

[pre-chorus 2]
He never sleeps, He never slumbers, (Psalm 121:4)
He is the shade at my right hand. (Psalm 121:5)

[chorus]
Keeper of my soul, watching my going out,
keeping my coming in, forever and now. (Psalm 121:8)
No sun will burn me, no moon will steal my night, (Psalm 121:6)
I lift my eyes, I lift my eyes to the Lord.

[bridge]
The Lord my God is in my midst, (Zephaniah 3:17)
a Warrior who saves, rejoicing over me with singing —
He quiets me with His love, (Zephaniah 3:17)
He turns my trembling into praise.

[outro]
I lift my eyes... where does my help come from?
My help comes from the Lord. (fade)
```

---

## 3. Timeline JSON para el Engine

Shape según LYRICS-GUIDELINES §3 (`sections[]` con `type`, `start_sec`, `end_sec`, `text`). Tipos válidos: `intro`, `verse`, `pre-chorus`, `chorus`, `bridge`, `outro`.

    {
      "track_id": "pop-vol-1-001-en",
      "title": "Lift My Eyes",
      "album": "fuego-vol-1",
      "language": "en",
      "genre": "Pop",
      "duration_sec": 180,
      "tempo_bpm": 102,
      "text_base": "Psalm 121; Zephaniah 3:17",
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
          "text": "I lift my eyes up to the hills, / where does my help come from tonight? (Psalm 121:1) / When my feet are slipping, when my faith runs dry, / He will not let me be moved. (Psalm 121:3)"
        },
        {
          "type": "pre-chorus",
          "start_sec": 36,
          "end_sec": 48,
          "text": "He never sleeps, He never slumbers, (Psalm 121:4) / He is the shade at my right hand. (Psalm 121:5)"
        },
        {
          "type": "chorus",
          "start_sec": 48,
          "end_sec": 80,
          "text": "Keeper of my soul, watching my going out, / keeping my coming in, forever and now. (Psalm 121:8) / No sun will burn me, no moon will steal my night, (Psalm 121:6) / I lift my eyes, I lift my eyes to the Lord."
        },
        {
          "type": "verse",
          "start_sec": 80,
          "end_sec": 108,
          "text": "Walking through the valley with the lights down low, / every shadow whispering what I already know: / I can't save myself, I've tried a thousand ways, / but the Maker of the heavens holds my days. (Psalm 121:2)"
        },
        {
          "type": "pre-chorus",
          "start_sec": 108,
          "end_sec": 120,
          "text": "He never sleeps, He never slumbers, (Psalm 121:4) / He is the shade at my right hand. (Psalm 121:5)"
        },
        {
          "type": "chorus",
          "start_sec": 120,
          "end_sec": 152,
          "text": "Keeper of my soul, watching my going out, / keeping my coming in, forever and now. (Psalm 121:8) / No sun will burn me, no moon will steal my night, (Psalm 121:6) / I lift my eyes, I lift my eyes to the Lord."
        },
        {
          "type": "bridge",
          "start_sec": 152,
          "end_sec": 170,
          "text": "The Lord my God is in my midst, (Zephaniah 3:17) / a Warrior who saves, rejoicing over me with singing — / He quiets me with His love, (Zephaniah 3:17) / He turns my trembling into praise."
        },
        {
          "type": "outro",
          "start_sec": 170,
          "end_sec": 180,
          "text": "I lift my eyes... where does my help come from? / My help comes from the Lord. (fade)"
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
| 1. Teológico | ✅ | Salmo 121 fiel: ojos a los montes (121:1), el que no deja resbalar el pie (121:3), el que no duerme (121:4), sombra a mano derecha (121:5), sol de día/luna de noche (121:6), guardar salida y entrada (121:8). Sofonías 3:17 en el bridge: Dios en medio, Guerrero que salva, se goza con cánticos, aquietar con su amor — sin contradicción con la fuente. El único agente espiritual con poder es Dios. |
| 2. Humildad | ✅ | La voz testifica y confiesa dependencia ("I can't save myself"), jamás decreta sanación/salvación/liberación sobre nadie. El sujeto de toda acción protectora es Dios. |
| 3. Plataforma | ✅ | Sin violencia, sin contenido sexual, sin ataque a personas/denominaciones, sin partidismo, sin materialismo. La imagen del "valle" y la "sombra" es narrativa bíblica referencial. |
| 4. Cultural | ✅ | Pop congregacional moderno en inglés neutro litúrgico (líneas cantables, segunda persona directa), sin calcos literales de otra lengua ni jerga efímera; el verso 2 usa el registro conversacional del pop worship contemporáneo. |
| 5. Marca | ✅ | Disclaimer AI solo en metadata (`ai_disclosure`), no en la letra. Sin "app", sin nombre del proyecto, sin CTA dentro de la letra. |

Checklist doctrinal worship-v1 (auto-aplicado como ejemplo de referencia):

- §1 Fidelidad: las alusiones (montes, guardador, sol/luna, salida/entrada, gozo con cánticos) no contradicen su fuente; sin ocultismo ni cosmología ajena. ✅
- §2 Ortodoxia: dirigida a Dios/a cerca de Dios; sin deificar herramienta, experiencia ni artista. ✅
- §3 Humildad/transparencia: el "walking through the valley" de verse 2 es voz genérica ejemplarizante dentro del lenguaje del Salmo, no simula biografía personal; sin promesas garantizadas, sin manipulación por miedo. ✅
- §4 Idioma: inglés nativo con métrica del género; el ritmo no deforma el sentido teológico. ✅
- §5 Plataforma: sin vocabulario prohibido; estética del pop al servicio del contenido; 3 min dentro de 2-5. ✅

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
**Cambios vs n/a:** primer ejemplo de worship en inglés (cobertura 0→1 del idioma en la vertical; segundo track de worship: Trap ES + Pop EN). Track original conforme a LYRICS-GUIDELINES, con timeline `sections[]` (shape §3), `hashes.video` poblado y autoevaluación de los 5 filtros + checklist worship-v1. Tema deliberadamente distinto al del Trap ES (Salmo 121 vs Daniel 3) conforme a la regla de diversidad temática.
