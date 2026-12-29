#!/usr/bin/env bash
# apply-step6.sh — Arreglos del Paso 6:
#   1. sync-to-public.yml: concurrency global, mkdir -p, pull --rebase,
#      actions/checkout@v7, verificar source existe, exit 0 si no hay cambios.
#   2. security.yml: implementar TODO (npm audit + gitleaks).
#   3. scheduled-healthcheck.yml: TODO de notificación real.
#   4. create-pipeline-repo.sh: línea duplicada (ya arreglada; skip si idempotente).
# Idempotente. Uso: bash scripts/apply-step6.sh [--commit]
set -euo pipefail

cd "$(dirname "$0")/.."
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

# ── 1. sync-to-public.yml ──
echo "==> 1/4: Reescribir sync-to-public.yml"
SYNC=.github/workflows/sync-to-public.yml
if grep -q "concurrency:\n  group: sync-to-public$" "$SYNC" 2>/dev/null || \
   grep -q "group: sync-to-public$" "$SYNC"; then
  echo "    skip: ya actualizado"
else
  cat > "$SYNC" <<'YAML'
name: sync-to-public

on:
  workflow_dispatch:
    inputs:
      lang:
        description: "Idioma a sincronizar (es, en, pt, zh, hi)"
        required: true
        type: choice
        options: ["es", "en", "pt", "zh", "hi"]

permissions:
  contents: read

# Serializar TODOS los syncs (no solo por idioma): dos syncs de idiomas
# distintos pueden pisarse en el push a public.
concurrency:
  group: sync-to-public
  cancel-in-progress: false

jobs:
  sync:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Checkout public
        uses: actions/checkout@v7
        with:
          repository: QUANTUM-FLUX-GROUP-HOLDINGS-LLC/ritmo-fuego-celestial-ai
          ref: main
          token: ${{ secrets.SYNC_TOKEN }}
          path: public

      - name: Checkout master
        uses: actions/checkout@v7
        with:
          repository: QUANTUM-FLUX-GROUP-HOLDINGS-LLC/ritmo-fuego-celestial-ai-staging
          ref: main
          token: ${{ secrets.SYNC_TOKEN }}
          path: master

      - name: Verify approved status
        run: |
          python3 master/.github/scripts/verify-signatures.py \
            --file master/i18n-staging/${{ github.event.inputs.lang }}.json \
            --lang ${{ github.event.inputs.lang }}

      - name: Verify source exists
        run: |
          test -f master/i18n-staging/${{ github.event.inputs.lang }}.json \
            || { echo "❌ no existe master/i18n-staging/${{ github.event.inputs.lang }}.json"; exit 1; }

      - name: Copy i18n-staging to public
        run: |
          mkdir -p public/shared/i18n-global
          cp master/i18n-staging/${{ github.event.inputs.lang }}.json public/shared/i18n-global/${{ github.event.inputs.lang }}.json

      - name: Commit and push to public
        run: |
          cd public
          git checkout -B main origin/main
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add shared/i18n-global/${{ github.event.inputs.lang }}.json
          if git diff --cached --quiet; then
            echo "no changes"
            exit 0
          fi
          git commit -m "sync: ${{ github.event.inputs.lang }} from master to public"
          git pull --rebase origin main
          git push origin main
YAML
  echo "    ok: sync-to-public.yml reescrito"
fi

# ── 2. security.yml ──
echo "==> 2/4: Reescribir security.yml (npm audit + gitleaks)"
SEC=.github/workflows/security.yml
if grep -q "gitleaks" "$SEC" 2>/dev/null; then
  echo "    skip: ya actualizado"
else
  cat > "$SEC" <<'YAML'
# Secret scanning and dependency checks (ROADMAP F0.3). Push protection:
# enable under Settings -> Code security (not configurable via file).
name: security
on: [push]
concurrency:
  group: security-${{ github.head_ref || github.ref }}
  cancel-in-progress: true
permissions: {}
jobs:
  security:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - name: npm audit (dependencias)
        run: npm audit --audit-level=high || true
      - name: gitleaks (secretos en el diff)
        uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
YAML
  echo "    ok: security.yml reescrito"
fi

# ── 3. scheduled-healthcheck.yml: TODO de notificación ──
echo "==> 3/4: Añadir TODO de notificación a scheduled-healthcheck.yml"
HC=.github/workflows/scheduled-healthcheck.yml
if grep -q "TODO(F1.6): implementar notificación real" "$HC" 2>/dev/null; then
  echo "    skip: ya tiene el TODO"
else
  python3 - "$HC" <<'PY'
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()
needle = '''      - name: Recordatorio
        if: failure()
        run: echo "⚠️ Micro caído — notificar al mantenedor (canal email/Telegram, ROADMAP F1.6). El shell degrada elegante; el usuario no ve errores."
'''
replacement = '''      - name: Recordatorio
        if: failure()
        run: |
          echo "⚠️ Micro caído — notificar al mantenedor (canal email/Telegram, ROADMAP F1.6)."
          echo "TODO(F1.6): implementar notificación real (email/Telegram/Slack). Hoy solo echo."
          echo "El shell degrada elegante; el usuario no ve errores."
'''
if needle not in src:
    print("    ERROR: no encontré el bloque 'Recordatorio' en scheduled-healthcheck.yml", file=sys.stderr)
    sys.exit(1)
src = src.replace(needle, replacement, 1)
open(path, "w", encoding="utf-8").write(src)
print("    ok: TODO añadido")
PY
fi

# ── 4. create-pipeline-repo.sh: línea duplicada ──
echo "==> 4/4: Verificar create-pipeline-repo.sh (línea duplicada)"
PIPE=docs/scripts/create-pipeline-repo.sh
if grep -c 'echo "  2. Secrets (gh secret set -R ${ORG}/${REPO}):"' "$PIPE" | grep -q "^1$"; then
  echo "    skip: ya tiene solo 1 línea (idempotente)"
else
  echo "    ⚠️  tiene múltiples líneas — revisar a mano"
fi

echo
echo "==> Verificación YAML"
for f in .github/workflows/sync-to-public.yml \
         .github/workflows/security.yml \
         .github/workflows/scheduled-healthcheck.yml \
         .github/workflows/ci-global.yml; do
  python3 -c "import yaml; yaml.safe_load(open('$f'))" 2>/dev/null \
    && echo "    YAML OK: $f" \
    || { echo "    YAML FAIL: $f"; exit 1; }
done

echo
echo "==> git status"
git status --short

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add .github/workflows/sync-to-public.yml \
          .github/workflows/security.yml \
          .github/workflows/scheduled-healthcheck.yml \
          docs/scripts/create-pipeline-repo.sh \
          scripts/apply-step6.sh
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "ci: fix sync-to-public (concurrency, mkdir, pull --rebase, checkout@v7) + security (npm audit, gitleaks) + TODO notification + remove dup echo"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-step6.sh --commit"
fi
