# CONTINUITY.md — Contexto de continuidad entre chats/sesiones

> **Uso:** pegar el bloque "Mini-prompt" de este archivo en un chat nuevo (o
> adjuntar este archivo + el acta de la última sesión) para retomar sin perder
> contexto. Actualizar al cierre de cada sesión.

**Última actualización:** 2026-12-27
**Sesión de referencia:** SESSION-2026-12-27.md (última, público) + SESSION-2026-12-24-pipeline.md (detalle CI) + SESSION-2026-12-29-06.md (ROADMAP v1.22.0 + README pipeline + sync CONTINUITY)
**Repo público:** ritmo-fuego-celestial-ai — HEAD origin/main = a1feb27
**Repo pipeline:** ritmo-fuego-celestial-ai-pipeline — HEAD origin/main = 7f09ebd

---

## Mini-prompt (copiar y pegar en el chat nuevo)

CONTEXTO DE CONTINUIDAD — Repo: ritmo-fuego-celestial-ai

Vengo de la sesión SESSION-2026-12-27.md (F4.5/F4.6: i18n-staging + workflows de sync + convención de usernames).
Estado al cierre:
- Repo público: HEAD = origin/main = a1feb27
- Repo pipeline: HEAD = origin/main = 7f09ebd
- Working tree limpio en ambos. Todo pusheado.

Resumen de lo hecho (no repetir):
- Higiene: .gitignore + untrack node_modules; 167 handoffs archivados + INDEX.md;
  signatures/ documentado; decisión micros/* en ARCHITECTURE.md; 40 handoffs
  archivados en pipeline + INDEX.md + .gitignore genérico.
- Ejemplos: split EXAMPLES-INDEX.md / EXAMPLES-CHANGELOG.md + script idempotente.
- CI: ci.yml duplicado revertido; validate-examples-index.yml creado y probado
  (run 50918997465 en verde).
- ROADMAP v1.19.0 (actualizado a v1.20.0 en esta continuación), VISION v1.3.0+,
  REPO-MAP público v1.16.0, REPO-MAP pipeline v1.0.0.
- ADRs 0006 (pipeline mixto JS+Python) y 0007 (analítica privacy-first) creados.
- SESSION-TEMPLATE.md creado en ambos repos.
- Acta base: docs/handoffs/archive/sessions/SESSION-2026-12-21.md (136 líneas, 8 secciones).
- Cierre (SESSION-2026-12-21-02.md): §9 añadida vía PR #4 (squash fe23b44);
  rebuild de Pages (2e5ac2e, commit vacío con bypass admin); PR #2 Dependabot
  mergeado (actions/setup-node@v5→v7); ADRs 0006/0007 ya en main.
- Archivado: SESSION-2026-12-21.md y SESSION-2026-12-21-02.md movidas a
  docs/handoffs/archive/sessions/ vía PR #6 (ef24af0) y PR #7 (8c74588);
  referencias actualizadas.
- Dependabot alerts + automated security fixes: activados.
- Documentación de previsualización local del frontend (PR #8, ROADMAP v1.20.0;
  nota en CONTINUITY.md).
- Sesión SESSION-2026-12-21-03.md creada (PR #9) y rellena (PR #13);
  añadida a INDEX.md (PR #12).

Pendientes abiertos (ninguno crítico):
1. Indentación del árbol en REPO-MAP.md del pipeline (opcional).
2. Repo pipeline: cambios en docs/ no disparan CI (comportamiento esperado).
3. "Próxima revisión" de VISION y ROADMAP: 2026-12-28 (insumos: SESSION-2026-12-24-pipeline — cron semanal watermark, canary 180s, concurrency x4 — + endpoint billing nuevo).
4. F1.2/F2.1: bucket R2 + deploy + health real (sin mantenedor asignado) →
   el shell dejará de mostrar "mantenimiento" en producción (y en local con
   health ok/degraded).
5. ~~Decidir grupo de `ci-global` (RFA)~~ — **cerrado 2026-12-24**: NO unificar
   push+PR ni cambiar a `on: [push]`. `validate` es check obligatorio en la
   protección de main; unificar el grupo de concurrency deja `validate` en
   `cancelled` en el PR y bloquea el merge; quitar `pull_request` deja el PR sin
   el check obligatorio. Se acepta la duplicación push+PR (2 runs ~30s por
   commit) como coste conocido. Si en el futuro se quiere eliminar, restringir
   `push` a `main`/ramas largas, no unificar grupos.
6. CONTINUITY puede quedar por detrás del main tras un sync con bypass
   (autorreferencia imposible: el commit del sync no puede incluir su propio
   hash). No es un bug; el HEAD real es `git log -1 origin/main` y se corrige
   en el próximo sync real.

Reglas de la casa (recordatorio):
- Cada micro es independiente (sin web/ ni app/; sin imports cruzados; aislamiento
  enforced por validate-micro.sh + ESLint + depcruise).
- Backend = repo pipeline separado. Frontend = inline en micros + raíz.
- Canonicidad: una versión vigente por documento; lo muerto a docs/history/*-ARCHIVED.
- No hay app móvil/PWA (decisión nueva si se quiere).
- Para cambios en main: PR + `gh pr merge --auto` (respeta branch protection).
  **Nota 2026-12-28:** este repo es **público** con `allow_auto_merge=true` — `--auto`
  funciona, pero es **asíncrono** (el poll de 12×10s puede no ver la transición;
  verificar con `gh pr view <rama> --json state,mergedAt` o `git pull` posterior).
  Si tras ~2 min sigue `OPEN` con checks verdes, `gh pr merge <rama> --squash
  --delete-branch` (sin `--auto`) completa el merge inmediatamente — no es bug,
  es timing de GitHub. Evitar bypass admin salvo commits vacíos justificados.
- **Limitación conocida (2026-12-29):** la protección de rama (`required_status_checks`) y el auto-merge real
  **no están disponibles** en plan GitHub Free para organizaciones (la API devuelve 403
  `Upgrade to GitHub Pro or make this repository public...` aunque el repo sea público).
  Consecuencia: `gh pr merge --auto` falla con `Protected branch rules not configured for
  this branch`; el merge manual (`gh pr merge <rama> --squash --delete-branch`) es el camino
  operativo. El check `validate` sigue ejecutándose en cada PR, pero **no hay enforcement**:
  el flujo PR + merge manual es política del equipo, no enforcement de plataforma. Aplica
  igual al repo pipeline (privado).
- **Excepción documentada (2026-12-24):** el sync de CONTINUITY.md (solo las
  líneas de HEAD y fecha) puede ir por push directo a main con bypass admin si
  el PR añade latencia sin valor. Cualquier otro cambio (reglas, pendientes,
  sesión de referencia) va por PR. Si se usa el bypass, anotarlo en el acta.
- Para crear una sesión nueva: copiar docs/handoffs/SESSION-TEMPLATE.md a
  SESSION-YYYY-MM-DD.md, rellenar, actualizar INDEX.md, PR + auto-merge.
- Antes de `git reset --hard` o `git checkout` de rama: commitear o `git stash`
  los cambios sin confirmar (un `reset --hard` descarta cambios no commiteados).
- Para sync de HEADs en CONTINUITY: anclar el reemplazo a `Repo público:` y
  `Repo pipeline:`; no usar regex laxo `HEAD origin/main = [0-9a-f]+` (pisa ambas
  líneas, incidente 2026-12-24).
- **Heredoc `cat <<'EOF'` o `python3` con `'''...'''` + Markdown con ` ``` `**
  (runbooks, actas): se rompe — los backticks + `EOF`/`'''` en el texto
  confunden el terminador y el archivo queda con bloques ` ``` ` sin cerrar
  (Markdown roto en GitHub). Para contenido con bloques de código, construir
  como **lista de líneas** (`lines = [...]`, `"\n".join(lines)`) y verificar
  tras escribir: `grep -c '```' <archivo>` == `2 × nº de bloques`. Incidente
  2026-12-24 (runbook F1.2/F2.1, 2 intentos: `cat` colgado + Python con cierres
  perdidos).
- **Diagnóstico de `X` en `gh run list`:** `gh run view <id> --log-failed`
  **no muestra nada** para runs `cancelled` (solo para `failure`). Para distinguir:
  `gh run view <id> --json jobs --jq '.jobs[] | {name, conclusion, steps: [.steps[] | select(.conclusion != "success") | .name]}'`.
  `cancelled` en push = `concurrency: cancel-in-progress` (esperado en ráfagas;
  el canary 180s lo minimiza); `failure` = bug real. Incidente 2026-12-24
  (3 X en push de `publish-watermark-test.yml` eran `cancelled` pre-canary,
  no fallos; `--log-failed` no devolvía output y confundió el diagnóstico).
- **Bloque Python en la shell:** siempre envuelto en `python3 - <<'PY' ... PY`.
  Si se pega el código Python suelto en bash, bash lo interpreta como comandos
  (`from` → sugiere `apt install mailutils`, `assert` → error de sintaxis,
  `(` → error de sintaxis, y algún fragmento puede disparar `X` → `Fatal server
  error: Server is already active for display 0`). Incidente 2026-12-25
  (dos veces: PR #47 y PR #48, mismo error).
- No mezclar dos estrategias de git sobre el mismo cambio (borrar la rama de un
  PR abierto lo cierra).
- `gh pr merge --auto` en este repo funciona pero es asíncrono: verificar
  `gh pr view <rama> --json state,mergedAt` (o `git pull` posterior) antes de
  lanzar el siguiente PR desde `main`. No asumir merge inmediato.
- No hacer `git push` a una rama cuyo PR ya está mergeado (recrea la rama y los
  commits quedan huérfanos fuera de main); para fix post-merge, rama nueva desde
  main actualizado + `git cherry-pick <hash>`.
- `$EDITOR` no está definido en la shell habitual: editar con `python3`, `sed`
  o `nano` explícito.
- Heredoc Python con backticks/$VAR: usar `<<'PY'` (con comillas) o pasar
  variables por entorno; sin comillas, bash los expande silenciosamente y
  corrompe el texto (incidente 2026-12-24).
- **NUNCA usar `python3 - <<PY` (sin comillas) si el contenido tiene backticks,
  `<...>`, `$VAR` o `!`.** Sin comillas, bash expande todo eso *antes* de pasar
  el heredoc a Python: los backticks se ejecutan como comandos (→ "no se
  encontró la orden"), `<HEAD_REAL>` se interpreta como redirección de entrada
  (→ "error de sintaxis cerca del elemento inesperado newline"), y las `$VAR`
  se sustituyen silenciosamente corrompiendo el texto. Regla: **siempre
  `python3 - <<'PY'` (con comillas)**; si necesitas pasar variables de bash,
  pásalas por entorno (`export VAR=...` + `os.environ["VAR"]` en Python), nunca
  por expansión dentro del heredoc. Incidente 2026-12-24 (runbook F1.2/F2.1) y
  reincidencia 2026-12-27 (acta SESSION-2026-12-27-02: el heredoc sin comillas
  corrompió el script y el acta no se creó; se rehízo con `<<'PY'` + entorno).

Mi petición para esta sesión: [ESCRIBE AQUÍ QUÉ QUIERES HACER]

---

## Versión corta (si no quieres pegar el bloque entero)

Continúo desde ritmo-fuego-celestial-ai (repo público: a1feb27; pipeline: 7f09ebd).
Adjunto SESSION-2026-12-27.md (acta pública) y SESSION-2026-12-24-pipeline.md
(detalle CI). Si hace falta contexto previo, SESSION-2026-12-24.md.
Quiero: [PETICIÓN].
Reglas: micros independientes (sin web/app, sin imports cruzados); backend en repo
pipeline; canonicidad documental; no PWA/app móvil; cambios en main vía PR + auto-merge.

---

## Qué adjuntar en el chat nuevo

1. Pega el Mini-prompt (o la versión corta) con tu petición en [ESCRIBE AQUÍ...].
2. Adjunta SESSION-2026-12-27.md (acta pública) y SESSION-2026-12-24-pipeline.md
   (detalle CI). Si hace falta contexto previo, SESSION-2026-12-24.md.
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

## Previsualizar el frontend en local (sin tocar el repo)

El frontend es JAMstack sin build: se sirve estático y se ve en el navegador.

    cd ~/projects-repo/ritmo-fuego-celestial-ai
    python3 -m http.server 8000

Luego abrir:
- http://localhost:8000/ → shell (es)
- http://localhost:8000/en/index.html → shell (en)
- http://localhost:8000/micros/ritmo-worship/index.html
- http://localhost:8000/micros/ritmo-preaching/index.html
- http://localhost:8000/micros/ritmo-meditation/index.html
- http://localhost:8000/micros/ritmo-study/index.html

Parar con Ctrl+C. No escribe nada en el repo.

**Por qué el shell muestra "Los micros están en mantenimiento" en local:**
- `index.json` apunta `health_url` a `https://content.ritmofuegocelestialai.com/<micro>/health.json` (R2, producción), no a localhost.
- `engine.js` exige `status: "ok"` o `"degraded"` para contar un micro como vivo; un `health.json` con `status: "built"` NO cuenta como vida (S110).
- Hoy los `health.json` locales están en `built` y el bucket R2 no existe (F1.2), así que el ping a producción no devuelve vivo y el shell cae en mantenimiento.
- Los micros individuales sí se ven porque cargan su `data/index.json` local directamente, sin ping a `health_url`.

Esto es comportamiento esperado hasta F1.2/F2.1 (deploy + health real). No es un bug del frontend.

---

**Mantenimiento:** actualizar este archivo al cierre de cada sesión (fecha, HEADs, resumen de lo hecho, pendientes). El SESSION-YYYY-MM-DD.md de esa sesión es la fuente de detalle.

**Nota (2026-12-27):** el script de sync de HEADs solo actualiza la cabecera (`Última actualización`, `Sesión de referencia`, `Repo público/pipeline`). El **Mini-prompt** y la **Versión corta** deben sincronizarse a mano cuando cambien los HEADs — de lo contrario quedan con valores obsoletos (incidente detectado en SESSION-2026-12-27).
