#!/usr/bin/env bash
# create-pipeline-repo.sh — Crea el repo privado de pipeline (ROADMAP F1.3)
# Uso: ./create-pipeline-repo.sh   (requiere gh autenticado)
set -euo pipefail

ORG="QUANTUM-FLUX-GROUP-HOLDINGS-LLC"
REPO="ritmo-fuego-celestial-ai-pipeline"

if gh repo view "${ORG}/${REPO}" >/dev/null 2>&1; then
  echo "OK (ya existe): ${ORG}/${REPO}"
  exit 0
fi

gh repo create "${ORG}/${REPO}" \
  --private \
  --description "Pipeline de generación (TTS + watermark AudioSeal fail-closed + R2) — ROADMAP F1.3" \
  --disable-issues=false \
  --disable-wiki=true

echo "Creado: ${ORG}/${REPO}"
echo ""
echo "PASOS MANUALES POST-CREACIÓN:"
echo "  1. Settings → Branches → main → Require pull request before merging (+ required checks)."
echo "  2. Secrets (gh secret set -R ${ORG}/${REPO}):"
echo "  2. Secrets (gh secret set -R ${ORG}/${REPO}):"
echo "     R2_ACCOUNT_ID / R2_ACCESS_KEY_ID / R2_SECRET_ACCESS_KEY / R2_BUCKET"
echo "     La publicación al repo público usará GitHub App (token de instalación efímero), no PAT"
echo "     PUBLIC_REPO_TOKEN de larga vida (ADR 0005)."
echo "  3. Clonar y crear estructura base: pipeline/, .github/workflows/, config/."
