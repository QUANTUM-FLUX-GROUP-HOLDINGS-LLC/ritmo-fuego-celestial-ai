#!/usr/bin/env bash
# validate-micro.sh — verifica archivos obligatorios y frontera shell↔micros (ROADMAP F3.5, VISION 2.6.4)
# Uso: ./shared/tooling/validate-micro.sh [ruta-del-micro]
# Sin argumento valida los 3 micros declarados. Exit != 0 si falla.
set -euo pipefail

REQUIRED_FILES=(
  config.json
  index.html
  styles.css
  script.js
  engine.js
  maintenance.js
  router.js
  metadata.json
  LICENSE-CONTENT.md
  README.md
  data/index.json
)

MICROS=${1:-}
if [[ -z "$MICROS" ]]; then
  MICROS=$(find micros -maxdepth 1 -mindepth 1 -type d 2>/dev/null || true)
  if [[ -z "$MICROS" ]]; then
    echo "INFO: no hay micros aún (Fase 3) — nada que validar."
    exit 0
  fi
fi

FAIL=0
for dir in $MICROS; do
  echo "--- Validando ${dir} ---"
  for f in "${REQUIRED_FILES[@]}"; do
    if [[ ! -f "${dir}/${f}" ]]; then
      echo "  ❌ FALTA: ${dir}/${f}"
      FAIL=1
    fi
  done

  # Frontera: ningún archivo del micro referencia ../ o la raíz (VISION 2.6.4)
  if grep -rn --include='*.js' --include='*.html' --include='*.css' -E '\.\./|src="[^"]*/micros/|href="[^"]*/micros/' "${dir}" >/dev/null 2>&1; then
    echo "  ❌ VIOLACIÓN de frontera: ${dir} referencia ../ o archivos de la raíz"
    grep -rn --include='*.js' --include='*.html' --include='*.css' -E '\.\./|src="[^"]*/micros/|href="[^"]*/micros/' "${dir}" || true
    FAIL=1
  else
    echo "  ✅ frontera OK (sin ../ ni refs a la raíz)"
  fi

  # config.json debe ser JSON válido
  if [[ -f "${dir}/config.json" ]] && ! python3 -c "import json;json.load(open('${dir}/config.json'))" 2>/dev/null; then
    echo "  ❌ ${dir}/config.json no es JSON válido"
    FAIL=1
  fi
done

if [[ "$FAIL" -eq 1 ]]; then
  echo "validate-micro: FALLO"
  exit 1
fi
echo "validate-micro: OK"
