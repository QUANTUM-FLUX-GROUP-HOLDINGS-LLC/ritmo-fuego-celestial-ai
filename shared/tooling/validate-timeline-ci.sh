#!/usr/bin/env bash
# validate-timeline-ci.sh — valida timelines de los EXAMPLE-* del repo (Serie B07→B09)
## Ritmo Fuego Celestial AI
#
# El validador: docs/scripts/validate_timeline.py v1.3.0 (study + meditation +
# worship + preaching; el '0 ejemplares' de B08 §4 era métrica de prosa, no de bloques
# embebidos — recenso B09: 2 existían y cuadraban tras normalizar, 2 nacieron aquí).
# Los tests de contrato: docs/scripts/test_validate_timeline.py (batería 35/35).
#
# Este runner valida TODO el corpus susceptible — 37 EXAMPLE-* — no solo los
# modificados en el PR: en CI el checkout es barato y un parche en un archivo
# puede romper a otro (los ratios comparativos de las tablas ya lo hicieron una
# vez, B06 §7.1). TODAS las listas son EXPLÍCITAS: el glob MEDITATION-*-APPROVED
# excluye al base sin sufijo y costó el "8/9" erróneo del acta B06 (errata
# confesada B07); el glob de study funcionaba por suerte, no por derecho —
# abolido en B08 con el mismo decreto.
set -euo pipefail

cd "$(dirname "$0")/../.."

VALIDATOR="docs/scripts/validate_timeline.py"
[[ -f "$VALIDATOR" ]] || { echo "❌ no encuentro $VALIDATOR"; exit 1; }

FAIL=0
COUNT=0

check() {
  local f="$1"
  COUNT=$((COUNT + 1))
  if ! python3 "$VALIDATOR" "$f" > /dev/null 2>&1; then
    echo "  ❌ FAIL: $f"
    python3 "$VALIDATOR" "$f" 2>&1 | sed 's/^/     /'
    FAIL=1
  else
    echo "  ✅ OK: $f"
  fi
}

echo "── Timelines meditation (9, lista explícita anti-trampa-de-glob) ──"
for f in \
  docs/examples/EXAMPLE-MEDITATION-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-ARABIC-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-CHILDREN-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-HINDI-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-MANDARIN-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-MORNING-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-PORTUGUESE-APPROVED.md \
  docs/examples/EXAMPLE-MEDITATION-TEEN-APPROVED.md
do
  [[ -f "$f" ]] && check "$f"
done

echo "── Timelines study (23 de 23, lista explícita — glob abolido B08; Serie B29: +pt study-romans-07) ──"
for f in \
  docs/examples/EXAMPLE-STUDY-ROMANOS-01-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-01-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-01-PORTUGUESE-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-01-MANDARIN-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-01-HINDI-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANOS-02-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-02-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-02-PORTUGUESE-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANOS-03-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-03-PORTUGUESE-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-03-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANOS-04-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-04-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-05-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-06-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-07-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANOS-05-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANOS-06-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANOS-07-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANOS-08-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-08-PORTUGUESE-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-08-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-STUDY-ROMANS-07-PORTUGUESE-APPROVED.md
do
  [[ -f "$f" ]] && check "$f"
done

echo "── Timelines worship (6, lista explícita — base incluido, modo auto) ──"
for f in \
  docs/examples/EXAMPLE-WORSHIP-APPROVED.md \
  docs/examples/EXAMPLE-WORSHIP-ENGLISH-POP-APPROVED.md \
  docs/examples/EXAMPLE-WORSHIP-ENGLISH-ROCK-APPROVED.md \
  docs/examples/EXAMPLE-WORSHIP-PORTUGUESE-GOSPEL-APPROVED.md \
  docs/examples/EXAMPLE-WORSHIP-PORTUGUESE-REVERENTE-APPROVED.md \
  docs/examples/EXAMPLE-WORSHIP-SPANISH-BALADA-APPROVED.md
do
  [[ -f "$f" ]] && check "$f"
done

echo "── Timelines preaching (5 de 5, lista explícita — expediente ARABIC cerrado en B10: reloj hallado en su propia prosa) ──"
for f in \
  docs/examples/EXAMPLE-PREACHING-JOB-40MIN-APPROVED.md \
  docs/examples/EXAMPLE-PREACHING-PORTUGUESE-APPROVED.md \
  docs/examples/EXAMPLE-PREACHING-APPROVED.md \
  docs/examples/EXAMPLE-PREACHING-CHILDREN-ENGLISH-APPROVED.md \
  docs/examples/EXAMPLE-PREACHING-ARABIC-APPROVED.md
do
  [[ -f "$f" ]] && check "$f"
done

echo "── Resumen ──"
if [[ "$FAIL" -ne 0 ]]; then
  echo "RESULTADO: FAIL — $FAIL archivo(s) con timeline inválido"
  exit 1
fi
echo "RESULTADO: OK — $COUNT/$COUNT timelines válidos"
