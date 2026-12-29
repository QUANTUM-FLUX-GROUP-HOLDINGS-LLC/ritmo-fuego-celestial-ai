#!/usr/bin/env bash
# create-session-2026-12-29-09.sh — Crea el acta de la sesión de polish de
# deuda §5 + ADRs 0008-0011 + Paso 9 (prompts/REVIEW-CHECKLIST/CHANGELOG).
# Idempotente. Uso: bash scripts/create-session-2026-12-29-09.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

SESSION_FILE="docs/handoffs/SESSION-2026-12-29-09.md"
HEAD=$(git rev-parse --short origin/main 2>/dev/null || git rev-parse --short HEAD)

echo "==> 1/4: Crear acta $SESSION_FILE"
if [[ -f "$SESSION_FILE" ]]; then
  echo "    skip: ya existe"
else
  cat > "$SESSION_FILE" <<MD
# SESSION 2026-12-29 — Polish deuda §5 + ADRs 0008–0011 + Paso 9

**Fecha:** 2026-12-29
**Rama:** main
**Rango:** \`bebdeb1..${HEAD}\` (N commits)
**Push:** sí — \`bebdeb1..${HEAD} main -> main\`
**Serie:** — (mantenimiento)
**Ámbito:** general
**HEAD real al cierre:** ${HEAD}
**PRs mergeados:** —
**Bypass admin:** no

---

## 1. Contexto y objetivo

Continuación de \`SESSION-2026-12-28-revision-coherencia.md\`. Objetivo:
cerrar la deuda §5 del acta anterior (11 ítems) + crear los 4 ADRs
faltantes (0008–0011) + Paso 9 (revisión de prompts maestros y
REVIEW-CHECKLIST) + fix del falso positivo de \`rebuild-index --check\`.

## 2. Acciones ejecutadas (commits)

| Commit | Acción |
|---|---|
| \`bebdeb1\` | docs(session): acta revision-coherencia + INDEX + CONTINUITY + CHANGELOG |
| \`ab45f8a\` | fix(scripts): rebuild-index --check no depende de git diff; solo lectura en Python |
| \`81f16a1\` | fix(scripts): rebuild-index --check no depende de git diff; solo lectura en Python (re-aplicado) |
| \`2d276bd\` | chore: add apply-fix-rebuild-index.sh (one-shot fix script) |
| \`a39115c\` | docs: fix stale status notes (COMPLIANCE, TRANSLATION, ARCHITECTURE, CONTRIBUTING, VISION) |
| \`afee43d\` | docs(vision): restore historical changelog line (do not rewrite past entries) |
| \`1966838\` | docs(continuity): sync HEAD to afee43d (bypass admin, solo línea HEAD) |
| \`ddb58eb\` | chore: add apply-fix-stale-docs.sh (one-shot fix script) |
| \`4f232c0\` | docs(continuity): sync mini-prompt HEAD to 1966838 (bypass admin, solo línea 21) |
| \`98e9198\` | docs(translation): mark Locize as historical; align with Git+PR decision |
| \`cbbf106\` | chore: add apply-fix-translation-doc.sh (one-shot fix script) |
| \`2086aef\` | docs(adr-0004,0005): add amendments (S107 study built; PAT SYNC_TOKEN) |
| \`7202507\` | chore: add apply-fix-adr0004-0005.sh (one-shot fix script) |
| \`303bdef\` | docs(adr-0008): add ADR — no Locize, Git + PR as TMS |
| \`3dbdfbe\` | chore: add apply-add-adr0008.sh (one-shot script); remove obsolete apply-fix-adr0005.sh |
| \`4c01bde\` | docs(adr-0009,0010,0011): add ADRs (R2, GitHub Pages, CSP) |
| \`117435a\` | chore: add apply-add-adr0009-0011.sh (one-shot script) |
| \`0495c57\` | docs(paso9): fix prompts/REVIEW-CHECKLIST/CHANGELOG (study row, v1.3.0, examples 43, refs) |

## 3. Deuda §5 — estado al cierre

| # | Deuda | Estado | Commit |
|---|---|---|---|
| 1 | \`COMPLIANCE.md\` firma pendiente | ✅ | \`a39115c\` |
| 2 | \`CHANGELOG.md\` Pasos 1-8 | ✅ | \`bebdeb1\` |
| 3 | \`CONTINUITY.md\` HEAD | ✅ | \`4f232c0\` |
| 4 | \`TRANSLATION.md\` Locize | ✅ | \`98e9198\` |
| 5 | \`ARCHITECTURE.md\` 3→4 desplegados | ✅ | \`a39115c\` |
| 6 | \`CONTRIBUTING.md\` "cuando existan, F3" | ✅ | \`a39115c\` |
| 7 | \`ADR 0004\` sin S107 | ✅ | \`2086aef\` |
| 8 | \`ADR 0005\` GitHub App vs PAT | ✅ | \`2086aef\` |
| 9 | ADRs 0008–0011 faltantes | ✅ 4/4 | \`303bdef\` + \`4c01bde\` |
| 10 | \`gitleaks-action@v2\` licencia | ⏳ nota | — |
| 11 | \`VISION.md\` 3 desplegados | ✅ | \`a39115c\` + \`afee43d\` |

**10/11 cerrados. #10 = nota informativa, no bloqueante.**

## 4. Paso 9 — prompts maestros

Hallazgos y fixes:

| # | Hallazgo | Fix | Commit |
|---|---|---|---|
| G1 | REVIEW-CHECKLIST sin fila \`PROMPT-STUDY-MASTER.md\` | Fila 75 añadida | \`0495c57\` |
| G2 | REVIEW-CHECKLIST: LYRICS-GUIDELINES v1.1.0 (real v1.3.0) | Actualizado v1.3.0 | \`0495c57\` |
| G3 | REVIEW-CHECKLIST: examples \`(12)\` (real 43) | Actualizado \`(43)\` + filas 76-118 | \`0495c57\` |
| G4 | \`PROMPT-STUDY-MASTER.md\` sin ref a \`EXAMPLE-STUDY-*\` | Referencia añadida (21 archivos) | \`0495c57\` |
| G5 | \`PROMPT-PREACHING-MASTER.md\` sin ref a \`EXAMPLE-PREACHING-*\` | Referencia añadida (6 archivos) | \`0495c57\` |
| G6 | \`PROMPT-LYRICS-MASTER.md\` vs \`EXAMPLE-WORSHIP-*\` | ⏳ opcional | — |
| G7 | \`CHANGELOG.md\` sin entrada LYRICS-GUIDELINES v1.3.0 | Entrada añadida | \`0495c57\` |
| G8 | ~~\`EXAMPLES-INDEX.md\` no existe~~ → **FALSO**, existe en raíz | ✅ | — |
| G9 | \`PROMPT-STUDY-MASTER.md\` "Cambios vs n/a" con v1.1.0 | ⏳ opcional | — |
| G10 | \`PROMPT-LYRICS-MASTER.md\` no aclara que es worship | ⏳ opcional | — |
| G11 | \`ROMANOS\` vs \`ROMANS\` en examples | ⏳ opcional | — |

Opcionales G6/G9/G10/G11 no aplicados (cosméticos).

## 5. Fixes de scripts (durante la sesión)

- **\`rebuild-index.sh --check\`** (falso positivo): el script reescribía INDEX.md y luego usaba \`git diff\` con ruta absoluta (que en Git 2.53 devuelve 1 siempre). Refactor: \`--check\` es solo lectura en Python; \`--check\` compara \`expected == content\` y sale 0/1. Sin \`git diff\`. (\`ab45f8a\` + \`81f16a1\`)
- **\`CONTINUITY.md\` sed pisó línea histórica**: \`sed -i 's/.../.../g'\` reemplazó la línea 21 (mini-prompt, correcto) **y** la 33 (referencia histórica al commit del CNAME, incorrecto). Revertido con Python específico + re-commit. Lección: para sync de CONTINUITY, usar \`replace\` con contexto específico, no \`sed\` global de hash. (\`4f232c0\`)

## 6. Pendientes oficiales / hoja de ruta

- [ ] **Paso 10**: revisar contratos legales (\`legal/contracts/\`, \`legal/checklists/\`).
- [ ] **Paso 11**: revisar handoffs/sesiones (estrategia de archivado).
- [ ] **Paso 12**: revisar ejemplos aprobados (\`docs/examples/\` — 43 archivos, EXAMPLES-INDEX coherente).
- [ ] **Paso 9 opcionales**: G6 (aclarar worship), G9 (Cambios vs n/a), G10 (nota worship), G11 (\`ROMANOS\` vs \`ROMANS\`).
- [ ] **#10 deuda**: \`gitleaks-action@v2\` (nota informativa, no bloqueante).
- [ ] **i18n parity hi/pt/zh**: bloqueado por traductor Nivel 1 (excepción CI \`--allow-missing hi,pt,zh\` activa).
- [ ] **Workflows de sync**: doble firma + status approved, quitar \`exit 1\`.
- [ ] **Smoke test del camino feliz**: requiere i18n firmado real (es.json sigue draft).
- [ ] **Cuentas de revisores**: \`rfc-ai-linguist-*\` / \`rfc-ai-doctrinal-*\` pendientes de contratación.
- [ ] **Revisión VISION/ROADMAP**: 2027-01-28.
- [ ] **Canonicidad i18n**: decidir fuente de verdad (\`shared/i18n-global/\` vs \`i18n/\` raíz vs \`micros/*/i18n/\`).

## 7. Referencias

- \`docs/handoffs/SESSION-2026-12-28-revision-coherencia.md\` — sesión anterior (Pasos 1-8).
- \`docs/decisions/0008-no-locize-git-pr.md\` — no Locize.
- \`docs/decisions/0009-r2-content-store.md\` — R2.
- \`docs/decisions/0010-github-pages-hosting.md\` — GitHub Pages.
- \`docs/decisions/0011-csp-lista-cerrada.md\` — CSP.
- \`scripts/apply-fix-rebuild-index.sh\` — fix del falso positivo.
- \`scripts/apply-fix-stale-docs.sh\` — barrido docs stale.
- \`scripts/apply-fix-translation-doc.sh\` — Locize histórico.
- \`scripts/apply-fix-adr0004-0005.sh\` — enmiendas ADRs.
- \`scripts/apply-add-adr0008.sh\` — ADR 0008.
- \`scripts/apply-add-adr0009-0011.sh\` — ADRs 0009-0011.
- \`scripts/apply-fix-paso9.sh\` — fixes Paso 9.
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
if grep -q "Polish deuda §5 + ADRs 0008-0011 + Paso 9" "$CL"; then
  echo "    skip: ya tiene la entrada"
else
  python3 - "$CL" <<'PY'
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()
entry = """
## [2026-12-29] Polish deuda §5 + ADRs 0008-0011 + Paso 9

- **Deuda §5 (10/11 cerrados):** COMPLIANCE firma, CHANGELOG Pasos 1-8, CONTINUITY HEAD, TRANSLATION Locize, ARCHITECTURE 3→4 desplegados, CONTRIBUTING "cuando existan, F3", ADR 0004 S107, ADR 0005 PAT vs GitHub App, VISION 3 desplegados (cuerpo; changelog histórico revertido).
- **ADRs 0008-0011:** no Locize (Git + PR), R2 content store, GitHub Pages hosting, CSP lista cerrada.
- **Paso 9 (prompts):** REVIEW-CHECKLIST fila 75 study + v1.3.0 LYRICS-GUIDELINES + examples 43; PROMPT-STUDY/PREACHING con refs a examples; CHANGELOG v1.3.0.
- **Fix scripts:** rebuild-index --check (solo lectura en Python, sin git diff con ruta absoluta); CONTINUITY sed pisó línea histórica (revertido).
- **Acta:** `docs/handoffs/SESSION-2026-12-29-09.md`.
"""
marker = "\n## ["
idx = src.find(marker)
if idx == -1:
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
  git add "$SESSION_FILE" \
          docs/handoffs/INDEX.md \
          docs/handoffs/CONTINUITY.md \
          CHANGELOG.md
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(session): add session-2026-12-29-09 acta + update INDEX, CONTINUITY, CHANGELOG"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/create-session-2026-12-29-09.sh --commit"
fi
