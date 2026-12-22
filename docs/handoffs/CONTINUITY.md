# CONTINUITY.md — Contexto de continuidad entre chats/sesiones

> **Uso:** pegar el bloque "Mini-prompt" de este archivo en un chat nuevo (o
> adjuntar este archivo + SESSION-2026-12-21.md) para retomar sin perder
> contexto. Actualizar al cierre de cada sesión.

**Última actualización:** 2026-12-21
**Sesión de referencia:** SESSION-2026-12-21.md
**Repo público:** ritmo-fuego-celestial-ai — HEAD origin/main = 99ad603
**Repo pipeline:** ritmo-fuego-celestial-ai-pipeline — HEAD origin/main = fa5e4f3

---

## Mini-prompt (copiar y pegar en el chat nuevo)

CONTEXTO DE CONTINUIDAD — Repo: ritmo-fuego-celestial-ai

Vengo de la sesión SESSION-2026-12-21.md (adjunta). Estado al cierre:
- Repo público: HEAD = origin/main = 99ad603 (25 commits: 2052fe5..99ad603)
- Repo pipeline: HEAD = origin/main = fa5e4f3 (6 commits: 6efa86b..fa5e4f3)
- Working tree limpio en ambos. Todo pusheado.

Resumen de lo hecho hoy (no repetir):
- Higiene: .gitignore + untrack node_modules; 167 handoffs archivados + INDEX.md;
  signatures/ documentado; decisión micros/* en ARCHITECTURE.md; 40 handoffs
  archivados en pipeline + INDEX.md + .gitignore genérico.
- Ejemplos: split EXAMPLES-INDEX.md / EXAMPLES-CHANGELOG.md + script idempotente.
- CI: ci.yml duplicado revertido; validate-examples-index.yml creado (aún no disparado).
- ROADMAP v1.19.0, VISION v1.3.0, REPO-MAP público v1.16.0, REPO-MAP pipeline v1.0.0.
- ADRs 0006 (pipeline mixto JS+Python) y 0007 (analítica privacy-first) creados.
- SESSION-TEMPLATE.md creado en ambos repos (plantilla para nuevas sesiones).
- Acta: docs/handoffs/SESSION-2026-12-21.md (136 líneas, 8 secciones).

Pendientes abiertos (ninguno crítico):
1. Indentación del árbol en REPO-MAP.md del pipeline (opcional).
2. Verificar GitHub Actions tras los nuevos commits (ci-global en público;
   pipeline no dispara por cambios en docs/).
3. Branch protection: push directo bypasea (admin) en público.
4. validate-examples-index.yml no se ha disparado aún (solo corre si cambian
   docs/examples/**, EXAMPLES-INDEX.md o docs/scripts/rebuild-examples-index.sh).
5. "Próxima revisión" de VISION y ROADMAP: 2026-12-28.

Reglas de la casa (recordatorio):
- Cada micro es independiente (sin web/ ni app/; sin imports cruzados; aislamiento
  enforced por validate-micro.sh + ESLint + depcruise).
- Backend = repo pipeline separado. Frontend = inline en micros + raíz.
- Canonicidad: una versión vigente por documento; lo muerto a docs/history/*-ARCHIVED.
- No hay app móvil/PWA (decisión nueva si se quiere).
- Para crear una sesión nueva: copiar docs/handoffs/SESSION-TEMPLATE.md a
  SESSION-YYYY-MM-DD.md, rellenar, actualizar INDEX.md, commit+push.

Mi petición para esta sesión: [ESCRIBE AQUÍ QUÉ QUIERES HACER]

---

## Versión corta (si no quieres pegar el bloque entero)

Continúo desde ritmo-fuego-celestial-ai (repo público: 99ad603; pipeline: fa5e4f3).
Adjunto SESSION-2026-12-21.md con todo el contexto y pendientes.
Quiero: [PETICIÓN].
Reglas: micros independientes (sin web/app, sin imports cruzados); backend en repo
pipeline; canonicidad documental; no PWA/app móvil.

---

## Qué adjuntar en el chat nuevo

1. Pega el Mini-prompt (o la versión corta) con tu petición en [ESCRIBE AQUÍ...].
2. Adjunta SESSION-2026-12-21.md (acta completa) — o pega §3 (commits), §6 (pendientes), §7 (verificación).
3. Opcional: adjunta INDEX.md (qué más hay activo) y ROADMAP.md / VISION.md si la petición los toca.

---

## Cómo crear una sesión nueva (no continuación)

1. cd ~/projects-repo/<repo>/docs/handoffs
2. cp SESSION-TEMPLATE.md SESSION-YYYY-MM-DD.md
3. Rellenar con el editor (o python3 replace para campos puntuales)
4. Actualizar INDEX.md (añadir entrada en "Archivos activos")
5. git add docs/handoffs/SESSION-YYYY-MM-DD.md docs/handoffs/INDEX.md
6. git commit -m "docs(handoffs): SESSION-YYYY-MM-DD — <título>"
7. git push origin main

**Repo público** → sesiones de docs/higiene/CI/roadmap/vision/ejemplos/legal/micros.
**Repo pipeline** → sesiones de watermark/C2PA/benchmark/R2/track-state/tests.
**Mixta** → dos SESSION-*.md (uno por repo) y dos commits.

---

## Verificación rápida en el chat nuevo

- pwd → ¿ritmo-fuego-celestial-ai o ...-pipeline?
- git remote -v → confirmar repo
- git status → debe estar limpio, al día con origin/main
- ls docs/handoffs/ → ver activos + archive/

---

**Mantenimiento:** actualizar este archivo al cierre de cada sesión (fecha, HEADs, resumen de lo hecho, pendientes). El SESSION-YYYY-MM-DD.md de esa sesión es la fuente de detalle.
