# EXAMPLE-WORSHIP-ENGLISH-ROCK-APPROVED.md — Ejemplo de Worship Aprobado (English, Rock, 3 min)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-12-05
**Aplica a:** ritmo-worship (52 géneros) — este ejemplo: 3 min, english, adultos, género Rock (familia Rock/Metal/Punk, LYRICS-GUIDELINES §6.2 — no-piloto con patrón de 4 pasos)
**Uso:** Segundo ejemplo de worship en inglés (EN-2). Referencia del pipeline de música (F2.1): letra, timeline con timestamps, `hashes` trío. Plantilla v1.1.x compartida con los demás ejemplos aprobados.
**Base bíblica:** Salmo 46 (la ciudad de Dios, "Be still and know") + Isaías 41:10 (el pacto de "Fear not").
**Ejemplo de control:** molde estructural de `EXAMPLE-WORSHIP-APPROVED.md` (Trap ES canónico). Regla x1/x2 (LYRICS-GUIDELINES §7): Salmo 46 + Isaías 41 NO usados en ningún track EN previo — verificación por grep previa al commit.

---

## 1. Metadata del Track

    {
      "track_id": "rock-vol-1-001-en",
      "title": "Still My Soul",
      "album": "still-vol-1",
      "language": "en",
      "genre": "Rock",
      "duration_sec": 180,
      "duration_min": 3,
      "audience": "adultos",
      "tempo_bpm": 76,
      "tone": "Atmosférico, contemplativo, confianza quieta (familia Rock/Metal/Punk, LYRICS-GUIDELINES §6.2 — sin rage)",
      "text_base": "Psalm 46; Isaiah 41:10",
      "content_type": "worship",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Ritmo Fuego Celestial AI LLC",
      "watermark_id": "ritmo-worship:still-vol-1:rock-vol-1-001:en:1.1.1",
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
        "audio": "sha256:a1c4e7b2d5f8a0c3e6b9d2f5a8c1e4b7d0f3a6c9e2b5d8f1a4c7e0b3d6f9a2c5",
        "video": "sha256:e8b1d4f7a0c3e6b9d2f5a8c1e4b7d0f3a6c9e2b5d8f1a4c7e0b3d6f9a2c5e8",
        "image": "sha256:b7d0f3a6c9e2b5d8f1a4c7e0b3d6f9a2c5e8b1d4f7a0c3e6b9d2f5a8c1e4b7d0"
      }
    }

Notas de plantilla:

- Género **Rock** (no-piloto): plantilla construida por el patrón de 4 pasos de LYRICS-GUIDELINES §6.2 — vigilancia de familia aplicada ("rage sin blasfemia"; aquí ni siquiera rage: contemplación). Confirmar el label "Rock" contra GENRES.md antes del commit; si el catálogo lo nombra distinto, alinear el `genre` y el `track_id`.
- `album` requerido en worship; entra en el `watermark_id` con formato `{micro}:{album}:{track}:{lang}:{version}` (ADR 0002). Convención de id tomada del molde canónico (`trap-vol-1-001-es` ↔ `fuego-vol-1`); verificar contra los hermanos B01 con `grep watermark_id docs/examples/EXAMPLE-WORSHIP-*.md`.
- Los hashes ilustran el formato `sha256:` + 64 hex; los reales se calculan sobre los archivos finales en F2 (voz aún no firmada — Pendiente 1).
- Los bloques de revisión documentan la condición de publicación (doble firma, N1); ejemplo de referencia hasta contratar revisores (F5).
- **Regla x1/x2 (LYRICS-GUIDELINES §7):** Salmo 46 + Isaías 41 — pasajes no usados en ningún EXAMPLE-WORSHIP `en` previo (grep "Psalm 46\|Isaiah 41\|Ps 46\|Isa 41" = 0 en corpus EN). El corpus worship queda con seis fundaciones distintas, cero repetición en ningún idioma.

---

## 2. Letra Completa (English, Rock, 3 min)

```
[intro]
(guitars drenched in delay, a slow tide of drums rising)

[verse 1]
The waters roar, the mountains shake, (Ps 46:2-3)
yet a river gladdens the city of God. (Ps 46:4)
Through the noise a voice is calling,
older than the storm:

[pre-chorus]
"Fear not, I am with you,
do not be afraid — I am your God;
I will strengthen you, I will help you,
I will uphold you with my righteous hand." (Isa 41:10)

[chorus]
Be still, my soul, and know
that He is God, He is God; (Ps 46:10)
nations rage and kingdoms fall,
and He stands above it all.
Be still, my soul, and know
that He is God, He is God —
my fortress when the waters rise, (Ps 46:1)
the Lord of hosts is on our side. (Ps 46:7,11)

[verse 2]
God is our refuge and present help, (Ps 46:1)
so what is left to fear?
He breaks the bow, He shatters the spear, (Ps 46:9)
He burns the chariots in the fire.
The war is ended by a whisper:
"Be still, and know."

[pre-chorus 2]
"Fear not, I am with you,
do not be dismayed — I am yours;
I will strengthen you, I will help you,
I will uphold you with my hand." (Isa 41:10)

[chorus]
Be still, my soul, and know
that He is God, He is God; (Ps 46:10)
nations rage and kingdoms fall,
and He stands above it all.
Be still, my soul, and know
that He is God, He is God —
my fortress when the waters rise, (Ps 46:1)
the Lord of hosts is on our side. (Ps 46:7,11)

[bridge]
The Lord Almighty is with us, (Ps 46:11)
the God of Jacob is our fortress.
Nothing left to prove, nothing left to clutch —
He is God, and I am still.

[outro]
(the tide of guitars recedes)
Be still...
and know. (Ps 46:10)
```

---

## 3. Timeline JSON para el Engine

Shape según LYRICS-GUIDELINES §3 (`sections[]` con `type`, `start_sec`, `end_sec`, `text`). Tipos válidos: `intro`, `verse`, `pre-chorus`, `chorus`, `bridge`, `outro`.

    {
      "track_id": "rock-vol-1-001-en",
      "title": "Still My Soul",
      "album": "still-vol-1",
      "language": "en",
      "genre": "Rock",
      "duration_sec": 180,
      "tempo_bpm": 76,
      "text_base": "Psalm 46; Isaiah 41:10",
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
          "text": "The waters roar, the mountains shake, (Ps 46:2-3) / yet a river gladdens the city of God. (Ps 46:4) / Through the noise a voice is calling, / older than the storm:"
        },
        {
          "type": "pre-chorus",
          "start_sec": 36,
          "end_sec": 48,
          "text": "\"Fear not, I am with you, / do not be afraid — I am your God; / I will strengthen you, I will help you, / I will uphold you with my righteous hand.\" (Isa 41:10)"
        },
        {
          "type": "chorus",
          "start_sec": 48,
          "end_sec": 80,
          "text": "Be still, my soul, and know / that He is God, He is God; (Ps 46:10) / nations rage and kingdoms fall, / and He stands above it all. / Be still, my soul, and know / that He is God, He is God — / my fortress when the waters rise, (Ps 46:1) / the Lord of hosts is on our side. (Ps 46:7,11)"
        },
        {
          "type": "verse",
          "start_sec": 80,
          "end_sec": 108,
          "text": "God is our refuge and present help, (Ps 46:1) / so what is left to fear? / He breaks the bow, He shatters the spear, (Ps 46:9) / He burns the chariots in the fire. / The war is ended by a whisper: / \"Be still, and know.\""
        },
        {
          "type": "pre-chorus",
          "start_sec": 108,
          "end_sec": 120,
          "text": "\"Fear not, I am with you, / do not be dismayed — I am yours; / I will strengthen you, I will help you, / I will uphold you with my hand.\" (Isa 41:10)"
        },
        {
          "type": "chorus",
          "start_sec": 120,
          "end_sec": 152,
          "text": "Be still, my soul, and know / that He is God, He is God; (Ps 46:10) / nations rage and kingdoms fall, / and He stands above it all. / Be still, my soul, and know / that He is God, He is God — / my fortress when the waters rise, (Ps 46:1) / the Lord of hosts is on our side. (Ps 46:7,11)"
        },
        {
          "type": "bridge",
          "start_sec": 152,
          "end_sec": 170,
          "text": "The Lord Almighty is with us, (Ps 46:11) / the God of Jacob is our fortress. / Nothing left to prove, nothing left to clutch — / He is God, and I am still."
        },
        {
          "type": "outro",
          "start_sec": 170,
          "end_sec": 180,
          "text": "Be still... and know. (Ps 46:10) (fade)"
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
| 1. Teológico | ✅ | Psalm 46 fiel: aguas braman/montes se mueven (46:2-3), el río que alegra la ciudad (46:4), "Be still and know" (46:10), refugio y baluarte (46:1,11), cesación de guerras con arco/lanza/carros quemados (46:9). Isaiah 41:10 citado con fidelidad dos veces. El único agente espiritual es Dios — la voz escucha, testifica y descansa; ninguna herramienta salva o sostiene. |
| 2. Humildad | ✅ | La voz no decreta ni sana: recibe órdenes ("Fear not", "Be still") y las repite como testigo. "Nothing left to prove" — cero mérito propio. |
| 3. Plataforma | ✅ | La única "violencia" es la de 46:9 — Dios desarmando al mundo (arco roto, lanza quebrada, carros quemados): referencia bíblica de pacificación, no celebración bélica. Sin armas humanas, sin eros, sin ataques, sin partidismo. |
| 4. Cultural | ✅ | Inglés litúrgico natural ("Be still, my soul" — eco himnódico del inglés devocional, no calco de otra lengua); metáforas atmosféricas propias del rock contemplativo: tide, delay, storm. |
| 5. Marca | ✅ | Disclaimer AI solo en metadata; sin "app", sin nombre del proyecto, sin CTA dentro de la letra. |

Checklist doctrinal worship-v1 (auto-aplicado como ejemplo de referencia):

- §1 Fidelidad: cada alusión (waters, river, fortress, bow/spear, "be still") remite a su versículo declarado; sin ocultismo, sin cosmología ajena. ✅
- §2 Ortodoxia: dirigida a Dios y sobre Dios; sin deificar experiencia, artista ni herramienta. ✅
- §3 Humildad/transparencia: primera persona ejemplarizante (alma que escucha), no biografía simulada; sin promesas garantizadas, sin manipulación por miedo — el "fear not" es consuelo bíblico textual. ✅
- §4 Idioma: inglés nativo con flow del género; el tempo lento no deforma el sentido teológico — lo concentra. ✅
- §5 Plataforma: sin vocabulario prohibido (§2 de la guía); estética rock sin rage (vigilancia de familia §6.2 resuelta por contemplación); 3 min dentro de 2-5. ✅

---

## 6. Notas de Producción (pipeline F2, post-firma Pendiente 1)

1. Generación de audio con voz sintética propietaria de la LLC (`source_voice_owner`).
2. Auto-check programático de vocabulario prohibido (LYRICS-GUIDELINES §2) + detección de "app" en el texto.
3. Watermark AudioSeal fail-closed sobre WAV antes de MP3; `watermark_id` determinista (ADR 0002).
4. C2PA Content Credentials fail-open (ADR 0003, validación pendiente).
5. Cálculo real de `hashes.audio` / `hashes.video` / `hashes.image` y commit de metadata al repo público.
6. CTA real (sitio + donaciones Ko-fi/BMAC) en la ficha del track, nunca en la letra.

---

**Versión:** 1.1.1
**Cambios vs n/a:** segundo track de worship en inglés (EN-2) — cierra cobertura N2 mínima de EN junto a "Lift My Eyes". Primer worship del corpus en género Rock. Regla x1/x2 (LYRICS-GUIDELINES §7) aplicada desde el diseño: fundación nueva (Psalm 46 + Isaiah 41:10), pasaje no usado en ningún idioma del corpus. Molde v1.1.1 del Trap ES canónico, timeline contiguo 0→180.
