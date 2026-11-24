# EXAMPLE-WORSHIP-APPROVED.md — Ejemplo de Worship Aprobado (Español, Trap, 3 min)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-11-24
**Aplica a:** ritmo-worship (52 géneros) — este ejemplo: 3 min, español, adultos, género Trap (piloto, GENRES #1)
**Uso:** Referencia base del pipeline de música (F2.1): letra, timeline con timestamps, `hashes.video`. Plantilla v1.1.x compartida con los demás ejemplos aprobados.
**Base bíblica:** Daniel 3 (los tres jóvenes en el horno; el cuarto hombre) + Isaías 43:2 (bridge).
**Ejemplo de control:** el fragmento aprobado de LYRICS-GUIDELINES §4 (Trap, es) — este track lo desarrolla a pieza completa.

---

## 1. Metadata del Track

    {
      "track_id": "trap-vol-1-001-es",
      "title": "Fuego Que No Consume",
      "album": "fuego-vol-1",
      "language": "es",
      "genre": "Trap",
      "duration_sec": 180,
      "duration_min": 3,
      "audience": "adultos",
      "tempo_bpm": 140,
      "tone": "Agresivo, urbano, fe que resiste (GENRES #1)",
      "text_base": "Daniel 3; Isaías 43:2",
      "content_type": "worship",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Quantum Flux Group Holdings LLC",
      "watermark_id": "ritmo-worship:fuego-vol-1:trap-vol-1-001:es:1.1.1",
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
        "scope": ["worship"],
        "checklist_ref": "legal/checklists/worship-v1",
        "exceptions": [],
        "result": "approved"
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:b4e6d9f0c3e2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6",
        "video": "sha256:c8e2a5b7d1f4e0c9b3a6d8f1e4c7b0a3d6f9e2c5b8a1d4f7e0c3b6a9d2f5e8c1",
        "image": "sha256:d6f8e1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0"
      }
    }

Notas de plantilla:

- `hashes.video` **poblado** (no `null`): la vertical worship exige el trío audio/video/image (EXAMPLES-INDEX §2).
- `album` es requerido en worship y entra en el `watermark_id` con formato `{micro}:{album}:{track}:{lang}:{version}` (ADR 0002).
- Los hashes ilustran el formato `sha256:` + 64 hex; los reales se calculan sobre los archivos finales en F2 (voz aún no firmada — Pendiente 1).
- Los bloques de revisión documentan la condición de publicación (doble firma, N1/N2); ejemplo de referencia hasta contratar revisores (F5).

---

## 2. Letra Completa (Español, Trap, 3 min)

```
[intro]
(solo beat: 808 flotando, hi-hats marcando el camino)

[verse 1]
Pasé por el fuego y no me quemé,
cuatro en la llama, y el cuarto era Él. (Daniel 3:25)
La presión que me aprieta es vidrio que me testa,
mi fuerza no es mía: Él pelea, yo descanso.

[pre-chorus]
Subieron el horno siete veces más,
la orden era simple: adorar o arder.
Yo tomé mi decisión hace mucho tiempo:
esta alma no se dobla ante otro reino.

[chorus]
No es mi tatuaje, no es mi reputación,
es la fe la que me levanta cuando caigo al suelo.
Fuego celestial, no me consume, me refina,
el Rey que conmigo camina detrona mi orgullo.

[verse 2]
No venero la estatua aunque sea de oro,
tres jóvenes en Babilonia dejaron el relato.
El sistema exige rodillas ante su imagen,
yo prefiero el horno antes que lo falso.
Atados cayeron y el rey se turbó:
"¿No echamos a tres? Yo veo cuatro que caminan sueltos,
y el cuarto es semejante al Hijo de Dios." (Daniel 3:25)

[pre-chorus 2]
Salieron del horno sin olor a humo,
ni un cabello chamuscado — testigo el mundo. (Daniel 3:27)

[chorus]
No es mi tatuaje, no es mi reputación,
es la fe la que me levanta cuando caigo al suelo.
Fuego celestial, no me consume, me refina,
el Rey que conmigo camina detrona mi orgullo.

[bridge]
Si cruzo las aguas, no me aniego;
si paso por el fuego, no me quemo. (Isaías 43:2)
No es que no tema, es que confío:
en medio de la llama, Tú vas conmigo.

[outro]
(fade del beat, half-time)
Cuatro en el fuego... y el cuarto era Él.
(el beat se apaga)
```

---

## 3. Timeline JSON para el Engine

Shape según LYRICS-GUIDELINES §3 (`sections[]` con `type`, `start_sec`, `end_sec`, `text`). Tipos válidos: `intro`, `verse`, `pre-chorus`, `chorus`, `bridge`, `outro`.

    {
      "track_id": "trap-vol-1-001-es",
      "title": "Fuego Que No Consume",
      "album": "fuego-vol-1",
      "language": "es",
      "genre": "Trap",
      "duration_sec": 180,
      "tempo_bpm": 140,
      "text_base": "Daniel 3; Isaías 43:2",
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
          "text": "Pasé por el fuego y no me quemé, / cuatro en la llama, y el cuarto era Él. (Daniel 3:25) / La presión que me aprieta es vidrio que me testa, / mi fuerza no es mía: Él pelea, yo descanso."
        },
        {
          "type": "pre-chorus",
          "start_sec": 36,
          "end_sec": 48,
          "text": "Subieron el horno siete veces más, / la orden era simple: adorar o arder. / Yo tomé mi decisión hace mucho tiempo: / esta alma no se dobla ante otro reino."
        },
        {
          "type": "chorus",
          "start_sec": 48,
          "end_sec": 80,
          "text": "No es mi tatuaje, no es mi reputación, / es la fe la que me levanta cuando caigo al suelo. / Fuego celestial, no me consume, me refina, / el Rey que conmigo camina detrona mi orgullo."
        },
        {
          "type": "verse",
          "start_sec": 80,
          "end_sec": 108,
          "text": "No venero la estatua aunque sea de oro, / tres jóvenes en Babilonia dejaron el relato. / El sistema exige rodillas ante su imagen, / yo prefiero el horno antes que lo falso. / Atados cayeron y el rey se turbó: / \"¿No echamos a tres? Yo veo cuatro que caminan sueltos, / y el cuarto es semejante al Hijo de Dios.\" (Daniel 3:25)"
        },
        {
          "type": "pre-chorus",
          "start_sec": 108,
          "end_sec": 120,
          "text": "Salieron del horno sin olor a humo, / ni un cabello chamuscado — testigo el mundo. (Daniel 3:27)"
        },
        {
          "type": "chorus",
          "start_sec": 120,
          "end_sec": 152,
          "text": "No es mi tatuaje, no es mi reputación, / es la fe la que me levanta cuando caigo al suelo. / Fuego celestial, no me consume, me refina, / el Rey que conmigo camina detrona mi orgullo."
        },
        {
          "type": "bridge",
          "start_sec": 152,
          "end_sec": 170,
          "text": "Si cruzo las aguas, no me aniego; / si paso por el fuego, no me quemo. (Isaías 43:2) / No es que no tema, es que confío: / en medio de la llama, Tú vas conmigo."
        },
        {
          "type": "outro",
          "start_sec": 170,
          "end_sec": 180,
          "text": "Cuatro en el fuego... y el cuarto era Él. (fade)"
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
| 1. Teológico | ✅ | Daniel 3 fiel: horno ×7 (Dn 3:19), tres sueltos y el cuarto "semejante al Hijo de Dios" (Dn 3:25), sin olor a humo (Dn 3:27). El único agente espiritual con poder es Dios ("Él pelea", "detrona mi orgullo"); la fe refina, no deifica a nadie. Isaías 43:2 citada con fidelidad en el bridge. |
| 2. Humildad | ✅ | La voz testifica, no decreta: jamás "yo te sano/salvo/libero". El sujeto de toda acción es Dios. |
| 3. Plataforma | ✅ | Sin armas, sin onomatopeyas violentas, sin contenido sexual, sin ataques a personas/denominaciones, sin partidismo, sin flexing materialista (tatuaje y reputación aparecen negados como fundamento: "No es mi tatuaje"). La violencia del horno es narrativa bíblica referencial, nunca celebrada. |
| 4. Cultural | ✅ | Trap auténtico en español: presión, sistema, beat, flow de es spoken — metáforas propias del género, no calcos del inglés ni del español literal. |
| 5. Marca | ✅ | Disclaimer AI solo en metadata (`ai_disclosure`), no en la letra. Sin "app", sin nombre del proyecto, sin CTA dentro de la letra. |

Checklist doctrinal worship-v1 (auto-aplicado como ejemplo de referencia):

- §1 Fidelidad: las alusiones (horno, cuarto hombre, estatua, aguas/fuego de Isaías 43) no contradicen su fuente; sin ocultismo ni cosmología ajena. ✅
- §2 Ortodoxia: dirigida a Dios/a cerca de Dios; sin deificar herramienta, experiencia ni artista. ✅
- §3 Humildad/transparencia: el "pasé por el fuego" de verse 1 habita la narrativa bíblica de Daniel 3 (voz genérica y ejemplarizante, precedida del fragmento aprobado de LYRICS-GUIDELINES §4), no simula biografía personal; sin promesas garantizadas, sin manipulación por miedo. ✅
- §4 Idioma: español nativo con flow del género; el ritmo no deforma el sentido teológico. ✅
- §5 Plataforma: sin vocabulario prohibido; estética del trap al servicio del contenido (sin estética narco); 3 min dentro de 2-5. ✅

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
**Cambios vs n/a:** primer ejemplo de la vertical worship (cobertura 0→1). Basado en el fragmento Trap aprobado de LYRICS-GUIDELINES §4, desarrollado a track completo con timeline `sections[]` (shape §3 de la misma guía), `hashes.video` poblado y autoevaluación de los 5 filtros + checklist worship-v1.
