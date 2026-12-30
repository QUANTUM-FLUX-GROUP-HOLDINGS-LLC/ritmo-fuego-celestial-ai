#!/usr/bin/env bash
# apply-fix-opcionales-9-10.sh — Cierra los opcionales pendientes de Pasos 9 y 10.
#   G6: PROMPT-LYRICS-MASTER.md — aclarar canónico vs examples
#   G9: PROMPT-STUDY-MASTER.md — "Cambios vs n/a" -> "Cambios vs PROMPT-PREACHING v1.1.0 (base)"
#   G10: PROMPT-LYRICS-MASTER.md — nota "es worship"
#   P10-E: CHANGELOG — versiones actuales de contracts/checklists
# Idempotente. Uso: bash scripts/apply-fix-opcionales-9-10.sh [--commit]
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

# --- G6: PROMPT-LYRICS-MASTER.md — aclarar canónico vs examples ---
try:
    p = "docs/prompts/PROMPT-LYRICS-MASTER.md"
    src = read(p)
    before = src
    if "EXAMPLE-WORSHIP-" not in src:
        # Insertar nota tras la línea del ejemplo actual
        marker = "> El ejemplo de letra APROBADA completa vive en LYRICS-GUIDELINES.md sección 4. Este prompt genera contenido que debe pasar aquel ejemplo de control."
        replacement = (
            "> El ejemplo de letra APROBADA completa (control canónico) vive en "
            "LYRICS-GUIDELINES.md sección 4. Este prompt genera contenido que debe "
            "pasar aquel ejemplo de control.\n>\n"
            "> **Ejemplos aprobados adicionales:** `docs/examples/EXAMPLE-WORSHIP-*.md` "
            "(6 archivos: es/en/pt, pop/rock/gospel/reverente/balada; ver `EXAMPLES-INDEX.md`)."
        )
        if marker in src:
            src = src.replace(marker, replacement, 1)
            write(p, src)
            fixes.append("PROMPT-LYRICS-MASTER.md: G6+G10 — aclaración canónico + examples añadida")
        else:
            errors.append("PROMPT-LYRICS-MASTER.md: no se encontró el marcador del ejemplo canónico")
    else:
        fixes.append("PROMPT-LYRICS-MASTER.md: ya tiene referencia a EXAMPLE-WORSHIP-* (G6 ya aplicado)")

    # --- G10: nota "es worship" (si no existe) ---
    if "este es el prompt maestro de la vertical **worship**" not in src.lower():
        # Insertar nota al inicio (tras el bloque de metadatos)
        marker2 = "**Checklist doctrinal:** legal/checklists/worship-v1.md\n"
        note10 = (
            "**Checklist doctrinal:** legal/checklists/worship-v1.md\n\n"
            "> **Nota:** este es el prompt maestro de la vertical **worship** (letras de "
            "canciones). El nombre \"LYRICS\" refleja el género (letras), no otra vertical. "
            "Las otras 3 verticales tienen prompt propio: `PROMPT-PREACHING-MASTER.md`, "
            "`PROMPT-MEDITATION-MASTER.md`, `PROMPT-STUDY-MASTER.md`.\n"
        )
        if marker2 in src:
            src = src.replace(marker2, note10, 1)
            write(p, src)
            fixes.append("PROMPT-LYRICS-MASTER.md: G10 — nota 'es worship' añadida")
        else:
            errors.append("PROMPT-LYRICS-MASTER.md: no se encontró el marcador '**Checklist doctrinal:** ...'")
    else:
        fixes.append("PROMPT-LYRICS-MASTER.md: G10 ya aplicado")
except Exception as e:
    errors.append(f"PROMPT-LYRICS-MASTER.md: {e}")

# --- G9: PROMPT-STUDY-MASTER.md — "Cambios vs n/a" -> "Cambios vs PROMPT-PREACHING v1.1.0 (base)" ---
try:
    p = "docs/prompts/PROMPT-STUDY-MASTER.md"
    src = read(p)
    if "**Cambios vs n/a:**" in src:
        src = src.replace(
            "**Cambios vs n/a:** primer prompt master de la vertical study",
            "**Cambios vs PROMPT-PREACHING-MASTER v1.1.0 (base):** primer prompt master de la vertical study",
            1,
        )
        write(p, src)
        fixes.append("PROMPT-STUDY-MASTER.md: G9 — 'Cambios vs n/a' -> 'Cambios vs PROMPT-PREACHING v1.1.0 (base)'")
    else:
        fixes.append("PROMPT-STUDY-MASTER.md: G9 ya aplicado o patrón no encontrado")
except Exception as e:
    errors.append(f"PROMPT-STUDY-MASTER.md: {e}")

# --- P10-E: CHANGELOG — versiones actuales de contracts/checklists ---
try:
    p = "CHANGELOG.md"
    src = read(p)
    if "Versiones actuales de contracts/checklists" in src:
        fixes.append("CHANGELOG.md: P10-E ya aplicado")
    else:
        # Insertar entrada después del título, antes de [2026-12-30]
        entry = (
            "\n## [2026-12-30] Versiones actuales de contracts/checklists\n\n"
            "- `VOICE-CESSION-CONTRACT.md`: v1.0.1 (firmado por decreto 2026-12-06; PDF pendiente)\n"
            "- `LEVEL-1-REVIEWER-CONTRACT.md`: v1.1.1 (🔴 Pendiente de firma)\n"
            "- `LEVEL-2-VOLUNTEER-AGREEMENT.md`: v1.1.1 (🔴 Pendiente)\n"
            "- Anexos N1: SPANISH v1.1.2; ENGLISH/PORTUGUESE/CHINESE/HINDI v1.1.1\n"
            "- `checklists/`: worship-v1, preaching-v1, meditation-v1, study-v1 (todos v1)\n"
        )
        marker = "\n## [2026-12-30] Pasos 10, 11, 12"
        if marker in src:
            src = src.replace(marker, entry + marker, 1)
            write(p, src)
            fixes.append("CHANGELOG.md: P10-E — versiones actuales añadidas")
        else:
            # Fallback: insertar después del título
            lines = src.split("\n", 1)
            src = lines[0] + "\n" + entry + (lines[1] if len(lines) > 1 else "")
            write(p, src)
            fixes.append("CHANGELOG.md: P10-E — versiones actuales añadidas (fallback)")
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
    git commit -m "docs(opcionales 9-10): G6, G9, G10, P10-E (prompts + CHANGELOG)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-opcionales-9-10.sh --commit"
fi
