#!/usr/bin/env bash
# apply-add-adr0008.sh — crea docs/decisions/0008-no-locize-git-pr.md
# + añade fila en docs/decisions/README.md.
# Idempotente. Uso: bash scripts/apply-add-adr0008.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

ADR="docs/decisions/0008-no-locize-git-pr.md"
README="docs/decisions/README.md"

echo "==> 1/3: Crear $ADR"
if [[ -f "$ADR" ]]; then
  echo "    skip: ya existe"
else
  cat > "$ADR" <<'MD'
# ADR 0008 — No usar Locize: Git + PR como TMS

- **Estado:** Aceptado
- **Fecha:** 2026-12-28
- **Decisores:** Mantenedor + Ritmo Fuego Celestial AI LLC
- **Impacto:** flujo de traducción (`docs/TRANSLATION.md`), workflows de i18n
- **Relacionado:** ADR 0005 (multi-repo i18n), VISION §6.7, ROADMAP F4.1

---

## 1. Contexto

El flujo de traducción (`docs/TRANSLATION.md` §2) asume un TMS — originalmente
Locize (~$7/mes, plan inicial) — para detectar cambios en `es.json`, hacer
machine translation y servir CDN de traducciones. El volumen actual es pequeño
(~1,000 strings para 5 idiomas) y el flujo staging → maestro → público con PRs
y doble firma ya funciona en Git.

Se evaluó en F4.1 (TMS) la conveniencia de contratar Locize frente a mantener
el flujo actual en Git.

## 2. Decisión

**No usar Locize por ahora.** El TMS es **Git + PR**:

- `es.json` es la fuente canónica; los demás idiomas derivan de él.
- Cambios en `es.json` abren PR en `staging-{lang}` con los idiomas pendientes marcados.
- Traducción: asistida (IA o manual) + revisión humana (lingüística + doctrinal).
- El maestro staging es la fuente de verdad (ADR 0005); no hay archivo externo.
- Sin CDN de traducciones: los micros hacen `fetch` del JSON del repo.

## 3. Consecuencias

**Positivas:**
- Sin costo recurrente (~$7/mes evitado).
- Canonicidad en Git (ADR 0005); auditable, versionable, sin dependencia externa.
- El flujo ya existe y funciona con PRs y doble firma (sesiones F4.5/F4.6).
- Coherente con "Locize es herramienta, no archivo" (VISION §6.7).

**Negativas / costos aceptados:**
- Sin CDN de traducciones: actualización de UI requiere redeploy del micro.
- Sin machine translation automática: requiere flujo manual/asistido.
- Reevaluar si el volumen crece a 30 idiomas (~312,000 strings, F6).

## 4. Alternativas consideradas

| Opción | Por qué se descartó |
|---|---|
| Locize (~$7/mes) | Volumen pequeño; Git + PR ya funciona; canonicidad en Git; costo |
| Crowdin | Sin evaluar a fondo; TMS genérico, mismo problema de canonicidad |
| Weblate | Sin evaluar a fondo; self-hosted requiere infraestructura |
| Phrase | Sin evaluar a fondo; comercial, mismo problema |

**Reevaluar si:**
- El volumen crece a 30 idiomas × 52 géneros (~312,000 strings, F6).
- Se necesita CDN de traducciones sin redeploy.
- Se necesita flujo automatizado (asignación, notificaciones).

**Alternativas a evaluar cuando toque:** Crowdin, Weblate, Phrase.

## 5. Criterios de aceptación

- [x] Decisión documentada en `docs/TRANSLATION.md` (apéndice "TMS (Locize) — decisión")
- [x] `docs/TRANSLATION.md` §2 reescrito con `[TMS]` genérico + nota conceptual (`98e9198`)
- [x] `docs/TRANSLATION.md` §3.3 y §5 alineados (Locize → TMS genérico; TMS = Git + PR)
- [x] Sin referencias activas a Locize como TMS en `docs/TRANSLATION.md` §1–§5
- [x] Locize solo aparece en el apéndice de decisión y en la nota histórica de §2
MD
  echo "    ok: $ADR creado"
fi

echo "==> 2/3: Añadir fila en $README"
if grep -q "0008-no-locize-git-pr.md" "$README"; then
  echo "    skip: fila ya existe"
else
  python3 - "$README" <<'PY'
import sys
p = sys.argv[1]
src = open(p, encoding="utf-8").read()
# Insertar fila después de la última fila de la tabla (0007)
row = "| [0008](0008-no-locize-git-pr.md) | No usar Locize: Git + PR como TMS | 2026-12-28 | Aceptado |\n"
# Buscar la línea que contiene "0007-analitica-privacy-first.md" y añadir después
lines = src.split("\n")
out = []
inserted = False
for i, line in enumerate(lines):
    out.append(line)
    if not inserted and "0007-analitica-privacy-first.md" in line:
        out.append(row.rstrip())
        inserted = True
if not inserted:
    print("ERROR: no se encontró fila 0007 para anclar", file=sys.stderr)
    sys.exit(1)
open(p, "w", encoding="utf-8").write("\n".join(out))
print("    ok: fila 0008 añadida al README")
PY
fi

echo "==> 3/3: Estado"
git status --short

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add "$ADR" "$README"
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(adr-0008): add ADR — no Locize, Git + PR as TMS"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-add-adr0008.sh --commit"
fi
