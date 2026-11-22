#!/usr/bin/env bash
# Folder isolation + shell↔micro boundary (ROADMAP F3.5).
# F0 stub: full verification logic arrives with Phase 3.
set -euo pipefail

MICRO_DIR="${1:-}"
[[ -d "$MICRO_DIR" ]] || { echo "usage: validate-micro.sh <micro-path>"; exit 2; }

REQUIRED=(config.json index.html styles.css script.js engine.js maintenance.js router.js README.md)
fail=0
for f in "${REQUIRED[@]}"; do
  [[ -f "$MICRO_DIR/$f" ]] || { echo "MISSING: $MICRO_DIR/$f"; fail=1; }
done

# Boundary (VISION §2.6.2): a micro never references ../ or the root
if grep -rn --include='*.js' --include='*.html' -E '(\.\./|(from ["'"'"'])/(script|engine|styles))' "$MICRO_DIR"; then
  echo "ISOLATION VIOLATION: reference outside the micro space"
  fail=1
fi

exit "$fail"
