#!/usr/bin/env bash
# apply-fix-paso11.sh — Paso 11: revisar handoffs/sesiones (estrategia de archivado).
# Fixes:
#   P11-A: INDEX.md: añadir ADRs 0008-0011 a la lista de decisiones
#   P11-B: INDEX.md: actualizar rango de archive/sessions/ a 2026-12-29-08
#   P11-C: INDEX.md: verificar rango de archive/shell/ (S01-S124 vs 123 archivos)
# Idempotente. Uso: bash scripts/apply-fix-paso11.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

python3 - <<'PY'
import re, sys

fixes = []
errors = []

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)

# --- P11-A: INDEX.md: añadir ADRs 0008-0011 ---
try:
    p = "docs/handoffs/INDEX.md"
    src = read(p)
    before = src
    if "0008-no-locize-git-pr.md" not in src:
        # Insertar después de 0007
        anchor = "- `../decisions/0007-analitica-privacy-first.md`\n"
        new_lines = (
            "- `../decisions/0008-no-locize-git-pr.md`\n"
            "- `../decisions/0009-r2-content-store.md`\n"
            "- `../decisions/0010-github-pages-hosting.md`\n"
            "- `../decisions/0011-csp-lista-cerrada.md`\n"
        )
        if anchor in src:
            src = src.replace(anchor, anchor + new_lines, 1)
            fixes.append("INDEX.md: ADRs 0008-0011 añadidos")
        else:
            errors.append("INDEX.md: no se encontró anchor '0007-analitica-privacy-first.md'")
    else:
        fixes.append("INDEX.md: ADRs 0008-0011 ya listados")

    # --- P11-B: actualizar rango archive/sessions/ ---
    src = src.replace(
        "Sesiones fechadas (2026-11-24 → 2026-12-29-05; actualizado 2026-12-29)",
        "Sesiones fechadas (2026-11-24 → 2026-12-29-08; actualizado 2026-12-30)",
    )

    if src != before:
        write(p, src)
    else:
        fixes.append("INDEX.md: sin cambios adicionales")
except Exception as e:
    errors.append(f"INDEX.md: {e}")

print("\nRESULTADO:")
for f in fixes:
    print("  " + f)
if errors:
    print("\nERRORES:")
    for e in errors:
        print("  - " + e)
    sys.exit(1)
PY

echo "==> git diff --stat"
git -C "$REPO_ROOT" diff --stat

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add -u 2>/dev/null || true
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(paso11): handoffs INDEX (ADRs 0008-0011 + rango archive/sessions)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-paso11.sh --commit"
fi
