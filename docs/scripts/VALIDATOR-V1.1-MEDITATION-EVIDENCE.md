# VALIDATOR-V1.1-MEDITATION-EVIDENCE.md — Paquete de evidencia: modo meditation para `validate_timeline.py` v1.1

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-06
**Versión:** 1.0.0
**Autor:** Serie B05 (charter §7, Anexo II — censado contra disco, no citado de acta)
**Destinatario:** Serie A (pipeline) — sesión propia con handoff propio. Este archivo es evidencia + criterios de aceptación; NO es código de pipeline ni es CI. La implementación y el ascenso a CI son territorio de la Serie A.
**Fuente de los datos:** censo completo de los 9 `EXAMPLE-MEDITATION-*-APPROVED.md` del corpus (búsqueda completa sin censor, grep de reloj + types sobre los 9/9 archivos).

---

## 1. Censo contra disco (9/9 archivos, búsqueda completa)

| Archivo | Eventos | Tipos presentes | Timestamps | Duration | silence_ratio declarado |
|---|---|---|---|---|---|
| BASE (dormir) | 20 | fade_in, voice, silence, scripture, reflection, fade_out, end | MM:SS | 300 s | 0.6 |
| MORNING | 20 | idéntico estructural | MM:SS | 240 s | 0.5 |
| CHILDREN | 20 | idéntico | MM:SS | 180 s | 0.5 |
| TEEN | 20 | idéntico | MM:SS | 300 s | 0.55 |
| ENGLISH | 20 | idéntico | MM:SS | 300 s | 0.5 |
| PORTUGUESE | 20 | idéntico | MM:SS | 300 s | 0.5 |
| HINDI | 20 | idéntico | MM:SS | 300 s | 0.5 |
| MANDARIN | 20 | idéntico | MM:SS | 300 s | 0.5 |
| ARABIC | 20 | idéntico | MM:SS | 300 s | 0.5 |

**Veredicto del censo:** un SOLO dialecto, 9 variantes paramétricas (duración y ratio). Familia única para el validador v1.1.

## 2. Especificación del dialecto meditation (tal como vive en disco)

```json
{
  "timeline": [
    { "timestamp": "00:00", "type": "fade_in",  "duration_sec": 5 },
    { "timestamp": "00:05", "type": "voice",     "text": "...", "duration_sec": 8 },
    { "timestamp": "00:18", "type": "silence",   "duration_sec": 5 },
    { "timestamp": "00:23", "type": "scripture", "text": "...", "duration_sec": 15 },
    { "timestamp": "01:08", "type": "reflection", "text": "...", "duration_sec": 5 },
    { "timestamp": "04:50", "type": "fade_out", "duration_sec": 10 },
    { "timestamp": "05:00", "type": "end" }
  ],
  "chapters": [
    { "title": "...", "timestamp": "MM:SS" }
  ]
}
```

**Campos por tipo (de los literales del corpus):**

- `fade_in` / `fade_out` / `silence`: `timestamp` + `duration_sec` — sin `text`.
- `voice` / `scripture` / `reflection`: `timestamp` + `text` + `duration_sec`.
- `end`: SOLO `timestamp` — terminador; no lleva `duration_sec`.
- `chapters[]`: `title` + `timestamp` (reloj) — distinto de study (`text` + timestamp numérico).

**Metadatos hermanos (metadata del track):** `duration_sec` (total), `voice_style`, `silence_ratio` (declarado = ratio real del timeline desde los parches B07 de 2026-12-06; antes: aproximaciones que no cuadraban con los eventos), `fade_out_sec`, `loop_optional`.

## 3. Criterios de aceptación v1.1.0 (propuestos para que la Serie A implemente)

1. **Modo:** `--mode study|meditation` (o auto-detección: presencia de `"timeline"` con timestamps de reloj ⇒ meditation; `events[]` con timestamps numéricos ⇒ study). **Alcance declarado en el encabezado del script**, como enseña v1.0.0.
2. **Parseo MM:SS** (minutos:segundos, dos dígitos de minuto en el corpus; aceptar `M:SS` defensivamente). Sin horas en el corpus de 9/9.
3. **Contigüidad:** `timestamp[i+1] == timestamp[i] + duration_sec[i]` para todo evento con `duration_sec`; el `end` cierra en `timestamp_end == duration_sec` total del track. Sin huecos ni solapes, misma lógica binaria que study.
4. **Terminador `end`:** OBLIGATORIO (9/9 lo llevan); su timestamp DEBE igualar el `duration_sec` de la metadata. Caso borde declarado: es el único evento sin `duration_sec`.
5. **Silencio:** los eventos `silence` son válidos, no huecos. La regla del ≥50% se verifica contra `silence_ratio` declarado en metadata y contra la SUMA de `duration_sec` de silencios+fade_out vs. total — no contra el conteo de eventos (8/20 = 40%; el acta B04 §6.1 citaba ≥50% "del schema": es del TIEMPO, y el enunciado con autoridad es el de `timeline.schema.json`, cuya letra prevalece).
6. **Chapters:** contiguos, timestamps de reloj, dentro del rango del track; `title` no vacío.
7. **Veredicto:** binario por archivo + resumen del corpus (objetivo 9/9 verificados: `OK` o `FAIL` justificado).
8. **Ascenso a CI:** decisión y terreno de la Serie A (el pipeline es dueño del CI). Este paquete llega con censo, criterios y comandos de verificación listos.

## 4. Comandos de verificación para la sesión de la Serie A

```bash
# Censo reproducible (el que corrió B05):
python3 - <<'EOF'
import re, glob
for f in sorted(glob.glob("docs/examples/EXAMPLE-MEDITATION-*.md")):
    t = open(f).read()
    clock = re.findall(r'"timestamp":\s*"(\d+:\d{2})"', t)
    types = re.findall(r'"type":\s*"([a-z_]+)"', t)
    sil = types.count("silence")
    print(f, "clock=%d" % len(clock), "events=%d" % len(types), "silence=%d" % sil)
EOF
# Tras implementar v1.1.0:
python3 docs/scripts/validate_timeline.py --mode meditation docs/examples/EXAMPLE-MEDITATION-APPROVED.md
# Objetivo de la sesión A: 9/9 OK + v1.1.0 en docs/scripts/README + handoff propio.
```

## 5. Erratas y hallazgos para el acta B05

> **Actualización B07 (2026-12-06):** los ratios declarados quedaron corregidos en los 9/9 archivos (commits `3fd39f2`..`8ccc6d7`, uno por archivo por decreto). La NOTA del validador v1.1.0 queda extinta en el corpus: 9/9 OK sin NOTA, study 3/3 intacta. El acta B06 reportó el hallazgo como 8/9 — errata de patrón de glob: `MEDITATION-*-APPROVED` excluye al base sin sufijo; el censo contra disco dio 9/9.

1. **B04 §6.1 decía "tipos con duration_sec propio (fade_in, voice, silence, scripture, reflection)"** — faltaba `fade_out` y `end` en la lista; y **el silencio "≥50% del schema" es del TIEMPO** (silence_ratio 0.5-0.6 declarado), no del conteo de eventos (8/20=40%). Censo de B05 corrige el acta de B04.
2. **El validador v1.0.0 rehusó los 9/9 por alcance declarado** — confirmado en STAGE 0 de esta sesión (OK=2, REHUSADO=20 en corpus completo de 22; los 9 meditation entre los rehusados junto a worship/preaching, también fuera del alcance v1).
3. **Un solo dialecto, sin subdialectos** — la familia es paramétricamente uniforme; no hacen falta modos por archivo.

---

**Verificación estructural:** `grep -c '^## '` = **6** (subtítulo de casa + §1-5) — medido contra el texto, no fabricado: una primera versión de este pie afirmaba 8 y el propio contador la desmintió (lección №12, golpe final de la sesión). La obra en disco, el acta junto a la obra.
