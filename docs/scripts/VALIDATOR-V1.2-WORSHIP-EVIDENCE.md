# VALIDATOR-V1.2-WORSHIP-EVIDENCE.md — Censo, criterios y corrida del dialecto worship
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0 · **Fecha:** 2026-12-07 · **Serie:** B08
**Instrumento:** `validate_timeline.py` v1.2.0 (modo worship) · Tests: batería 25/25

## 1. Censo contra disco (STAGE 0 B08, anti-glob desde el primer comando)

- Corpus worship: **6/6** `EXAMPLE-WORSHIP-*-APPROVED.md` (incluye al base sin sufijo —
  la trampa del glob que costó el "8/9" del acta B06 aplicada aquí como prevención, no
  como excusa: listas nominales, ninguna sustitución por patrón de shell).
- Fingerprint: 6/6 traen `sections[]` con exactamente 9 secciones — dialecto único
  paramétrico, mismo patrón que meditation en B06.
- Censo estructural (instrumento externo, previo al validador): 6/6 verde en cinco
  columnas — contigüidad, arranque en 0, cierre = `duration_sec`, enum de tipos,
  rango 2-5 min. **El corpus no mentía: a diferencia de B06, no hubo erratas que
  parchear.** La tanda de parches del decreto B08 se ejecutó con cero commits.

## 2. Criterios de aceptación v1.2 — modo worship

| # | Criterio | Fuente |
|---|---|---|
| W1 | `sections[]` contigua: `start_sec[i+1]` = `end_sec[i]`, primera = 0 | shape §3, medido 6/6 |
| W2 | `end_sec` final = `duration_sec` | medido 6/6 |
| W3 | `type` ∈ {intro, verse, pre-chorus, chorus, bridge, outro} | LYRICS-GUIDELINES §3 |
| W4 | `duration_sec` ∈ [120, 300] | checklist worship-v1 §5 (2-5 min) |
| W5 | `text` poblado en secciones cantadas (verse/pre-chorus/chorus/bridge); vacío permitido solo en intro/outro | patrón del especimen base |
| W6 | `duration_sec` consistente entre todos los bloques JSON del archivo | añadido defensivo B08 |

Fuera de alcance v1.2 (declarado): `hashes` (formato sha256 — pipeline F2),
`watermark_id` (ADR 0002), `silence_ratio` (concepto de meditation, no cruza frontera).

## 3. Corrida y tests

- Smoke: 6/6 `OK: worship contiguo 0->180, 9 secciones` (modo explícito).
- Auto-detección: `sections[]` con `type` ⇒ worship; `timeline[]` de reloj ⇒ meditation;
  resto ⇒ study (Orden: no ambigua en el corpus).
- Batería: 15 vivos (B07) + 10 nuevos worship (2 positivos, 7 negativos W1-W5/W6,
  1 lock de regresión con lista explícita) = **25/25**.
- Regresión sagrada al injerto: meditation 9/9 y study 3/3 intactos (corrida manual
  previa al commit + locks automáticos en la batería).
- Runner CI: 12/12 → **18/18** (study y worship con listas explícitas; glob abolido
  de la casa).
- Mea culpa de sesión: el injerto de tests nació **después del guard**
  `if __name__ == "__main__"` — invisible para el descubridor (corrida OK en 15, no
  en 25). Cazado por la regla de exigir el conteo esperado; guard movido al cierre
  del archivo. Vacuna registrada: jamás apendar tests tras `unittest.main()`.

## 4. Diagnóstico preaching (abierto, con expediente — candidato B09)

- El contrato existe: `shared/contracts/preaching-timeline.schema.json`
  (timestamps MM:SS, enums type/section, duración 600-2700 s).
- La población de ejemplares con timeline JSON: **0/5** — los EXAMPLE-PREACHING-*
  son prosa con minutos anotados (los que anotan: 3+7+7+6+3+4 = 30 ✓ contra
  `duration_min: 30` del especimen base).
- Anomalía adicional: EXAMPLE-PREACHING-ARABIC no anota ni minutos en prosa
  (prose_min=0 en el fingerprint B08).
- Camino propuesto B09: poblar timelines conforme al schema (decreto del mantenedor
  sobre gramática de timestamps/capítulos), después instrumento — erratas primero,
  validador después, como B08 ejecutó con worship.
