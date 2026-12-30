#!/usr/bin/env bash
# create-session-2026-12-30-10.sh — Crea el acta del día 30 (Pasos 10-12)
# + rebuild INDEX + actualizar CONTINUITY + CHANGELOG.
# Idempotente. Uso: bash scripts/create-session-2026-12-30-10.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

SESSION_FILE="docs/handoffs/SESSION-2026-12-30-10.md"
HEAD=$(git rev-parse --short origin/main 2>/dev/null || git rev-parse --short HEAD)

echo "==> 1/4: Crear $SESSION_FILE"
if [[ -f "$SESSION_FILE" ]]; then
  echo "    skip: ya existe"
else
  cat > "$SESSION_FILE" <<'MD'
# SESSION 2026-12-30 — Pasos 10, 11, 12 (legal, handoffs, examples)

**Fecha:** 2026-12-30
**Rama:** main
**Rango:** `27b569a..HEAD` (N commits)
**Push:** sí — `27b569a..HEAD main -> main`
**Serie:** — (mantenimiento)
**Ámbito:** general
**HEAD real al cierre:** (se actualiza en CONTINUITY)
**PRs mergeados:** —
**Bypass admin:** no

---

## 1. Contexto y objetivo

Continuación de `SESSION-2026-12-29-09.md`. Objetivo: cerrar los Pasos 10
(contratos legales), 11 (handoffs/sesiones) y 12 (ejemplos aprobados) de
la revisión de coherencia, más los fixes pendientes de la sesión anterior
(heredoc roto del Paso 12).

## 2. Acciones ejecutadas (commits)

| Commit | Acción |
|---|---|
| `27b569a` | docs(paso10): legal contracts/checklists (Estado explícito, anexos v1.1.1, signatures nota) |
| `ac6dcdf` | chore: add apply-fix-paso10.sh (one-shot script) |
| `a4b0593` | docs(paso11): handoffs INDEX (ADRs 0008-0011 + rango archive/sessions) |
| `4813f31` | chore: add apply-fix-paso11.sh (one-shot script) |
| `b497411` | docs(paso12): add docs/examples/README.md (convención de nombres) |

## 3. Paso 10 — legal contracts/checklists

| Fix | Archivo | Cambio |
|---|---|---|
| P10-A | `legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md` | `**Estado:** 🔴 Pendiente de firma (contrato marco; 5 anexos por idioma)` |
| P10-B | `legal/contracts/annexes/{SPANISH,ENGLISH,PORTUGUESE,CHINESE,HINDI}-APPENDIX.md` | `v1.1.0` → `v1.1.1` (framework contract) |
| P10-C | `legal/volunteer-agreements/LEVEL-2-VOLUNTEER-AGREEMENT.md` | `**Estado:** 🔴 Pendiente (sin contrato firmado; acuerdo marco Nivel 2 para 5 idiomas)` |
| P10-D | `legal/contracts/signatures/README.md` | Nota "Estado de los hashes" (VOICE-CESSION firmado/PDF pendiente; LEVEL-1 pendiente; LEVEL-2 pendiente) |

**No aplicados (opcionales):** P10-E (CHANGELOG versiones), P10-F (SPANISH v1.1.2 vs otros v1.1.1).

## 4. Paso 11 — handoffs/sesiones

| Fix | Archivo | Cambio |
|---|---|---|
| P11-A | `docs/handoffs/INDEX.md` | ADRs 0008-0011 añadidos a la lista de decisiones |
| P11-B | `docs/handoffs/INDEX.md` | Rango de `archive/sessions/` actualizado a `2026-12-29-08` |

**Diagnóstico:** `archive/sessions/` 36 archivos, `archive/shell/` 123, `archive/original/` 29, `archive/esqueleto/` 4. Total 192 archivos históricos. Estrategia documentada en `docs/handoffs/README.md` (prefijos, reglas, errata embalsamada).

**No aplicados (opcionales):** P11-C (verificar rango shell S01-S124 vs 123 archivos), P11-D (README sin referencia a ADRs/runbooks).

## 5. Paso 12 — examples

| Fix | Archivo | Cambio |
|---|---|---|
| P12-A/B | `docs/examples/README.md` | **Creado** — documenta convención de nombres (ROMANOS vs ROMANS, cobertura por vertical, validación CI) |

**Estado:** 43 examples, todos `-APPROVED`, EXAMPLES-INDEX sincronizado (validación CI `validate-examples-index.yml` activa). Cobertura: WORSHIP 6, PREACHING 5, MEDITATION 9, STUDY 23.

**G11 (ROMANOS vs ROMANS) cubierto** por `docs/examples/README.md` — ya no es deuda.

## 6. Fix técnico — heredoc roto del Paso 12

El script `apply-fix-paso12.sh` original tenía heredoc anidado (`cat <<'MD'` dentro de `cat <<'BASH'` con bloques ` ``` `). El `cat` exterior cerró donde no debía, dejando caracteres uno-por-línea. **Se borró** y se recreó el README directamente con Python (`open(...).write("""...""")`). Lección: no anidar heredocs con ` ``` ` dentro.

## 7. Deuda §5 — estado al cierre

| # | Deuda | Estado | Commit |
|---|---|---|---|
| 1-9, 11 | (ver acta anterior) | ✅ | varios |
| 10 | `gitleaks-action@v2` licencia | ⏳ nota informativa, no bloqueante | — |

**10/11 cerrados. #10 = nota, no requiere acción.**

## 8. Pasos 9-12 — estado al cierre

| Paso | Estado | Commits |
|---|---|---|
| Paso 9 | ✅ | `0495c57` (sesión anterior) |
| Paso 10 | ✅ | `27b569a` + `ac6dcdf` |
| Paso 11 | ✅ | `a4b0593` + `4813f31` |
| Paso 12 | ✅ | `b497411` |

## 9. Pendientes oficiales / hoja de ruta

- [ ] **Opcionales Paso 9:** G6 (`PROMPT-LYRICS-MASTER` worship vs examples), G9 (`PROMPT-STUDY-MASTER` "Cambios vs n/a"), G10 (nota worship).
- [ ] **Opcionales Paso 10:** CHANGELOG versiones actuales, SPANISH v1.1.2 vs otros v1.1.1.
- [ ] **#10 deuda:** `gitleaks-action@v2` (nota informativa, no bloqueante).
- [ ] **i18n parity hi/pt/zh**: bloqueado por traductor Nivel 1 (excepción CI `--allow-missing hi,pt,zh` activa).
- [ ] **Workflows de sync**: doble firma + status approved, quitar `exit 1`.
- [ ] **Smoke test del camino feliz**: requiere i18n firmado real (es.json sigue draft).
- [ ] **Cuentas de revisores**: `rfc-ai-linguist-*` / `rfc-ai-doctrinal-*` pendientes de contratación.
- [ ] **Revisión VISION/ROADMAP**: 2027-01-28.
- [ ] **Canonicidad i18n**: decidir fuente de verdad.

## 10. Referencias

- `docs/handoffs/SESSION-2026-12-29-09.md` — sesión anterior (Pasos 9 + deuda §5 + ADRs).
- `docs/examples/README.md` — convención de nombres de examples.
- `legal/contracts/signatures/README.md` — estado de hashes.
- `scripts/apply-fix-paso10.sh`, `scripts/apply-fix-paso11.sh` — one-shot scripts.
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
if grep -q "Pasos 10, 11, 12 (legal, handoffs, examples)" "$CL"; then
  echo "    skip: ya tiene la entrada"
else
  python3 - "$CL" <<'PY'
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()
entry = """
## [2026-12-30] Pasos 10, 11, 12 (legal, handoffs, examples)

- **Paso 10 (legal):** Estado explícito en `LEVEL-1-REVIEWER-CONTRACT` y `LEVEL-2-VOLUNTEER-AGREEMENT`; 5 anexos `v1.1.0 -> v1.1.1` (framework contract); nota de estado de hashes en `signatures/README.md`.
- **Paso 11 (handoffs):** `docs/handoffs/INDEX.md` con ADRs 0008-0011 + rango `archive/sessions/` actualizado a `2026-12-29-08`.
- **Paso 12 (examples):** `docs/examples/README.md` creado (convención ROMANOS vs ROMANS, cobertura 43, validación CI).
- **Fix técnico:** heredoc anidado roto en `apply-fix-paso12.sh` — README recreado directamente con Python.
- **Acta:** `docs/handoffs/SESSION-2026-12-30-10.md`.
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
    git commit -m "docs(session): add session-2026-12-30-10 acta + update INDEX, CONTINUITY, CHANGELOG"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/create-session-2026-12-30-10.sh --commit"
fi
