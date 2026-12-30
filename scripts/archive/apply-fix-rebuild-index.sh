#!/usr/bin/env bash
# apply-fix-rebuild-index.sh — Fix idempotente de docs/scripts/rebuild-index.sh
# Bug: --check reescribía INDEX.md y luego usaba `git diff` con ruta absoluta,
# que en Git 2.53 devuelve 1 siempre (falso positivo "INDEX.md desfasado").
# Fix: --check compara contenido en Python (solo lectura, sin git diff).
#
# Uso: bash scripts/apply-fix-rebuild-index.sh [--commit]
set -euo pipefail

cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
TARGET="docs/scripts/rebuild-index.sh"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

echo "==> 1/4: Backup a /tmp"
cp "$TARGET" "/tmp/rebuild-index.sh.bak.$(date +%s)"
echo "    ok"

echo "==> 2/4: Reescribir bloque # 3 y eliminar # 4 (git diff)"

python3 - "$TARGET" <<'PY'
import re, sys

path = sys.argv[1]
src = open(path, encoding="utf-8").read()

# --- Bloque nuevo: # 3 (ramificado por CHECK_MODE) + sin # 4 ---
new_block = '''# 3. Reemplazar la sección "### Sesiones..." (o solo verificar en --check)
if [[ $CHECK_MODE -eq 1 ]]; then
  python3 - "$INDEX_FILE" "$NEW_BLOCK" <<'PYINNER'
import sys, re
index_path, new_block = sys.argv[1], sys.argv[2]
with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()
pattern = re.compile(
    r"(### Sesiones \\(más reciente primero\\)\\n)(.*?)(\\n\\n### |\\n\\n## )",
    re.DOTALL,
)
m = pattern.search(content)
if not m:
    print("ERROR: no se encontró la sección 'Sesiones (más reciente primero)'", file=sys.stderr)
    sys.exit(1)
expected = content[:m.start(2)] + new_block + content[m.end(2):]
if expected == content:
    print("INDEX ya está al día.")
    sys.exit(0)
print("ERROR: INDEX.md desfasado. Ejecuta: bash docs/scripts/rebuild-index.sh", file=sys.stderr)
sys.exit(1)
PYINNER
else
  python3 - "$INDEX_FILE" "$NEW_BLOCK" <<'PYINNER'
import sys, re
index_path, new_block = sys.argv[1], sys.argv[2]
with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()
pattern = re.compile(
    r"(### Sesiones \\(más reciente primero\\)\\n)(.*?)(\\n\\n### |\\n\\n## )",
    re.DOTALL,
)
m = pattern.search(content)
if not m:
    print("ERROR: no se encontró la sección 'Sesiones (más reciente primero)'", file=sys.stderr)
    sys.exit(1)
new_content = content[:m.start(2)] + new_block + content[m.end(2):]
if new_content == content:
    print("INDEX ya está al día.")
else:
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("INDEX actualizado.")
PYINNER
fi
'''

# Anclar desde el comentario "# 3." hasta el final del archivo
# (el bloque # 4 va justo después y se elimina).
m = re.search(r"^# 3\. .*$", src, re.MULTILINE)
if not m:
    print("ERROR: no se encontró el bloque '# 3.' en el script", file=sys.stderr)
    sys.exit(1)

src_new = src[:m.start()] + new_block
open(path, "w", encoding="utf-8").write(src_new)
print("    ok: bloque # 3 reescrito, # 4 eliminado")
PY

echo "==> 3/4: Verificar sintaxis y comportamiento"
bash -n "$TARGET"
echo "    bash -n OK"

echo "    prueba --check en estado actual (debe salir 0):"
if bash "$TARGET" --check; then
  echo "    exit 0 → OK"
else
  echo "    WARN: --check devolvió !=0 en estado actual; revisa a mano" >&2
fi

echo "    prueba sin --check (idempotente, no debe tocar INDEX):"
bash "$TARGET"
git -C "$REPO_ROOT" diff --quiet -- docs/handoffs/INDEX.md && echo "    INDEX sin cambios → OK" || echo "    WARN: INDEX cambió"

echo "==> 4/4: Estado"
git -C "$REPO_ROOT" status --short

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add "$TARGET"
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "fix(scripts): rebuild-index --check no depende de git diff; solo lectura en Python"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-rebuild-index.sh --commit"
fi
