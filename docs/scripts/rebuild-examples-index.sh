#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
EXAMPLES_DIR="$ROOT/docs/examples"
OUT="$ROOT/EXAMPLES-INDEX.md"

{
  echo "# Examples Index"
  echo
  echo "> Generado automáticamente por \`docs/scripts/rebuild-examples-index.sh\`."
  echo "> No editar a mano."
  echo
  echo "Total: $(ls -1 "$EXAMPLES_DIR"/*.md 2>/dev/null | wc -l) archivos"
  echo

  for vertical in MEDITATION PREACHING STUDY WORSHIP; do
    echo "## $vertical"
    echo
    files=$(ls -1 "$EXAMPLES_DIR"/EXAMPLE-"$vertical"-*.md 2>/dev/null || true)
    if [ -z "$files" ]; then
      echo "_Sin ejemplos._"
    else
      for f in $files; do
        name=$(basename "$f")
        echo "- [\`$name\`](docs/examples/$name)"
      done
    fi
    echo
  done

  echo "## Otros"
  echo
  for f in "$EXAMPLES_DIR"/EXAMPLE-*.md; do
    [ -e "$f" ] || continue
    name=$(basename "$f")
    case "$name" in
      EXAMPLE-MEDITATION-*|EXAMPLE-PREACHING-*|EXAMPLE-STUDY-*|EXAMPLE-WORSHIP-*) continue ;;
    esac
    echo "- [\`$name\`](docs/examples/$name)"
  done
} > "$OUT"

echo "OK: $OUT"
