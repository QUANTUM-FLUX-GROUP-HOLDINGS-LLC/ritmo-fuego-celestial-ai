#!/usr/bin/env bash
# apply-fix-paso9.sh — Paso 9: revisión de prompts maestros.
# Fixes críticos:
#   G1: REVIEW-CHECKLIST fila 75 PROMPT-STUDY-MASTER.md (+ renumerar examples)
#   G2: REVIEW-CHECKLIST versión LYRICS-GUIDELINES v1.1.0 -> v1.3.0
#   G3: REVIEW-CHECKLIST examples (12) -> (43)
#   G4: PROMPT-STUDY-MASTER.md: referencia a EXAMPLE-STUDY-*
#   G5: PROMPT-PREACHING-MASTER.md: referencia a EXAMPLE-PREACHING-*
#   G7: CHANGELOG.md: entrada LYRICS-GUIDELINES.md v1.3.0
# Idempotente. Uso: bash scripts/apply-fix-paso9.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

python3 - <<'PY'
import re, sys

fixes = []
errors = []

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)

# --- G1, G2, G3: REVIEW-CHECKLIST.md ---
try:
    p = "REVIEW-CHECKLIST.md"
    src = read(p)
    before = src

    # G2: LYRICS-GUIDELINES v1.1.0 -> v1.3.0
    src = src.replace(
        "| 71 | `docs/prompts/LYRICS-GUIDELINES.md` | ⏳ (texto v1.1.0 aprobado) | — |",
        "| 71 | `docs/prompts/LYRICS-GUIDELINES.md` | ⏳ (texto v1.3.0 aprobado) | — |",
    )

    # G1 + G3: Insertar fila 75 y actualizar conteo examples
    # Detectar la línea de examples actual y la de meditation actual
    old_examples = "| 75-86 | `docs/examples/EXAMPLE-*.md` (12) | ⏳ (textos v1.1.x aprobados) | ver EXAMPLES-INDEX |"
    if old_examples in src:
        new_block = (
            "| 75 | `docs/prompts/PROMPT-STUDY-MASTER.md` | ⏳ (texto v1.1.0 aprobado) | benchmark Salmo 119 + asesoría legal hi |\n"
            "| 76-118 | `docs/examples/EXAMPLE-*.md` (43) | ⏳ (textos v1.1.x aprobados) | ver EXAMPLES-INDEX |"
        )
        src = src.replace(old_examples, new_block)
    else:
        # Fallback: si ya se editó antes (idempotente), no hacer nada
        if "PROMPT-STUDY-MASTER.md" not in src:
            errors.append("REVIEW-CHECKLIST: no se encontró patrón 'examples (12)' para anclar fila 75")
        # Si ya existe PROMPT-STUDY-MASTER, asumimos ya aplicado

    if src != before:
        write(p, src)
        fixes.append("REVIEW-CHECKLIST.md: v1.3.0 + fila 75 study + examples 43")
    else:
        fixes.append("REVIEW-CHECKLIST.md: sin cambios (ya al día)")
except Exception as e:
    errors.append(f"REVIEW-CHECKLIST.md: {e}")

# --- G4: PROMPT-STUDY-MASTER.md: referencia a examples ---
try:
    p = "docs/prompts/PROMPT-STUDY-MASTER.md"
    src = read(p)
    if "EXAMPLE-STUDY" not in src:
        # Insertar antes de la línea de "**Versión:**"
        marker = "\n---\n\n**Versión:** 1.1.0"
        ref = (
            "\n---\n\n**Ejemplos aprobados de referencia:** `docs/examples/EXAMPLE-STUDY-*.md` "
            "(21 archivos: serie Romanos en es/en/pt/zh/hi — 8 partes es + traducciones; "
            "ver `EXAMPLES-INDEX.md`).\n\n"
            "**Versión:** 1.1.0"
        )
        if marker in src:
            src = src.replace(marker, ref, 1)
            write(p, src)
            fixes.append("PROMPT-STUDY-MASTER.md: referencia a EXAMPLE-STUDY-* añadida")
        else:
            errors.append("PROMPT-STUDY-MASTER.md: no se encontró marcador '**Versión:** 1.1.0'")
    else:
        fixes.append("PROMPT-STUDY-MASTER.md: ya tiene referencia a examples")
except Exception as e:
    errors.append(f"PROMPT-STUDY-MASTER.md: {e}")

# --- G5: PROMPT-PREACHING-MASTER.md: referencia a examples ---
try:
    p = "docs/prompts/PROMPT-PREACHING-MASTER.md"
    src = read(p)
    if "EXAMPLE-PREACHING" not in src:
        marker = "\n---\n\n**Versión:** 1.1.0"
        ref = (
            "\n---\n\n**Ejemplos aprobados de referencia:** `docs/examples/EXAMPLE-PREACHING-*.md` "
            "(6 archivos: es/en/ar/pt, children, job-40min; ver `EXAMPLES-INDEX.md`).\n\n"
            "**Versión:** 1.1.0"
        )
        if marker in src:
            src = src.replace(marker, ref, 1)
            write(p, src)
            fixes.append("PROMPT-PREACHING-MASTER.md: referencia a EXAMPLE-PREACHING-* añadida")
        else:
            errors.append("PROMPT-PREACHING-MASTER.md: no se encontró marcador '**Versión:** 1.1.0'")
    else:
        fixes.append("PROMPT-PREACHING-MASTER.md: ya tiene referencia a examples")
except Exception as e:
    errors.append(f"PROMPT-PREACHING-MASTER.md: {e}")

# --- G7: CHANGELOG.md: entrada LYRICS-GUIDELINES v1.3.0 ---
try:
    p = "CHANGELOG.md"
    src = read(p)
    if "LYRICS-GUIDELINES.md` v1.3.0" in src or "LYRICS-GUIDELINES v1.3.0" in src:
        fixes.append("CHANGELOG.md: ya tiene entrada v1.3.0")
    else:
        # Insertar entrada arriba (después de la primera línea de título)
        entry = (
            "\n## [2026-12-05] LYRICS-GUIDELINES.md v1.3.0\n\n"
            "- **Nueva §7 \"Regla x1/x2 — diversidad temática obligatoria\":** "
            "máx. 2 tracks por pasaje-obvio por idioma; fundación → diversificación; "
            "verificación por grep previa al commit.\n"
            "- **Corregido §3 timeline ilustrativo:** ahora contiguo 0→180 sin huecos "
            "(v1.2.0 mostraba salto 72→200 y fin en 210).\n"
            "- **Typo:** \"agenta\"→\"agente\" en §4.\n"
        )
        lines = src.split("\n", 1)
        # Insertar después de la primera línea (# CHANGELOG...)
        src = lines[0] + "\n" + entry + (lines[1] if len(lines) > 1 else "")
        write(p, src)
        fixes.append("CHANGELOG.md: entrada LYRICS-GUIDELINES.md v1.3.0 añadida")
except Exception as e:
    errors.append(f"CHANGELOG.md: {e}")

print("\nRESULTADO:")
for f in fixes:
    print("  " + f)
if errors:
    print("\nERRORES:")
    for e in errors:
        print("  - " + e)
    sys.exit(1)
PY

echo "==> git diff --stat"
git -C "$REPO_ROOT" diff --stat

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add -u 2>/dev/null || true
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(paso9): fix prompts/REVIEW-CHECKLIST/CHANGELOG (study row, v1.3.0, examples 43, refs)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-paso9.sh --commit"
fi
