#!/usr/bin/env bash
# create-staging-children.sh — Crea los 10 repos hijos staging privados (ROADMAP F1.5)
# N1 (F4): es,en,pt,zh,hi · N2 (F6): ar,fr,ru,ja,de
# Los collaborators (revisores por idioma) se conceden manualmente al contratarlos.
set -euo pipefail

ORG="QUANTUM-FLUX-GROUP-HOLDINGS-LLC"
PREFIX="ritmo-fuego-celestial-ai-staging"
LANGS=(es en pt zh hi ar fr ru ja de)

for lang in "${LANGS[@]}"; do
  REPO="${PREFIX}-${lang}"
  if gh repo view "${ORG}/${REPO}" >/dev/null 2>&1; then
    echo "OK (ya existe): ${ORG}/${REPO}"
  else
    gh repo create "${ORG}/${REPO}" \
      --private \
      --description "Staging privado idioma ${lang} — revisores N1 (F4) / N2 (F6); acceso granular por idioma. ROADMAP F1.5" \
      --disable-issues=true \
      --disable-wiki=true
    echo "Creado: ${ORG}/${REPO}"
  fi
done

echo ""
echo "PASOS MANUALES POST-CREACIÓN (por repo):"
echo "  1. Settings → Branches → main → Require pull request before merging."
echo "  2. Cuando se contrate un revisor (F4/F5):"
echo "     gh api -X PUT /repos/${ORG}/${PREFIX}-{lang}/collaborators/{username} -f permission=write"
echo "     Un revisor SOLO accede a su idioma (permisos granulares, criterio de aceptación F1)."
