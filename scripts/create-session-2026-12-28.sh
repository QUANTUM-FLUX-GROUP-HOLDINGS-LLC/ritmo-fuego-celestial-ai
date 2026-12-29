#!/usr/bin/env bash
# create-session-2026-12-28.sh — Crea el acta de la sesión de revisión de coherencia
# (Pasos 1-8) y actualiza INDEX, CONTINUITY, CHANGELOG.
# Idempotente. Uso: bash scripts/create-session-2026-12-28.sh [--commit]
set -euo pipefail

cd "$(dirname "$0")/.."
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

SESSION_FILE="docs/handoffs/SESSION-2026-12-28-revision-coherencia.md"
HEAD=$(git rev-parse --short origin/main 2>/dev/null || git rev-parse --short HEAD)

echo "==> 1/4: Crear acta de sesión"
if [[ -f "$SESSION_FILE" ]]; then
  echo "    skip: ya existe"
else
  cat > "$SESSION_FILE" <<MD
# SESSION 2026-12-28 — Revisión de coherencia (Pasos 1-8)

**Fecha:** 2026-12-28
**Rama:** main
**Rango:** \`a40007d..${HEAD}\` (N commits)
**Push:** sí — \`a40007d..${HEAD} main -> main\`
**Serie:** — (mantenimiento)
**Ámbito:** general
**HEAD real al cierre:** ${HEAD}
**PRs mergeados:** —
**Bypass admin:** no

---

## 1. Contexto y objetivo

Revisión de coherencia completa del repo (Pasos 1-8): higiene, configuración
raíz, micros, i18n, validadores, scripts/CI, gobernanza, ADRs. Objetivo:
detectar y corregir inconsistencias, alinear documentación con código, y
registrar deuda técnica.

## 2. Hallazgos de la auditoría (entrada de la sesión)

| # | Hallazgo | Severidad |
|---|---|---|
| 1 | 4 sesiones archivadas sin commitear (rename limpio) | 🟢 menor |
| 2 | \`.nojekyll\` ausente (Jekyll procesa \`.md\` como páginas) | 🟡 moderado |
| 3 | \`index.json\` en \`built\` tras deploy a R2 ya hecho (F1.2) | 🔴 crítico |
| 4 | Desbalance i18n hi/pt/zh en 3 micros (PR #90, plantilla worship) | 🟡 moderado |
| 5 | \`validate-i18n-parity.py\` no existía; CI no validaba paridad | 🟡 moderado |
| 6 | Comentarios desactualizados (25/25 vs 35/35, 37 vs 43 EXAMPLE-*) | 🟢 menor |
| 7 | \`sync-to-public.yml\` con 12 issues (concurrency, mkdir, pull) | 🟡 moderado |
| 8 | \`security.yml\` casi vacío (solo checkout) | 🟡 moderado |
| 9 | \`scheduled-healthcheck.yml\` sin notificación real (solo echo) | 🟢 menor |
| 10 | \`create-pipeline-repo.sh\` con línea duplicada | 🟢 menor |
| 11 | \`SESSION-2026-12-28-i18n-parity.md\` con título mal formateado | 🟢 menor |
| 12 | \`EXAMPLES-CHANGELOG.md\` con título incorrecto | 🟢 menor |
| 13 | \`docs/decisions/\` sin README ni template | 🟢 menor |
| 14 | \`COMPLIANCE.md\` dice "firma pendiente" pero contrato firmado 2026-12-06 | 🟡 moderado |

## 3. Acciones ejecutadas (commits)

| Commit | Acción |
|---|---|
| \`5cb4b24\` | \`docs(handoffs): archive 4 sessions\` — rename de 4 sesiones a \`archive/sessions/\` |
| \`c19034f\` | \`chore: add .nojekyll\` — deshabilita Jekyll en GitHub Pages |
| \`f962bb6\` | \`docs(micros): remove duplicated version line in README\` |
| \`98b4f13\` | \`chore(index): mark 4 micros as built\` — **revertido en \`21202c5\`** |
| \`b8fc8c9\` | \`docs(micros): fix i18n language count (5 MVP, 30 roadmap)\` |
| \`8e1e8a0\` | \`feat(i18n): add parity validator + document hi/pt/zh desbalance bug\` |
| \`5ab9631\` | \`fix(i18n): fix validator root path + wire parity check into CI\` |
| \`4535636\` | \`ci(i18n): wire parity check + validate micros i18n in validate-legal-i18n\` |
| \`2ba8c6f\` | \`docs(validators): update stale comments + validate data/index.json syntax + document schema status\` |
| \`8a8f5c3\` | \`chore: add apply-step5.sh (idempotent update script)\` |
| \`a40007d\` | \`fix(pipeline): remove duplicated secrets echo line\` |
| \`8ddf900\` | \`ci: fix sync-to-public + security + TODO notification + remove dup echo\` |
| \`21202c5\` | \`Revert "chore(index): mark 4 micros as built..."\` — \`index.json\` vuelve a \`active\` |
| \`7764f1c\` | \`docs(handoffs): rebuild INDEX after adding i18n-parity session\` |
| \`64ff578\` | \`docs: fix session title format + EXAMPLES-CHANGELOG title + rebuild handoffs INDEX\` |
| \`ec30221\` | \`docs(adr): add README index + 0000 template + update ADR 0003 status\` |

## 4. Archivos creados/modificados

**Creados:**
- \`.nojekyll\`
- \`shared/tooling/scripts/validate-i18n-parity.py\`
- \`shared/contracts/README.md\`
- \`scripts/apply-step5.sh\`
- \`scripts/apply-step6.sh\`
- \`docs/handoffs/SESSION-2026-12-28-i18n-parity.md\`
- \`docs/decisions/README.md\`
- \`docs/decisions/0000-template.md\`
- \`docs/handoffs/SESSION-2026-12-28-revision-coherencia.md\` (este archivo)

**Modificados:**
- \`index.json\` (revertido a \`active\`)
- \`micros/README.md\` (5 idiomas MVP, no 30)
- \`.github/workflows/validate-legal-i18n.yml\` (paridad + micros i18n)
- \`.github/workflows/validate-timeline.yml\` (comentarios 35/35, 43)
- \`.github/workflows/sync-to-public.yml\` (concurrency, mkdir, pull --rebase, checkout@v7)
- \`.github/workflows/security.yml\` (npm audit + gitleaks)
- \`.github/workflows/scheduled-healthcheck.yml\` (TODO notificación)
- \`shared/tooling/validate-micro.sh\` (validación data/index.json syntax)
- \`shared/tooling/validate-timeline-ci.sh\` (comentario 43 EXAMPLE-*)
- \`docs/scripts/create-pipeline-repo.sh\` (línea duplicada eliminada)
- \`EXAMPLES-CHANGELOG.md\` (título corregido)
- \`docs/handoffs/SESSION-2026-12-28-i18n-parity.md\` (título con espacio tras SESSION)
- \`docs/handoffs/INDEX.md\` (rebuild)
- \`docs/decisions/0003-c2pa-content-credentials.md\` (estado actualizado)

## 5. Deuda técnica registrada (no bloqueante)

- \`COMPLIANCE.md\` §2.2: dice "🔴 Firma pendiente" pero contrato firmado 2026-12-06.
- \`CHANGELOG.md\`: sin entrada para Pasos 1-8 (se añade en este commit).
- \`CONTINUITY.md\`: HEAD desactualizado (se actualiza en este commit).
- \`TRANSLATION.md\`: describe flujo con Locize y luego dice "no usar Locize" (inconsistencia interna).
- \`ARCHITECTURE.md\`: dice "3 desplegados + study en F6.5" pero los 4 están desplegados (health en R2 \`ok\`).
- \`CONTRIBUTING.md\`: dice "validar micros (cuando existan, F3)" — los micros ya existen.
- \`docs/PIPELINE-OPS.md\`: copia/referencia del repo pipeline; verificar sincronización.
- \`ADR 0004\`: "Estado de ejecución" no menciona S107 (micro ya construido).
- \`ADR 0005\`: menciona GitHub App pero \`sync-to-public.yml\` usa PAT \`SYNC_TOKEN\`.
- ADRs faltantes: "no usar Locize" (0008), "R2 como content store" (0009), "GitHub Pages como hosting" (0010), "CSP de lista cerrada" (0011).
- \`gitleaks-action@v2\`: puede pedir licencia en orgs privadas; en repo público debería funcionar.

## 6. Pendientes oficiales / hoja de ruta

- [ ] **Paso 9**: revisar prompts maestros (\`docs/prompts/\`).
- [ ] **Paso 10**: revisar contratos legales (\`legal/contracts/\`, \`legal/checklists/\`).
- [ ] **Paso 11**: revisar handoffs/sesiones (estrategia de archivado).
- [ ] **Paso 12**: revisar ejemplos aprobados (\`docs/examples/\`).
- [ ] Corregir deuda técnica listada en §5 (no urgente).
- [ ] Crear ADRs faltantes (0008-0011) si se decide.

## 7. Referencias

- \`docs/handoffs/SESSION-2026-12-28-i18n-parity.md\` — sesión del bug i18n parity.
- \`docs/decisions/README.md\` — índice de ADRs.
- \`shared/contracts/README.md\` — estado de schemas.
- \`scripts/apply-step5.sh\`, \`scripts/apply-step6.sh\` — scripts idempotentes.
MD
  echo "    ok: $SESSION_FILE creado"
fi

echo "==> 2/4: Rebuild docs/handoffs/INDEX.md"
bash docs/scripts/rebuild-index.sh

echo "==> 3/4: Actualizar CONTINUITY.md (HEAD real)"
CT=docs/handoffs/CONTINUITY.md
if grep -q "HEAD origin/main = ${HEAD}" "$CT"; then
  echo "    skip: ya tiene el HEAD ${HEAD}"
else
  # Actualizar la línea "Repo público: ritmo-fuego-celestial-ai — HEAD origin/main = ..."
  python3 - "$CT" "$HEAD" <<'PY'
import sys, re
path, head = sys.argv[1], sys.argv[2]
src = open(path, encoding="utf-8").read()
src = re.sub(
    r"(\*\*Repo público:\*\* ritmo-fuego-celestial-ai — HEAD origin/main = )[0-9a-f]+",
    r"\g<1>" + head,
    src,
    count=1,
)
open(path, "w", encoding="utf-8").write(src)
print("    ok: HEAD actualizado a " + head)
PY
fi

echo "==> 4/4: Añadir entrada a CHANGELOG.md"
CL=CHANGELOG.md
if grep -q "Revisión de coherencia — Pasos 1-8" "$CL"; then
  echo "    skip: ya tiene la entrada"
else
  # Insertar después de la primera línea "# CHANGELOG.md — Historial de Versiones del Repo"
  python3 - "$CL" <<'PY'
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()
entry = """
## [2026-12-28] Revisión de coherencia — Pasos 1-8

- **Paso 1 (higiene):** archivadas 4 sesiones en `docs/handoffs/archive/sessions/`.
- **Paso 2 (config):** añadido `.nojekyll` (deshabilita Jekyll en GitHub Pages).
- **Paso 3 (micros):** revertido `built → active` en `index.json` (F1.2 deploy a R2 ya hecho, per `165d527`).
- **Paso 4 (i18n):** añadido `validate-i18n-parity.py` + wireado en `validate-legal-i18n.yml`; documentado bug hi/pt/zh (PR #90); corregido "30 idiomas" → "5 idiomas MVP" en `micros/README.md`.
- **Paso 5 (validadores):** actualizados comentarios (35/35 tests, 43 timelines); añadida validación de `data/index.json` syntax en `validate-micro.sh`; creado `shared/contracts/README.md`.
- **Paso 6 (CI):** arreglado `sync-to-public.yml` (concurrency global, mkdir -p, pull --rebase, checkout@v7); implementado `security.yml` (npm audit + gitleaks); añadido TODO de notificación en `scheduled-healthcheck.yml`; eliminada línea duplicada en `create-pipeline-repo.sh`.
- **Paso 7 (docs):** corregido título de `EXAMPLES-CHANGELOG.md`; corregido formato de `SESSION-2026-12-28-i18n-parity.md`; rebuild `docs/handoffs/INDEX.md`.
- **Paso 8 (ADRs):** creado `docs/decisions/README.md` + `0000-template.md`; actualizado ADR 0003 (estado).
- **Acta:** `docs/handoffs/SESSION-2026-12-28-revision-coherencia.md`.
"""
# Insertar después del primer "## [" existente o después de la primera línea
marker = "\n## ["
idx = src.find(marker)
if idx == -1:
    # No hay entradas previas: insertar después de la primera línea
    lines = src.split("\n", 1)
    src = lines[0] + "\n" + entry + (lines[1] if len(lines) > 1 else "")
else:
    src = src[:idx] + entry + src[idx:]
open(path, "w", encoding="utf-8").write(src)
print("    ok: entrada añadida a CHANGELOG.md")
PY
fi

echo
echo "==> Verificación"
echo "--- rebuild-index --check ---"
bash docs/scripts/rebuild-index.sh --check; echo "exit: $?"
echo "--- git status ---"
git status --short

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add docs/handoffs/SESSION-2026-12-28-revision-coherencia.md \
          docs/handoffs/INDEX.md \
          docs/handoffs/CONTINUITY.md \
          CHANGELOG.md
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(session): add revision-coherencia session acta + update INDEX, CONTINUITY, CHANGELOG"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/create-session-2026-12-28.sh --commit"
fi
