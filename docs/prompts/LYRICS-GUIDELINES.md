# LYRICS-GUIDELINES.md — Guía de Letras y Filtros de Contenido (Vertical Worship)
## Ritmo Fuego Celestial AI

**Versión:** 1.2.0
**Última actualización:** 2026-11-24
**Aplica a:** `ritmo-worship` (52 géneros) — letras e timestamps para el pipeline.
**Checklist doctrinal asociado:** `legal/checklists/worship-v1.md`

---

## 1. Los 5 Filtros (obligatorios, en orden)

### Filtro 1 — Teológico
- La letra es fiel a la Escritura que cita o inspira.
- PROHIBIDO atribuir poder espiritual a la herramienta: frases como "el poder de la AI te detrona", "la IA te bendice" son **herejía funcional** (la IA no salva, no liberta, no detrona — Dios lo hace).
- PROHIBIDO doctrina denominacional disputada presentada como dogma universal.
- La Escritura es la autoridad; la herramienta es solo instrumento.

### Filtro 2 — Humildad
- El lirico/guía nunca se atribuye autoridad espiritual ("yo te digo", "yo te libero").
- La voz es testigo, no oráculo.

### Filtro 3 — Plataforma
- PROHIBIDO: violencia gráfica, contenido sexual, blasfemia, ataques a personas/denominaciones/religiones, partidismo político.
- Violencia narrativa bíblica (batallas, crucifixión) solo referencial, nunca celebrada ni detallada.

### Filtro 4 — Cultural
- Metáforas naturales del idioma destino; no traducción literal.
- Términos bíblicos estándar del cristianismo en cada lengua.

### Filtro 5 — Marca
- Disclaimer AI en metadata (no en la letra).
- CTA hacia el sitio + donaciones — **PROHIBIDO mencionar "la app"** (no existe).
- Nombre del proyecto solo en metadata, no en la letra.

---

## 2. Prohibiciones específicas de vocabulary (worship urbano)

| Prohibido | Por qué | Alternativa |
|---|---|---|
| metralleta, arma de fuego, cuchillo como agresión | Filtro plataforma | "palabra afilada", "espíritu que corta la oscuridad" |
| onomatopeyas de armas (¡Blam! ¡Blam!) | Glorificación de violencia | beats y producción, no letras |
| "la AI me libra / me salva / detrona" | Filtro teológico | "Dios me libra"; la herramienta nunca es agente espiritual |
| dinero, brands, flexing materialista | Contra el modelo (gratuito, humilde) | riqueza en sentido espiritual |

---

## 3. Estructura de letra con timestamps

Toda letra se entrega con timeline JSON (schema: `shared/contracts/preaching-timeline.schema.json` NO aplica; las letras usan el manifest de worship) con:

```json
{
  "track_id": "trap-vol-1-001-es",
  "sections": [
    { "type": "intro", "start_sec": 0, "end_sec": 8, "text": "" },
    { "type": "verse", "start_sec": 8, "end_sec": 40, "text": "[verso 1]" },
    { "type": "chorus", "start_sec": 40, "end_sec": 72, "text": "[coro]" },
    { "type": "outro", "start_sec": 200, "end_sec": 210, "text": "" }
  ]
}
```

Tipos válidos: `intro`, `verse`, `pre-chorus`, `chorus`, `bridge`, `hook`, `outro`.

---

## 4. Ejemplo APROBADO — Trap (fragmento, es)

> Este ejemplo CUMPLE los 5 filtros (el ejemplo del v1.0.0 los violaba: mantenía metralleta/cuchillo, onomatopeyas de armas y "el poder de la AI te detrona").

```
[verse 1]
Pasé por el fuego y no me quemé,
Cuatro hombres en la llama, y el cuarto era Él. (Daniel 3)
La presión que me aprieta, es vidrio que me testa,
Mi fuerza no es mía: Él pelea, yo descanso.

[chorus]
No es mi tatuaje, no es mi reputación,
Es la fe lo que me levanta cuando caigo al suelo.
Fuego celestial, no me consume, me refina,
El Rey que camino acompaña, Él detrona a mi orgullo.
```

**Verificación de filtros:**

| Filtro | Estado | Nota |
|---|---|---|
| Teológico | ✅ | Daniel 3 correcto; la única agenta espiritual es Dios ("Él detrona a mi orgullo" — no la AI) |
| Humildad | ✅ | El lirico testifica, no decreta |
| Plataforma | ✅ | Sin armas, sin "blam", sin glorificación de violencia |
| Cultural | ✅ | Trap auténtico en español: presión, reputación, tatuajes — contexto real |
| Marca | ✅ | Sin "app", sin nombre del proyecto en la letra |

---

## 5. Flujo de generación → aprobación

```
PROMPT-LYRICS-MASTER → letra con timestamps + JSON
        ↓
auto-chequeo contra esta guía (filtros 1-5)
        ↓
revisor doctrinal firma vía checklist worship-v1 (doble firma)
        ↓
pipeline de música: letra → audio → watermark → publicación
```

---

## 6. Plantillas por género (52 géneros — GENRES.md)

> El género marca **flow, tempo y tono — nunca relaja los 5 filtros** (GENRES "Reglas transversales" 1). Cada plantilla define estructura típica, elementos distintivos y vigilancias específicas. Los 5 pilotos (F5.1) tienen plantilla completa; el resto sigue el patrón: estructura + vigilancias.

### 6.1 Pilotos (5 — plantillas completas)

| Género | Estructura típica | Tempo/Flow | Vigilancias específicas |
|---|---|---|---|
| **Trap** (#1) | intro / 2 verses / pre-chorus / chorus ×2 / outro | 130-160 BPM half-time | Anti-narco estética (§2 vocabulario); sin flexing materialista — "reputación/tatuaje" solo negados como fundamento (ejemplo §4) |
| **Gospel** (#2) | intro coral / verse / chorus congregacional / bridge / outro | 70-110 BPM coral | Terminología congregacional estándar; coro repetible por una iglesia — sin exigir solista virtuoso |
| **Bachata** (#3) | intro guitarra 8 cuerdas / verse / chorus melódico / bridge / outro | 120-135 BPM | Registro romántico-sacro sin sensualidad explícita (Filtro 3); el "amor" siempre dirigido a Dios, no eros humano |
| **Meditación instrumental** (#4) | intro ambient / secciones atmosféricas / outro fade | 50-70 BPM | Sin letra vocal — timeline con `text` vacío; watermarks igual obligatorios; TTS narrativo opcional breve |
| **Preaching con base musical** (#5) | colchón musical bajo voz docente | Libre | Pertenece a vertical preaching (VISION §2.4); comparte pipeline de audio con worship; Filtros 1-5 de preaching aplican |

### 6.2 Patrón para géneros no-piloto (47)

Para cualquier género nuevo, la plantilla se construye con este patrón y se añade a esta sección vía PR:

1. **Estructura típica del género** (secciones válidas de §3: intro/verse/pre-chorus/chorus/bridge/hook/outro).
2. **Tempo y flow** (de GENRES.md; si el género no figura, proponer entrada nueva allí PRIMERO — regla 3 transversal).
3. **Vigilancias específicas**: qué elementos estéticos del género tensionan los filtros y la alternativa limpia (columna "Alternativa" como §2).
4. **Un fragmento de control** (4-8 líneas) que pase los 5 filtros, con su tabla de verificación como §4.

**Ejemplos de vigilancias por familia (guía rápida, no exhaustive):**

- **Urbano/hip-hop (Drill, Boom Bap, Reggaetón, Afrobeats):** estética de calle sin armas ni glorificación; reggaetón sin eros (Filtro 3); teología densa en 16 barras permitida.
- **Caribe/Latinoamérica (Salsa, Cumbia, Vallenato, Corrido, Bolero, Tango...):** fiesta congregacional sin alcohol/ exhibición; corrido de martirio = violencia referencial narrativa, no celebrada (Filtro 3); tango de contrición, no desesperación nihilista.
- **Rock/Metal/Punk:** rage sin blasfemia; metal sin imaginería infernal como veneración (worship-v1 §5); emo/pop-punk con vulnerabilidad adolescente sin idealización de auto-daño (Filtro 3 + protección de menores, VISION §9.5).
- **Electrónica (House, Techno, Trance, DnB, Lofi):** éxtasis congregacional sin hedonismo de club; mantra repetitivo con sentido teológico claro, no vacío (Filtro 1).
- **Gospel derivados (CCM, anthem, southern gospel, spirituals, himnos, coro infantil):** liturgia viva con límites de copyright en himnos (usar dominio público o adaptación declarada); spirituals honrando raíz histórica sin apropiación estereotipada.
- **Mundial/Tradicional (Mariachi sacro, Flamenco, Fado, Highlife, Soukous, Klezmer, Qawwali-estilo, Zamba):** qawwali con cuidado doctrinal ESPECIAL (GENRES #49 — éxtasis devocional solo hacia Dios); flamenco quejido sin desesperación final; klezmer festivo sin sincretismo (Filtro 1).
- **Especiales (Spoken word, Góspel trap navideño):** spoken word = poesía oracional, sin slam de ataque (Filtro 3); navideño = advento sin kitsch comercial (Filtro 5).

### 6.3 Regla de precedencia

Ante conflicto: **5 Filtros (§1) > vocabulario (§2) > plantilla de género (§6)**. Ninguna plantilla habilita lo que §1-§2 prohíben; si un género popular exige violar un filtro, ese género no entra al catálogo (GENRES regla 1: el género no diluye la doctrina).

---

**Versión:** 1.2.0
**Cambios vs 1.1.0:** nueva §6 "Plantillas por género" — 5 pilotos con plantilla completa (estructura/tempo/vigilancias), patrón de construcción para los 47 no-piloto, guía rápida de vigilancias por familia y regla de precedencia filtros > vocabulario > plantilla. Corregido typo "letrase" en cabecera. Cierra el gap de plantillas señalado en el handoff (ruta d).
