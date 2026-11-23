# LYRICS-GUIDELINES.md — Guía de Letras y Filtros de Contenido (Vertical Worship)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.0
**Última actualización:** 2026-11-23
**Aplica a:** `ritmo-worship` (52 géneros) — letrase timestamps para el pipeline.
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

**Versión:** 1.1.0
**Cambios vs 1.0.0:** ejemplo Trap reconstruido (cumplía nada de sus tablas); tabla de vocabulario prohibido amplificada; regla anti-"poder de la AI"; CTA sin app.
