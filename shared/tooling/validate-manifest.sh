#!/usr/bin/env bash
# JSON Schema validation of manifests (F0 stub; wired to ajv-cli in Phase 2/3).
set -euo pipefail
SCHEMA="${1:-shared/contracts/manifest.schema.json}"
MANIFEST="${2:-}"
[[ -f "$MANIFEST" ]] || { echo "usage: validate-manifest.sh <schema> <manifest.json>"; exit 2; }
echo "TODO(F2/F3): validate $MANIFEST against $SCHEMA with ajv-cli."
echo "Must reject: malformed sha256, missing watermark_id on audio, changelog > 10 entries."
exit 0
