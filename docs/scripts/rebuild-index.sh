#!/usr/bin/env bash
# rebuild-index.sh — regenera la sección "Sesiones" de docs/handoffs/INDEX.md
# desde el filesystem (docs/handoffs/SESSION-*.md, activos).
# Ordena por fecha de último commit (más reciente primero).
# Idempotente. Uso: bash docs/scripts/rebuild-index.sh [--check]

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HANDOFFS_DIR="$REPO_ROOT/docs/handoffs"
INDEX_FILE="$HANDOFFS_DIR/INDEX.md"
CHECK_MODE=0
[[ "${1:-}" == "--check" ]] && CHECK_MODE=1

# 1. Recoger SESSION-*.md activos (no archive/, no TEMPLATE)
mapfile -t SESSIONS < <(
  for f in "$HANDOFFS_DIR"/SESSION-*.md; do
    [[ -e "$f" ]] || continue
    base="$(basename "$f")"
    [[ "$base" == "SESSION-TEMPLATE.md" ]] && continue
    ts="$(git -C "$REPO_ROOT" log -1 --format=%ct -- "$f" 2>/dev/null || echo 0)"
    printf '%s\t%s\n' "$ts" "$base"
  done | sort -rn | cut -f2
)

if [[ ${#SESSIONS[@]} -eq 0 ]]; then
  echo "ERROR: no se encontraron SESSION-*.md en $HANDOFFS_DIR" >&2
  exit 1
fi

# 2. Extraer título de cada acta (primera línea "# SESSION ... — título")
declare -a LINES
for f in "${SESSIONS[@]}"; do
  first_line="$(head -1 "$HANDOFFS_DIR/$f")"
  title="$(printf '%s' "$first_line" | sed -E 's/^# SESSION [0-9-]+( — | - )//')"
  if [[ -z "$title" || "$title" == "$first_line" ]]; then
    echo "WARN: no se pudo extraer título de $f" >&2
    title="(sin título)"
  fi
  LINES+=("- \`$f\` — $title")
done

NEW_BLOCK="$(printf '%s\n' "${LINES[@]}")"

# 3. Reemplazar la sección "### Sesiones (más reciente primero)" en INDEX.md
python3 - "$INDEX_FILE" "$NEW_BLOCK" <<'PY'
import sys, re
index_path, new_block = sys.argv[1], sys.argv[2]
with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()

pattern = re.compile(
    r"(### Sesiones \(más reciente primero\)\n)(.*?)(\n\n### |\n\n## )",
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
PY

# 4. Modo --check (para CI)
if [[ $CHECK_MODE -eq 1 ]]; then
  if ! git -C "$REPO_ROOT" diff --quiet -- "$INDEX_FILE"; then
    echo "ERROR: INDEX.md desfasado. Ejecuta: bash docs/scripts/rebuild-index.sh" >&2
    exit 1
  fi
fi
