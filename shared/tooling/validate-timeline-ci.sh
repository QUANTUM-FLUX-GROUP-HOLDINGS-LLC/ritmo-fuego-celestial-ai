#!/usr/bin/env bash
# validate-timeline-ci.sh — valida timelines de los EXAMPLE-* del repo (Serie B07, ascenso a CI)
## Ritmo Fuego Celestial AI
#
# El validador: docs/scripts/validate_timeline.py v1.1.0 (study + meditation;
# worship/preaching fuera de alcance declarado). Los tests de contrato:
# docs/scripts/test_validate_timeline.py (batería negativa comiteada B07).
#
# Este runner valida TODO el corpus susceptible — 12 EXAMPLE-* de study+meditation —
# no solo los modificados en el PR: en CI el checkout es barato y un parche en un
# archivo puede romper a otro (los ratios comparativos de las tablas ya lo hicieron
# una vez, B06 §7.1). La lista de meditation es EXPLÍCITA porque el glob
# MEDITATION-*-APPROVED excluye al base sin sufijo — trampa que costó el "8/9"
# erróneo del acta B06 (errata confesada B07).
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

echo "── Timelines study (3) ──"
for f in docs/examples/EXAMPLE-STUDY-*-APPROVED.md; do
  [[ -f "$f" ]] && check "$f"
done

echo "── Resumen ──"
if [[ "$FAIL" -ne 0 ]]; then
  echo "RESULTADO: FAIL — $FAIL archivo(s) con timeline inválido"
  exit 1
fi
echo "RESULTADO: OK — $COUNT/$COUNT timelines válidos"
