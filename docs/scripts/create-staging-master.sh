#!/usr/bin/env bash
# create-staging-master.sh — Crea el repo maestro staging privado (ROADMAP F1.4)
# Fuente canónica de textos legales (VISION §6.7): solo mantenedor.
set -euo pipefail

ORG="QUANTUM-FLUX-GROUP-HOLDINGS-LLC"
REPO="ritmo-fuego-celestial-ai-staging"

if gh repo view "${ORG}/${REPO}" >/dev/null 2>&1; then
  echo "OK (ya existe): ${ORG}/${REPO}"
  exit 0
fi

gh repo create "${ORG}/${REPO}" \
  --private \
  --description "Staging maestro — fuente canónica de textos aprobados (TMS desechable). Solo mantenedor. ROADMAP F1.4" \
  --disable-issues=true \
  --disable-wiki=true

echo "Creado: ${ORG}/${REPO}"
echo ""
echo "PASOS MANUALES POST-CREACIÓN:"
echo "  1. Settings → Branches → main → Require pull request before merging."
echo "  2. NO agregar collaborators: solo el mantenedor (VISION §6.7)."
echo "  3. Clonar y crear la estructura de consolidación (sync hijo → maestro → público, F1.7)."
