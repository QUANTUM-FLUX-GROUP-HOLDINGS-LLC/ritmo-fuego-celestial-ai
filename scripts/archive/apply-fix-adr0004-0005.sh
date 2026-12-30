#!/usr/bin/env bash
# apply-fix-adr0004-0005.sh — añade enmiendas a ADRs 0004 y 0005 (deuda §5).
# - 0004: S107 construyó el micro ritmo-study (F6.1 parcial)
# - 0005: sync-to-public.yml usa PAT SYNC_TOKEN (no GitHub App)
# Idempotente. Uso: bash scripts/apply-fix-adr0004-0005.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

python3 - <<'PY'
import sys

# --- 1. ADR 0004 — enmienda S107 ---
p4 = "docs/decisions/0004-study-vertical.md"
s4 = open(p4, encoding="utf-8").read()
if "## Enmienda 2026-12-28" in s4:
    print("0004: ya tiene enmienda 2026-12-28 (idempotente)")
else:
    enmienda4 = """

## Enmienda 2026-12-28

**Estado real de F6.1:** el micro `ritmo-study` fue construido en la sesión
S107 (2026-12-27) y desplegado en R2 (health `ok`, ver `docs/handoffs/`).
Quedan pendientes de F6.1:

- [ ] Tabla de traducciones PD por los 30 idiomas (biblioteca completa).
- [ ] Ejemplo piloto aprobado (`docs/examples/`) con doble firma.
- [ ] Checkpoint doctrinal N2+ sobre el primer lote publicado.

El cuerpo de este ADR (§1, §5, §"Estado de ejecución") describe el diseño
original (F6.1 como futuro). El estado vigente es: **micro construido y
desplegado; contenido completo pendiente**.

**Referencias:** ROADMAP v1.23.0, `index.json` (study `active`),
`docs/handoffs/SESSION-2026-12-28-revision-coherencia.md` §5.
"""
    s4 = s4.rstrip() + enmienda4
    open(p4, "w", encoding="utf-8").write(s4)
    print("0004: enmienda añadida")

# --- 2. ADR 0005 — enmienda PAT vs GitHub App ---
p5 = "docs/decisions/0005-multi-repo-i18n-governance.md"
s5 = open(p5, encoding="utf-8").read()
if "## Enmienda 2026-12-28" in s5:
    print("0005: ya tiene enmienda 2026-12-28 (idempotente)")
else:
    enmienda5 = """

## Enmienda 2026-12-28

**Token de publicación en la práctica:** `sync-to-public.yml` usa un PAT
(`SYNC_TOKEN`) en lugar de un token de instalación de GitHub App. El modelo
objetivo descrito en §3 ("GitHub App en vez de PAT") sigue siendo el diseño
canónico, pero la implementación vigente es PAT por simplicidad operativa
(evita instalar y rotar una App en el repo público).

**Pendiente — migrar a GitHub App cuando:**
- el repo público reciba contribuciones externas (necesita rotación automática), o
- se creen más de 2 repos públicos que compartan el mismo PAT.

**Referencias:** `.github/workflows/sync-to-public.yml` (usa `SYNC_TOKEN`),
`docs/handoffs/SESSION-2026-12-28-revision-coherencia.md` §5 (deuda registrada).
"""
    s5 = s5.rstrip() + enmienda5
    open(p5, "w", encoding="utf-8").write(s5)
    print("0005: enmienda añadida")
PY

echo "==> git diff --stat"
git -C "$(pwd)" diff --stat

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add docs/decisions/0004-study-vertical.md docs/decisions/0005-multi-repo-i18n-governance.md
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(adr-0004,0005): add amendments (S107 study built; PAT SYNC_TOKEN)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-fix-adr0004-0005.sh --commit"
fi
