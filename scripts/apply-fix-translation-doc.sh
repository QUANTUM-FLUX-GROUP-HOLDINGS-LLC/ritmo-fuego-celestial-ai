#!/usr/bin/env bash
# apply-fix-translation-doc.sh — alinea docs/TRANSLATION.md con la decisión
# "no usar Locize" (Git + PR) sin romper el flujo conceptual.
# Idempotente. Uso: bash scripts/apply-fix-translation-doc.sh [--commit]
set -euo pipefail

cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

python3 - <<'PY'
import re, sys

p = "docs/TRANSLATION.md"
src = open(p, encoding="utf-8").read()
orig = src
cambios = []

# --- 1. Nota al inicio de §2 (flujo conceptual vs TMS concreto) ---
marker = "## 2. El flujo (visión general)\n"
if marker in src and "este flujo describe el diseño conceptual" not in src:
    nota = (
        "\n> **Nota (2026-12-28):** este flujo describe el diseño conceptual "
        "(TMS + revisión humana + doble firma). El TMS concreto **no es Locize**; "
        "la decisión vigente es **Git + PR** (ver apéndice \"TMS (Locize) — decisión\"). "
        "Los pasos que mencionan \"Locize\" deben leerse como \"[TMS]\".\n"
    )
    src = src.replace(marker, marker + nota, 1)
    cambios.append("§2: nota conceptual añadida")

# --- 2. Paso 2 y 3 del flujo: Locize -> [TMS] ---
src = src.replace(
    "2. Locize detecta el cambio → marca los otros idiomas como pendientes",
    "2. [TMS] detecta el cambio → marca los otros idiomas como pendientes",
)
src = src.replace(
    "3. Locize traduce con IA (machine translation)",
    "3. [TMS] traduce con IA o revisión manual",
)
if "[TMS] detecta el cambio" in src:
    cambios.append("§2 pasos 2-3: Locize → [TMS]")

# --- 3. Paso 10: CDN Locize -> CDN opcional ---
src = src.replace(
    "10. Los micros fetch del JSON actualizado (CDN Locize opcional como cache)",
    "10. Los micros fetch del JSON actualizado (CDN opcional como cache; hoy: JSON del repo)",
)

# --- 4. §3.3: si Locize desaparece -> si el TMS desaparece ---
src = src.replace(
    "3. **El TMS no es archivo:** si Locize desaparece, el maestro staging contiene todo lo aprobado con firmas (§6.7).",
    "3. **El TMS no es archivo:** si el TMS desaparece, el maestro staging contiene todo lo aprobado con firmas (§6.7).",
)

# --- 5. §5 Herramientas ---
src = src.replace(
    "- **TMS:** Locize (plan inicial ~$7/mes, verificar pricing en F4.1 antes de comprometer el flujo).",
    "- **TMS:** Git + PR (decisión 2026-12-28; ver apéndice). Alternativas evaluadas si el volumen crece a 30 idiomas: Crowdin, Weblate, Phrase.",
)
src = src.replace(
    "- **CDN de Locize:** actualizaciones de UI sin redeploy — opcional; el fallback es el JSON del repo.",
    "- **CDN de traducciones:** no activo hoy; el fallback es el JSON del repo.",
)

if src != orig:
    open(p, "w", encoding="utf-8").write(src)
    print("cambios aplicados:")
    for c in cambios:
        print("  -", c)
else:
    print("sin cambios (idempotente)")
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
    git commit -m "docs(translation): mark Locize as historical; align with Git+PR decision"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-translation-doc.sh --commit"
fi
