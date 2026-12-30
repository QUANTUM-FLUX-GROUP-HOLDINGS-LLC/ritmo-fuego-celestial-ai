#!/usr/bin/env bash
# apply-step5.sh — Actualiza comentarios desactualizados, añade validación de
# data/index.json syntax, y documenta el estado de los schemas.
# Idempotente. Uso: bash scripts/apply-step5.sh [--commit]
set -euo pipefail

cd "$(dirname "$0")/.."
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

echo "==> 1/4: Actualizar comentarios de validate-timeline.yml"
WF=.github/workflows/validate-timeline.yml
if grep -q "25/25" "$WF"; then
  sed -i 's/25\/25/35\/35/g' "$WF"
  echo "    ok: 25/25 → 35/35"
else
  echo "    skip: ya actualizado"
fi
if grep -q "(18: study+meditation+worship)" "$WF"; then
  sed -i 's/(18: study+meditation+worship)/(43: study+meditation+worship+preaching)/g' "$WF"
  echo "    ok: 18 → 43 (dialectos)"
else
  echo "    skip: ya actualizado"
fi

echo "==> 2/4: Actualizar comentario de validate-timeline-ci.sh"
CI=shared/tooling/validate-timeline-ci.sh
if grep -q "37 EXAMPLE-\*" "$CI"; then
  sed -i 's/37 EXAMPLE-\*/43 EXAMPLE-*/' "$CI"
  echo "    ok: 37 → 43 EXAMPLE-*"
else
  echo "    skip: ya actualizado"
fi

echo "==> 3/4: Añadir validación de data/index.json syntax en validate-micro.sh"
VM=shared/tooling/validate-micro.sh
if grep -q "data/index.json no es JSON válido" "$VM"; then
  echo "    skip: ya tiene la validación"
else
  # Insertar el bloque justo antes del cierre del for (después del bloque de config.json)
  python3 - "$VM" <<'PY'
import sys, re
path = sys.argv[1]
src = open(path, encoding="utf-8").read()
needle = '''  # config.json debe ser JSON válido
  if [[ -f "${dir}/config.json" ]] && ! python3 -c "import json;json.load(open('${dir}/config.json'))" 2>/dev/null; then
    echo "  ❌ ${dir}/config.json no es JSON válido"
    FAIL=1
  fi
'''
addition = needle + '''
  # data/index.json debe ser JSON válido
  if [[ -f "${dir}/data/index.json" ]] && ! python3 -c "import json;json.load(open('${dir}/data/index.json'))" 2>/dev/null; then
    echo "  ❌ ${dir}/data/index.json no es JSON válido"
    FAIL=1
  fi
'''
if needle not in src:
    print("    ERROR: no encontré el bloque de config.json en validate-micro.sh", file=sys.stderr)
    sys.exit(1)
src = src.replace(needle, addition, 1)
open(path, "w", encoding="utf-8").write(src)
print("    ok: validación de data/index.json añadida")
PY
fi

echo "==> 4/4: Crear shared/contracts/README.md con estado de schemas"
README=shared/contracts/README.md
if [[ -f "$README" ]]; then
  echo "    skip: ya existe"
else
  cat > "$README" <<'MD'
# shared/contracts/ — Schemas JSON

Estado de cada schema: activo (usado por un validador) o aspiracional
(describe estructura futura, aún no usada).

| Schema | Estado | Uso |
|---|---|---|
| `config.schema.json` | ✅ Activo | `validate-contracts.py` — `config.json` (shell + micros) |
| `health.schema.json` | ✅ Activo | `validate-contracts.py` — `micros/*/health.json` |
| `index.schema.json` | ✅ Activo | `validate-contracts.py` — `index.json` raíz |
| `metadata.schema.json` | 🟡 Aspiracional | Metadata de álbum (con `hashes`). Hoy `metadata.json` es de nivel build (sin `album_id` ni `hashes`). Se usará cuando el pipeline F2.1 publique audio real. |
| `manifest.schema.json` | 🟡 Aspiracional | Manifest por álbum (un archivo por álbum). Hoy `data/index.json` es un índice agregado con `series[]`/`albums[]` anidados. Se usará cuando F2.1 genere manifests individuales. |
| `timeline.schema.json` | 🟡 Aspiracional | Documenta la estructura del `timeline[]` embebido en los `EXAMPLE-*.md`. El validador `validate_timeline.py` usa regex sobre el texto, no carga este schema. Refactor pendiente. |
| `preaching-timeline.schema.json` | 🟡 Aspiracional | Ídem, específico de preaching. |

## Notas

- Los schemas **activos** se validan en CI con `validate-contracts.py`.
- Los schemas **aspiracionales** son documentación de la estructura futura.
  No se validan hoy porque la estructura que describen no existe todavía
  (o porque el validador usa otra técnica). No eliminarlos: son referencia
  para el pipeline F2.1 y para el refactor pendiente del validador de timelines.

## Acoplamiento conocido

Los schemas `health.schema.json`, `metadata.schema.json`, `manifest.schema.json`
y el regex de `validate-manifest.sh` hardcodean los 4 micros actuales
(`ritmo-worship`, `ritmo-preaching`, `ritmo-meditation`, `ritmo-study`).
Si se añade un 5º micro, hay que actualizar los 4 lugares. Mejora futura:
extraer la lista a un solo archivo (p. ej. `shared/contracts/micros.json`).
MD
  echo "    ok: README.md creado"
fi

echo
echo "==> Verificación"
echo "--- validate-micro.sh ---"
bash shared/tooling/validate-micro.sh 2>&1 | tail -3
echo "--- validate-timeline-ci.sh ---"
bash shared/tooling/validate-timeline-ci.sh 2>&1 | tail -2
echo "--- test_validate_timeline.py ---"
python3 docs/scripts/test_validate_timeline.py 2>&1 | tail -2
echo "--- validate-contracts.py ---"
python3 shared/tooling/scripts/validate-contracts.py 2>&1 | tail -2

echo
echo "==> git status"
git status --short

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add .github/workflows/validate-timeline.yml \
          shared/tooling/validate-timeline-ci.sh \
          shared/tooling/validate-micro.sh \
          shared/contracts/README.md
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(validators): update stale comments + validate data/index.json syntax + document schema status"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-step5.sh --commit"
fi
