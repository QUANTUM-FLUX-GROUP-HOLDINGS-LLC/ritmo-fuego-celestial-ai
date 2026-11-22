#!/usr/bin/env bash
# Contract-driven micro validation (ROADMAP F3.5, rev 2 names).
# Reads required_files from the micro's metadata.json instead of a hardcoded
# list, so sermon (transcript.js) and meditation (timer.js) validate correctly.
set -euo pipefail

MICRO_DIR="${1:-}"
[[ -d "$MICRO_DIR" ]] || { echo "usage: validate-micro.sh <micro-path>"; exit 2; }

META="$MICRO_DIR/metadata.json"
[[ -f "$META" ]] || { echo "FAIL: missing metadata.json (contract holder)"; exit 1; }

REQUIRED=$(python3 -c "
import json; meta = json.load(open('$META'))
files = meta.get('required_files', [])
assert meta.get('synthetic_voice') is True, 'synthetic_voice must be true'
assert meta.get('ai_disclosure') == '100% AI-generated', 'ai_disclosure wrong'
print('\n'.join(files))
")

fail=0
while IFS= read -r f; do
  [[ -f "$MICRO_DIR/$f" ]] || { echo "MISSING: $MICRO_DIR/$f"; fail=1; }
done <<< "$REQUIRED"

# Boundary (V§2.6.2): a micro never references ../, the root, or other micros
if grep -rn --include='*.js' --include='*.html' --include='*.css' \
     -E '(fetch\(["'"'"'])(\.\./|\.\./\.\.)|(src|href)=["'"'"']\.\./' "$MICRO_DIR"; then
  echo "ISOLATION VIOLATION: reference outside the micro space"
  fail=1
fi

# Runtime fetches must resolve through config.json, never absolute content URLs
# except health_url/placeholders in metadata (non-code).
if grep -rn --include='*.js' -E 'https?://[a-z0-9.-]+/' "$MICRO_DIR" \
   | grep -v 'PLACEHOLDER' | grep -v '_comment'; then
  echo "WARNING: hardcoded absolute URL in runtime code — must build from config.json"
  fail=1
fi

[[ "$fail" -eq 0 ]] && echo "OK: $MICRO_DIR passes contract validation"
exit "$fail"
