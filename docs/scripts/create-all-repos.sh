#!/usr/bin/env bash
# create-all-repos.sh — Orquestador F1.3-F1.5: pipeline + staging maestro + 10 hijos
set -euo pipefail

cd "$(dirname "$0")"

echo "== Verificando sesión gh =="
gh auth status || { echo "ERROR: gh no autenticado. Correr: gh auth login"; exit 1; }

echo ""
echo "== F1.3: repo pipeline =="
./create-pipeline-repo.sh

echo ""
echo "== F1.4: repo staging maestro =="
./create-staging-master.sh

echo ""
echo "== F1.5: 10 repos staging hijos =="
./create-staging-children.sh

echo ""
echo "== Verificación final =="
./verify-repos.sh

echo ""
echo "TODO: repos creados (los pasos manuales están en la salida de cada script y en README.md)."
