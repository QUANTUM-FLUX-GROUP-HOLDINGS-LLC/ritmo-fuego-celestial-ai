#!/usr/bin/env bash
# verify-repos.sh — Verifica que los 12 repos esperados existan (idempotente)
set -euo pipefail

ORG="QUANTUM-FLUX-GROUP-HOLDINGS-LLC"
PREFIX="ritmo-fuego-celestial-ai"
MISSING=0

EXPECTED=(
  "${PREFIX}-pipeline"
  "${PREFIX}-staging"
  "${PREFIX}-staging-es"
  "${PREFIX}-staging-en"
  "${PREFIX}-staging-pt"
  "${PREFIX}-staging-zh"
  "${PREFIX}-staging-hi"
  "${PREFIX}-staging-ar"
  "${PREFIX}-staging-fr"
  "${PREFIX}-staging-ru"
  "${PREFIX}-staging-ja"
  "${PREFIX}-staging-de"
)

for repo in "${EXPECTED[@]}"; do
  if gh repo view "${ORG}/${repo}" --json name,visibility >/dev/null 2>&1; then
    vis=$(gh repo view "${ORG}/${repo}" --json visibility --jq '.visibility')
    echo "OK  ${repo} (${vis})"
  else
    echo "FALTA ${repo}"
    MISSING=$((MISSING+1))
  fi
done

if [ "${MISSING}" -gt 0 ]; then
  echo ""
  echo "${MISSING} repo(s) faltante(s)."
  exit 1
fi

echo ""
echo "12/12 repos presentes."
