#!/usr/bin/env bash
# validate-manifest.sh — valida formato de manifiestos y metadata (ROADMAP F2.6, VISION 4.6-4.7)
# El CI del repo público valida FORMATO (sha256:[64hex], watermark_id, changelog <= 10),
# no recalcula hashes (eso es del pipeline, VISION 4.7).
set -euo pipefail

FAIL=0
SHACOUNT=64

check_hash() {
  local label="$1" val="$2"
  if [[ ! "$val" =~ ^sha256:[a-f0-9]{64}$ ]]; then
    echo "  ❌ ${label}: hash inválido '${val}' (esperado sha256:[${SHACOUNT} hex])"
    FAIL=1
  fi
}

# metadata.json y manifest.json en el repo
FILES=$(find micros docs -type f \( -name 'metadata.json' -o -name 'manifest.json' \) 2>/dev/null || true)
if [[ -z "$FILES" ]]; then
  echo "INFO: sin manifiestos aún (llegan con contenido, Fase 2+) — nada que validar."
  exit 0
fi

for f in $FILES; do
  echo "--- ${f} ---"
  if ! python3 - "$f" <<'PY'
import json, re, sys
f = sys.argv[1]
d = json.load(open(f))
errors = []

def hash_ok(v):
    return isinstance(v, str) and re.fullmatch(r'sha256:[a-f0-9]{64}', v) is not None

# metadata.json (nivel álbum)
if 'hashes' in d:
    for kind, v in d['hashes'].items():
        if kind not in ('audio', 'video', 'image'):
            errors.append(f"hash no permitido '{kind}' (solo audio/video/image — VISION 4.6)")
        elif v is not None and not hash_ok(v):
            errors.append(f"hashes.{kind} inválido")
    if not d['hashes'].get('audio'):
        errors.append("hashes.audio obligatorio")
# changelog recortado a 10
cl = d.get('changelog', [])
if len(cl) > 10:
    errors.append(f"changelog tiene {len(cl)} entradas (máx 10 — trim-changelog, VISION 4.5)")
# tracks de manifest: watermark_id obligatorio en 100% (ADR 0002)
for t in d.get('tracks', []):
    wid = t.get('watermark_id', '')
    if not re.fullmatch(r'(ritmo-worship|ritmo-preaching|ritmo-meditation|ritmo-study):[a-z0-9-]+:[a-z0-9-]+:[a-z]{2}:\d+\.\d+\.\d+', wid):
        errors.append(f"track {t.get('track_id','?')}: watermark_id ausente o inválido: '{wid}'")
    if t.get('sha256') and not hash_ok(t['sha256']):
        errors.append(f"track {t.get('track_id','?')}: sha256 inválido")

for e in errors:
    print(f"  ❌ {e}")
sys.exit(1 if errors else 0)
PY
  then
    FAIL=1
  else
    echo "  ✅ formato OK"
  fi
done

if [[ "$FAIL" -eq 1 ]]; then
  echo "validate-manifest: FALLO"
  exit 1
fi
echo "validate-manifest: OK"
