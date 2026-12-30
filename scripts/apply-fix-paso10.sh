#!/usr/bin/env bash
# apply-fix-paso10.sh — Paso 10: revisión de contratos legales y checklists.
# Fixes críticos:
#   P10-A: LEVEL-1-REVIEWER-CONTRACT.md: añadir **Estado:** 🔴 Pendiente de firma
#   P10-B: 5 anexos: framework contract v1.1.0 -> v1.1.1
#   P10-C: LEVEL-2-VOLUNTEER-AGREEMENT.md: añadir **Estado:** 🔴 Pendiente
#   P10-D: signatures/README.md: aclarar que el hash está pendiente (no "referenciado")
# Idempotente. Uso: bash scripts/apply-fix-paso10.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
REPO_ROOT="$(pwd)"
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

python3 - <<'PY'
import os, re, sys

fixes = []
errors = []

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)

# --- P10-A: LEVEL-1-REVIEWER-CONTRACT.md: añadir Estado ---
try:
    p = "legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md"
    src = read(p)
    if "**Estado:**" in src:
        fixes.append("LEVEL-1-REVIEWER-CONTRACT: ya tiene Estado")
    else:
        # Insertar tras la línea "**Contratante:**" o similar
        # Buscar el bloque de metadatos (líneas con **...:**) al inicio
        pattern = r"(\*\*Contratante:\*\*[^\n]*\n)"
        state_line = "**Estado:** 🔴 Pendiente de firma (contrato marco; 5 anexos por idioma)\n"
        if re.search(pattern, src):
            src = re.sub(pattern, r"\1" + state_line, src, count=1)
            write(p, src)
            fixes.append("LEVEL-1-REVIEWER-CONTRACT: Estado añadido (🔴 Pendiente)")
        else:
            errors.append("LEVEL-1-REVIEWER-CONTRACT: no se encontró '**Contratante:**'")
except Exception as e:
    errors.append(f"LEVEL-1-REVIEWER-CONTRACT: {e}")

# --- P10-B: 5 anexos: framework contract v1.1.0 -> v1.1.1 ---
try:
    for name in ["SPANISH-APPENDIX.md", "ENGLISH-APPENDIX.md", "PORTUGUESE-APPENDIX.md",
                 "CHINESE-APPENDIX.md", "HINDI-APPENDIX.md"]:
        p = f"legal/contracts/annexes/{name}"
        src = read(p)
        before = src
        # Reemplazar "LEVEL-1-REVIEWER-CONTRACT.md v1.1.0" -> "... v1.1.1"
        # (con backticks o sin ellos)
        src = re.sub(
            r"(LEVEL-1-REVIEWER-CONTRACT\.md`?\s*v?)1\.1\.0",
            r"\g<1>1.1.1",
            src,
        )
        if src != before:
            write(p, src)
            fixes.append(f"{name}: framework contract v1.1.0 -> v1.1.1")
        else:
            fixes.append(f"{name}: sin cambios (ya v1.1.1 o patrón no encontrado)")
except Exception as e:
    errors.append(f"annexes: {e}")

# --- P10-C: LEVEL-2-VOLUNTEER-AGREEMENT.md: añadir Estado ---
try:
    p = "legal/volunteer-agreements/LEVEL-2-VOLUNTEER-AGREEMENT.md"
    src = read(p)
    if "**Estado:**" in src:
        fixes.append("LEVEL-2-VOLUNTEER-AGREEMENT: ya tiene Estado")
    else:
        # Insertar tras "**Aplica a:**..." o "**Cierra la referencia:**..."
        pattern = r"(\*\*Cierra la referencia:\*\*[^\n]*\n)"
        state_line = "**Estado:** 🔴 Pendiente (sin contrato firmado; acuerdo marco Nivel 2 para 5 idiomas)\n"
        if re.search(pattern, src):
            src = re.sub(pattern, r"\1" + state_line, src, count=1)
            write(p, src)
            fixes.append("LEVEL-2-VOLUNTEER-AGREEMENT: Estado añadido (🔴 Pendiente)")
        else:
            errors.append("LEVEL-2-VOLUNTEER-AGREEMENT: no se encontró '**Cierra la referencia:**'")
except Exception as e:
    errors.append(f"LEVEL-2-VOLUNTEER-AGREEMENT: {e}")

# --- P10-D: signatures/README.md: aclarar hash pendiente ---
try:
    p = "legal/contracts/signatures/README.md"
    src = read(p)
    if "hash" in src.lower() and "pendiente" in src.lower():
        fixes.append("signatures/README.md: ya aclara hash pendiente")
    else:
        # Añadir nota al final
        note = (
            "\n\n## Estado de los hashes\n\n"
            "El contrato `VOICE-CESSION-CONTRACT.md` está **firmado por decreto** "
            "(2026-12-06) y el bloqueo de generación de audio está levantado. "
            "El PDF escaneado de la firma **está pendiente de cargo física** "
            "(el mantenedor lo subirá al almacén seguro fuera del repo). "
            "Cuando exista, su hash se registrará en el handoff correspondiente y se "
            "referenciará aquí.\n\n"
            "El `LEVEL-1-REVIEWER-CONTRACT.md` está **pendiente de firma** "
            "(contrato marco; 5 anexos por idioma). Los anexos están redactados "
            "pero sin firmar.\n\n"
            "El `LEVEL-2-VOLUNTEER-AGREEMENT.md` está **pendiente** (acuerdo marco "
            "para idiomas Nivel 2: ar, fr, ru, ja, de).\n"
        )
        write(p, src.rstrip() + note)
        fixes.append("signatures/README.md: nota de estado de hashes añadida")
except Exception as e:
    errors.append(f"signatures/README.md: {e}")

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
    git commit -m "docs(paso10): legal contracts/checklists (Estado explícito, anexos v1.1.1, signatures nota)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-paso10.sh --commit"
fi
