#!/usr/bin/env bash
# apply-fix-i18n-docs.sh — A+C: documentar i18n parity (excepción CI) + canonicidad
# de las 3 ubicaciones i18n en docs/TRANSLATION.md.
# Idempotente. Uso: bash scripts/apply-fix-i18n-docs.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

python3 - <<'PY'
import re, sys

p = "docs/TRANSLATION.md"
src = open(p, encoding="utf-8").read()
before = src

# --- A: i18n parity ---
if "Estado de la excepción i18n parity" not in src:
    section = """

## Estado de la excepción i18n parity (hi/pt/zh)

**Deuda activa:** los micros `ritmo-meditation`, `ritmo-preaching` y
`ritmo-study` tienen desbalance de claves i18n entre es/en y hi/pt/zh:

- `es/en` tienen las claves específicas de cada vertical (p.ej. `ui.meditations_unit_*`,
  `header.audience_nav` en meditation).
- `hi/pt/zh` tienen las claves del molde worship (`ui.albums`, `ui.genre_label`,
  `ui.tracks_unit_*`, `header.genre_nav`), que son incorrectas para esos micros.

**Causa raíz:** PR #90 (commit `356e43e`, 2026-12-27) añadió hi/pt/zh a los 4 micros
traduciendo contra la plantilla de worship en lugar de la plantilla específica de cada
vertical. en/es se habían actualizado el 2026-12-20 (S119) con las claves correctas.

**Excepción CI activa:** `.github/workflows/validate-legal-i18n.yml:43` llama al
validador con `--allow-missing hi,pt,zh`. Es una excepción temporal.

**Cómo se cierra:** re-traducir hi/pt/zh de meditation, preaching y study contra
`es.json` de cada micro. Requiere traductor Nivel 1 (ver docs/TRANSLATION.md §3).

**Deadline:** pendiente de asignación (bloqueado por contratación de traductor).

**Referencias:** `docs/handoffs/archive/sessions/SESSION-2026-12-28-i18n-parity.md`
(archivada).
"""
    src = src.rstrip() + section

# --- C: Canonicidad i18n (3 ubicaciones) ---
if "## Canonicidad i18n" not in src:
    section2 = """

## Canonicidad i18n — 3 ubicaciones

Hay 3 ubicaciones de i18n, cada una con un propósito distinto. **No hay
conflicto de canonicidad** — son cosas separadas:

| Ubicación | Qué es | Idiomas | Notas |
|---|---|---|---|
| `i18n/` (raíz) | Shell (título, error global, msg. mantenimiento) | es, en | MVP shell solo es/en (VISION §150) |
| `shared/i18n-global/` | Legal global (disclaimers, license, etc.) | es, en, pt, zh, hi | 5 idiomas |
| `micros/*/i18n/` | UI específica de cada micro | es, en, pt, zh, hi | 5 idiomas; con bug de parity en meditation/preaching/study (ver §"Estado de la excepción i18n parity") |

**Regla:** un texto legal global va en `shared/i18n-global/`; un texto de shell
(título, error, mantenimiento) va en `i18n/` raíz; un texto de UI de micro va en
`micros/*/i18n/`.

**No confundir con `i18n-staging/`** (en el repo staging `ritmo-fuego-celestial-ai-staging`),
que es el archivo de borradores pendientes de firma.
"""
    src = src.rstrip() + section2

if src != before:
    open(p, "w", encoding="utf-8").write(src)
    print("TRANSLATION.md: secciones A (i18n parity) + C (canonicidad) añadidas")
else:
    print("TRANSLATION.md: sin cambios (idempotente)")
PY

echo "==> git diff --stat"
git -C "$REPO_ROOT" diff --stat

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add docs/TRANSLATION.md
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(translation): add i18n parity exception + canonicidad (3 ubicaciones)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-i18n-docs.sh --commit"
fi
