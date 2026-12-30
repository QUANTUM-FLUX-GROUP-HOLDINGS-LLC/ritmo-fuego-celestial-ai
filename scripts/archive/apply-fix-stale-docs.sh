#!/usr/bin/env bash
# apply-fix-stale-docs.sh — corrige notas de estado desactualizadas (acta §5 + VISION).
# Idempotente. Tolera rutas ausentes (reporta y sigue).
# Uso: bash scripts/apply-fix-stale-docs.sh [--commit]
set -euo pipefail

cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

python3 - <<'PY'
import re, sys

fixes = []
errors = []

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

def write(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# --- 1. COMPLIANCE.md ---
# Real: "🔴 **Firma pendiente = bloqueante de toda generación de audio**"
try:
    p = "COMPLIANCE.md"
    src = read(p)
    before = src
    src = re.sub(
        r"🔴 \*\*Firma pendiente = bloqueante de toda generación de audio\*\*",
        "✅ **Contrato firmado 2026-12-06** (no bloqueante)",
        src,
    )
    if src != before:
        write(p, src)
        fixes.append(f"COMPLIANCE.md: firma pendiente → firmado 2026-12-06  ({p})")
    else:
        fixes.append(f"COMPLIANCE.md: sin cambios  ({p})")
except Exception as e:
    errors.append(f"COMPLIANCE.md: {e}")

# --- 2. docs/TRANSLATION.md (ruta real, no raíz) ---
try:
    p = "docs/TRANSLATION.md"
    src = read(p)
    before = src
    note = (
        "\n\n> **Nota (2026-12-28):** el flujo con Locize descrito arriba es histórico. "
        "La decisión vigente es **Git + PR** (no usar Locize por ahora); ver "
        "`docs/handoffs/SESSION-2026-12-28-03.md` (TMS) y el Pendiente 1 cerrado en "
        "`docs/handoffs/CONTINUITY.md`.\n"
    )
    if "no usar locize" not in src.lower() and "locize" in src.lower():
        write(p, src.rstrip() + note)
        fixes.append(f"TRANSLATION.md: nota de no-Locize añadida  ({p})")
    else:
        fixes.append(f"TRANSLATION.md: sin cambios  ({p})")
except Exception as e:
    errors.append(f"TRANSLATION.md: {e}")

# --- 3. ARCHITECTURE.md ---
# Real: "4 micros (3 desplegados + `ritmo-study` en F6.5)"
try:
    p = "ARCHITECTURE.md"
    src = read(p)
    before = src
    src = re.sub(
        r"3 desplegados \+ `ritmo-study` en F6\.5",
        "4 desplegados (`ritmo-study` incluido; health en R2 `ok`)",
        src,
    )
    # Por si queda algún "3 desplegados" suelto
    src = re.sub(r"\b3 desplegados\b", "4 desplegados", src)
    if src != before:
        write(p, src)
        fixes.append(f"ARCHITECTURE.md: 3→4 desplegados + study desplegado  ({p})")
    else:
        fixes.append(f"ARCHITECTURE.md: sin cambios  ({p})")
except Exception as e:
    errors.append(f"ARCHITECTURE.md: {e}")

# --- 4. CONTRIBUTING.md ---
# Real: "# validar micros (cuando existan, F3):"
try:
    p = "CONTRIBUTING.md"
    src = read(p)
    before = src
    src = re.sub(
        r"# validar micros \(cuando existan, F3\):",
        "# validar micros (existen los 4; ver `shared/tooling/validate-micro.sh`):",
        src,
    )
    if src != before:
        write(p, src)
        fixes.append(f"CONTRIBUTING.md: 'cuando existan, F3' → 'existen los 4'  ({p})")
    else:
        fixes.append(f"CONTRIBUTING.md: sin cambios  ({p})")
except Exception as e:
    errors.append(f"CONTRIBUTING.md: {e}")

# --- 5. VISION.md (bonus, misma deuda: 3 desplegados + study en F6.5) ---
try:
    p = "VISION.md"
    src = read(p)
    before = src
    src = re.sub(
        r"3 desplegados en MVP, study en F6\.5",
        "4 desplegados (study incluido; health en R2 `ok`)",
        src,
    )
    src = re.sub(
        r"tres desplegados en MVP, study en F6\.5",
        "cuatro desplegados (study incluido)",
        src,
    )
    src = re.sub(
        r"3 desplegados, study en F6\.5",
        "4 desplegados",
        src,
    )
    if src != before:
        write(p, src)
        fixes.append(f"VISION.md: 3→4 desplegados + study desplegado  ({p})")
    else:
        fixes.append(f"VISION.md: sin cambios  ({p})")
except Exception as e:
    errors.append(f"VISION.md: {e}")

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
    git commit -m "docs: fix stale status notes (COMPLIANCE, TRANSLATION, ARCHITECTURE, CONTRIBUTING, VISION)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-stale-docs.sh --commit"
fi
