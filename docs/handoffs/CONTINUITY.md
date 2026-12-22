# CONTINUITY.md — Contexto de continuidad entre chats/sesiones

> **Uso:** pegar el bloque "Mini-prompt" de este archivo en un chat nuevo (o
> adjuntar este archivo + el acta de la última sesión) para retomar sin perder
> contexto. Actualizar al cierre de cada sesión.

**Última actualización:** 2026-12-21
**Sesión de referencia:** SESSION-2026-12-21-02.md (cierre) + SESSION-2026-12-21.md (acta base)
**Repo público:** ritmo-fuego-celestial-ai — HEAD origin/main = ef24af0
**Repo pipeline:** ritmo-fuego-celestial-ai-pipeline — HEAD origin/main = fa5e4f3

---

## Mini-prompt (copiar y pegar en el chat nuevo)

CONTEXTO DE CONTINUIDAD — Repo: ritmo-fuego-celestial-ai

Vengo de la sesión SESSION-2026-12-21-02.md (cierre de SESSION-2026-12-21.md).
Estado al cierre:
- Repo público: HEAD = origin/main = ef24af0 (PR #6: archivado de sesiones)
- Repo pipeline: HEAD = origin/main = fa5e4f3 (sin cambios en esta continuación)
- Working tree limpio en ambos. Todo pusheado.

Resumen de lo hecho (no repetir):
- Higiene: .gitignore + untrack node_modules; 167 handoffs archivados + INDEX.md;
  signatures/ documentado; decisión micros/* en ARCHITECTURE.md; 40 handoffs
  archivados en pipeline + INDEX.md + .gitignore genérico.
- Ejemplos: split EXAMPLES-INDEX.md / EXAMPLES-CHANGELOG.md + script idempotente.
- CI: ci.yml duplicado revertido; validate-examples-index.yml creado y probado
  (run 50918997465 en verde).
- ROADMAP v1.19.0, VISION v1.3.0+, REPO-MAP público v1.16.0, REPO-MAP pipeline v1.0.0.
- ADRs 0006 (pipeline mixto JS+Python) y 0007 (analítica privacy-first) creados.
- SESSION-TEMPLATE.md creado en ambos repos.
- Acta base: docs/handoffs/archive/sessions/SESSION-2026-12-21.md (136 líneas, 8 secciones).
- Cierre (SESSION-2026-12-21-02.md): §9 añadida vía PR #4 (squash fe23b44);
  rebuild de Pages (2e5ac2e, commit vacío con bypass admin); PR #2 Dependabot
  mergeado (actions/setup-node@v5→v7); ADRs 0006/0007 ya en main.
- Archivado: SESSION-2026-12-21.md y SESSION-2026-12-21-02.md movidas a
  docs/handoffs/archive/sessions/ vía PR #6 (ef24af0). Referencias actualizadas.
- Dependabot alerts + automated security fixes: activados.

Pendientes abiertos (ninguno crítico):
1. Indentación del árbol en REPO-MAP.md del pipeline (opcional).
2. Repo pipeline: cambios en docs/ no disparan CI (comportamiento esperado).
3. "Próxima revisión" de VISION y ROADMAP: 2026-12-28.

Reglas de la casa (recordatorio):
- Cada micro es independiente (sin web/ ni app/; sin imports cruzados; aislamiento
  enforced por validate-micro.sh + ESLint + depcruise).
- Backend = repo pipeline separado. Frontend = inline en micros + raíz.
- Canonicidad: una versión vigente por documento; lo muerto a docs/history/*-ARCHIVED.
- No hay app móvil/PWA (decisión nueva si se quiere).
- Para cambios en main: PR + `gh pr merge --auto` (respeta branch protection).
  Evitar bypass admin salvo commits vacíos justificados.
- Para crear una sesión nueva: copiar docs/handoffs/SESSION-TEMPLATE.md a
  SESSION-YYYY-MM-DD.md, rellenar, actualizar INDEX.md, PR + auto-merge.

Mi petición para esta sesión: [ESCRIBE AQUÍ QUÉ QUIERES HACER]

---

## Versión corta (si no quieres pegar el bloque entero)

Continúo desde ritmo-fuego-celestial-ai (repo público: ef24af0; pipeline: fa5e4f3).
Adjunto SESSION-2026-12-21-02.md (cierre) y SESSION-2026-12-21.md (acta base).
Quiero: [PETICIÓN].
Reglas: micros independientes (sin web/app, sin imports cruzados); backend en repo
pipeline; canonicidad documental; no PWA/app móvil; cambios en main vía PR + auto-merge.

---

## Qué adjuntar en el chat nuevo

1. Pega el Mini-prompt (o la versión corta) con tu petición en [ESCRIBE AQUÍ...].
2. Adjunta SESSION-2026-12-21-02.md (cierre) y, si hace falta detalle,
   SESSION-2026-12-21.md (acta base) — ambas en docs/handoffs/archive/sessions/.
3. Opcional: adjunta INDEX.md (qué más hay activo) y ROADMAP.md / VISION.md si la
   petición los toca.

---

## Cómo crear una sesión nueva (no continuación)

1. cd ~/projects-repo/<repo>/docs/handoffs
2. cp SESSION-TEMPLATE.md SESSION-YYYY-MM-DD.md
3. Rellenar con el editor (o python3 replace para campos puntuales)
4. Actualizar INDEX.md (añadir entrada en "Archivos activos")
5. git add docs/handoffs/SESSION-YYYY-MM-DD.md docs/handoffs/INDEX.md
6. git commit -m "docs(handoffs): SESSION-YYYY-MM-DD — <título>"
7. git push -u origin <rama> && gh pr create --fill --base main
   && gh pr merge --auto --squash --delete-branch

**Repo público** → sesiones de docs/higiene/CI/roadmap/vision/ejemplos/legal/micros.
**Repo pipeline** → sesiones de watermark/C2PA/benchmark/R2/track-state/tests.
**Mixta** → dos SESSION-*.md (uno por repo) y dos commits.

---

## Verificación rápida en el chat nuevo

- pwd → ¿ritmo-fuego-celestial-ai o ...-pipeline?
- git remote -v → confirmar repo
- git status → debe estar limpio, al día con origin/main
- ls docs/handoffs/ → ver activos + archive/sessions/

---

**Mantenimiento:** actualizar este archivo al cierre de cada sesión (fecha, HEADs, resumen de lo hecho, pendientes). El SESSION-YYYY-MM-DD.md de esa sesión es la fuente de detalle.