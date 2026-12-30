#!/usr/bin/env bash
# apply-update-session-30.sh — Actualiza CONTINUITY + acta SESSION-2026-12-30-10
# + CHANGELOG con los commits de opcionales 9-10 (0ceebae) e i18n docs (ed51e4d, 32ddc1e).
# Idempotente. Uso: bash scripts/apply-update-session-30.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

HEAD=$(git rev-parse --short origin/main 2>/dev/null || git rev-parse --short HEAD)

echo "==> 1/3: Actualizar CONTINUITY.md (HEAD = $HEAD)"
CT="docs/handoffs/CONTINUITY.md"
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

echo "==> 2/3: Actualizar acta SESSION-2026-12-30-10.md"
SESSION="docs/handoffs/SESSION-2026-12-30-10.md"
python3 - "$SESSION" <<'PY'
import sys, re

path = sys.argv[1]
src = open(path, encoding="utf-8").read()
before = src

# --- §2: Añadir filas de commits (ed51e4d, 32ddc1e) ---
if "ed51e4d" not in src:
    marker = "| `b497411` | docs(paso12): add docs/examples/README.md (convención de nombres) |"
    new_rows = (
        "| `b497411` | docs(paso12): add docs/examples/README.md (convención de nombres) |\n"
        "| `0ceebae` | docs(opcionales 9-10): G6, G9, G10, P10-E (prompts + CHANGELOG) |\n"
        "| `a8780c5` | chore: add apply-fix-opcionales-9-10.sh (one-shot script) |\n"
        "| `ed51e4d` | docs(translation): add i18n parity exception + canonicidad (3 ubicaciones) |\n"
        "| `32ddc1e` | chore: add apply-fix-i18n-docs.sh (one-shot script) |"
    )
    if marker in src:
        src = src.replace(marker, new_rows, 1)

# --- §3: Añadir sección "Opcionales 9-10" y "Bloques i18n" al final del acta ---
extra = """

## 11. Opcionales 9-10 — cerrados (commit `0ceebae`)

| Fix | Archivo | Cambio |
|---|---|---|
| G6 | `docs/prompts/PROMPT-LYRICS-MASTER.md` | Aclara canónico (LYRICS-GUIDELINES §4) + referencia a 6 `EXAMPLE-WORSHIP-*` |
| G10 | `docs/prompts/PROMPT-LYRICS-MASTER.md` | Nota "este es el prompt de la vertical worship" |
| G9 | `docs/prompts/PROMPT-STUDY-MASTER.md` | "Cambios vs n/a" → "Cambios vs PROMPT-PREACHING v1.1.0 (base)" |
| P10-E | `CHANGELOG.md` | Versiones actuales de contracts/checklists |

**No aplicado (decisión):** P10-F (SPANISH v1.1.2 vs otros v1.1.1) — mi voto: no tocar.

## 12. Bloques i18n — estado al cierre

| Bloque | Estado | Commit |
|---|---|---|
| A — i18n parity doc | ✅ | `ed51e4d` |
| B — workflows sync | ✅ **ya completo** (`verify-signatures.py`) | — |
| C — canonicidad i18n | ✅ | `ed51e4d` |

**A+C en `ed51e4d`**: `docs/TRANSLATION.md` añade 2 secciones:
- "Estado de la excepción i18n parity (hi/pt/zh)" — deuda activa, causa raíz (PR #90), excepción CI (`--allow-missing hi,pt,zh`), cómo se cierra, deadline.
- "Canonicidad i18n — 3 ubicaciones" — tabla `i18n/` (shell) vs `shared/i18n-global/` (legal) vs `micros/*/i18n/` (UI). + regla + nota sobre `i18n-staging/`.

**B ya estaba completo** — `verify-signatures.py` implementa `status == "approved"` + doble firma + regla 6 (signed_at posterior a git log, lista blanca exacta). El `exit 1` del `test -f` es guard legítimo. Solo falta smoke test (bloqueado por es.json draft).
"""

if "## 11. Opcionales 9-10" not in src:
    src = src.rstrip() + extra

if src != before:
    open(path, "w", encoding="utf-8").write(src)
    print("    ok: acta actualizada")
else:
    print("    sin cambios (idempotente)")
PY

echo "==> 3/3: Añadir entrada a CHANGELOG.md"
CL="CHANGELOG.md"
if grep -q "Opcionales 9-10 + bloques i18n" "$CL"; then
  echo "    skip: ya tiene la entrada"
else
  python3 - "$CL" <<'PY'
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()
entry = """
## [2026-12-30] Opcionales 9-10 + bloques i18n

- **Opcionales 9-10:** G6/G9/G10 (prompts LYRICS + STUDY) + P10-E (CHANGELOG versiones) — `0ceebae`.
- **i18n parity doc:** sección en `docs/TRANSLATION.md` (deuda activa, causa raíz PR #90, excepción CI, cómo se cierra, deadline) — `ed51e4d`.
- **Canonicidad i18n:** 3 ubicaciones documentadas (`i18n/` shell, `shared/i18n-global/` legal, `micros/*/i18n/` UI) — `ed51e4d`.
- **Bloque B (workflows sync):** ya completo (`verify-signatures.py` implementa status approved + doble firma + regla 6). Smoke test bloqueado por es.json draft.
- **Acta actualizada:** `docs/handoffs/SESSION-2026-12-30-10.md` §11-12.
"""
marker = "\n## [2026-12-30]"
idx = src.find(marker)
if idx == -1:
    lines = src.split("\n", 1)
    src = lines[0] + "\n" + entry + (lines[1] if len(lines) > 1 else "")
else:
    src = src[:idx] + entry + src[idx:]
open(path, "w", encoding="utf-8").write(src)
print("    ok: entrada añadida")
PY
fi

echo
echo "==> Verificación"
echo "--- git status ---"
git status --short
echo "--- git diff --stat ---"
git diff --stat

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add docs/handoffs/CONTINUITY.md docs/handoffs/SESSION-2026-12-30-10.md CHANGELOG.md
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(session-30): update CONTINUITY + acta + CHANGELOG (opcionales 9-10 + i18n docs)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-update-session-30.sh --commit"
fi
