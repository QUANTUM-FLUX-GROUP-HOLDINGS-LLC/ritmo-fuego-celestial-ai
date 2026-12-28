# CONTINUITY.md — Contexto de continuidad entre chats/sesiones

> **Uso:** pegar el bloque "Mini-prompt" de este archivo en un chat nuevo (o
> adjuntar este archivo + el acta de la última sesión) para retomar sin perder
> contexto. Actualizar al cierre de cada sesión.

**Última actualización:** 2026-12-27
**Sesión de referencia:** SESSION-2026-12-27-03 (pipeline, smoke test + regla 6 + re-sync CONTINUITY + limpieza) + SESSION-2026-12-27.md (público, F4.5/F4.6)
**Repo público:** ritmo-fuego-celestial-ai — HEAD origin/main = 15329c7
**Repo pipeline:** ritmo-fuego-celestial-ai-pipeline — HEAD origin/main = 59e24bb

---

## Mini-prompt (copiar y pegar en el chat nuevo)

CONTEXTO DE CONTINUIDAD — Repo: ritmo-fuego-celestial-ai

Vengo de la sesión SESSION-2026-12-27-03 (pipeline: smoke test real + regla 6 fase 2 + re-sync CONTINUITY + limpieza).
Estado al cierre:
- Repo público: HEAD = origin/main = 15329c7
- Repo pipeline: HEAD = origin/main = 59e24bb
- Repo staging: HEAD = origin/main = 04168f4
- Working tree limpio en los tres. Todo pusheado.
- Ramas remotas: SOLO origin/main en los tres (46 refs recortadas + docs/continuity-head-sync borrada).

Resumen de lo hecho (no repetir):
- A — Smoke test real cerrado: bug de path en sync-to-public.yml
  (invocaba python3 .github/scripts/verify-signatures.py desde la raíz del
  workspace, donde no existe). Fix: master/.github/scripts/verify-signatures.py
  (el staging se clona en master/). PRs #103 (público) y #4 (staging).
  Run 52190011637 confirma FAIL: _meta.status debe ser 'approved'
  (recibido: 'draft'), exit 1.
- D — Regla 6 fase 2: check_signed_after_last_commit() vía
  git log -1 --format=%at -- <file>; exención lista blanca exacta
  (EXEMPT_PATHS, NO substring match — endurecido tras detectar que
  "_example" in file_path era bypassable); test negativo real con archivo
  dentro del repo commiteado → FAIL: signed_at (...) es anterior a la última
  modificación del archivo, exit 1. PRs #102 (público, d07b694) y #5
  (staging, 04168f4).
- B — Re-sync CONTINUITY: son DOS CONTINUITY independientes (no uno que se
  propaga). Público: docs/handoffs/CONTINUITY.md con referencias a
  público+pipeline. Pipeline: docs/handoffs/CONTINUITY.md con referencias a
  pipeline+público. Staging NO tiene CONTINUITY (por diseño). PRs #48
  (pipeline, fbc93cb) y #104 (público, 15329c7).
- C — Limpieza: git remote prune origin en los tres. 46 refs obsoletas
  recortadas (público 1, staging 2, pipeline 43). Borrada
  docs/continuity-head-sync (última rama no-main).

Hecho en sesiones anteriores del público (no repetir):
- F4.5/F4.6: i18n-staging + workflows de sync + convención de usernames.
- Higiene: .gitignore + untrack node_modules; 167 handoffs archivados + INDEX.md;
  signatures/ documentado; decisión micros/* en ARCHITECTURE.md.
- Ejemplos: split EXAMPLES-INDEX.md / EXAMPLES-CHANGELOG.md + script idempotente.
- CI: ci.yml duplicado revertido; validate-examples-index.yml creado y probado
  (run 50918997465 en verde).

Pendientes abiertos:
1. TMS (Locize): decisión de negocio.
2. Cuentas de revisores rfc-ai-linguist-* / rfc-ai-doctrinal-*: pendiente
   de contratación.
3. Smoke test del camino feliz: requiere i18n firmado real (el es.json sigue
   draft). El negativo ya está validado (run 52190011637); el positivo está
   validado a nivel de script con _example-signed.json y
   docs/handoffs/i18n-signature-example.json.
4. Re-sync opcional de CONTINUITY si hay cambios reales que lo justifiquen
   (desfase de 2 commits en pipeline y 1 en público, aceptado por autorreferencia).

Reglas de la casa (recordatorio):
- Micros independientes (sin web/ ni app/; sin imports cruzados).
- Backend = repo pipeline separado. Frontend = inline en micros + raíz.
- Canonicidad: una versión vigente por documento.
- No PWA/app móvil.
- Cambios en main vía PR + gh pr merge --auto (asíncrono en este repo;
  verificar con gh pr view o git pull posterior; si tras ~2 min sigue OPEN
  con checks verdes, gh pr merge <rama> --squash --delete-branch sin --auto).
- HEREDOC: SIEMPRE python3 - <<'PY' (con comillas). NUNCA <<PY sin comillas
  con backticks, <...>, $VAR o !. Variables de bash → export VAR=... +
  os.environ["VAR"] en Python. Reincidencia 2026-12-27 (acta no creada).
  Regla endurecida en CONTINUITY.
- Autorreferencia imposible: el commit del sync no puede incluir su propio
  hash; CONTINUITY queda 1+ commit detrás del HEAD real. No es bug.
- Verificación de coherencia: anclar a "Repo público:" / "Repo pipeline:"
  (regex laxo pisa ambas líneas).
- Paths de workflows con checkouts múltiples: el script debe invocarse con
  el prefijo del path del checkout (p. ej. master/.github/scripts/...), NO
  desde la raíz del workspace. Verificado en 2026-12-27 (bug A).
- **INDEX.md obligatorio en cada sesión:** al crear SESSION-YYYY-MM-DD.md,
  añadir la entrada en INDEX.md en el mismo commit (o ejecutar
  `bash docs/scripts/rebuild-index.sh`). Si el INDEX no se actualiza en el
  mismo commit, el PR se rechaza. (Regla añadida 2026-12-29 tras detectar
  que SESSION-2026-12-27-03.md existía pero no estaba en INDEX.)
- Exenciones en scripts de verificación: lista blanca exacta (set de paths),
  NUNCA substring match ("_example" in path es bypassable).

Mi petición para esta sesión: [ESCRIBE AQUÍ QUÉ QUIERES HACER]

---

## Verificación rápida en el chat nuevo

- pwd → debe terminar en ritmo-fuego-celestial-ai
- git remote -v → confirmar repo público
- git status → limpio, al día con origin/main
- ls docs/handoffs/ → INDEX.md, README.md, SESSION-TEMPLATE.md, CONTINUITY.md, archive/

---

**Mantenimiento:** actualizar este archivo al cierre de cada sesión (fecha, HEAD, resumen, pendientes). El SESSION-YYYY-MM-DD.md de esa sesión es la fuente de detalle.

---

## Qué adjuntar en el chat nuevo

1. Pega el Mini-prompt (o la versión corta) con tu petición en [ESCRIBE AQUÍ...].
2. Adjunta la última SESSION-*.md del público (acta completa) — o pega §3 (commits), §6 (pendientes), §7 (verificación).
3. Opcional: adjunta INDEX.md (qué más hay activo).

---

## Cómo crear una sesión nueva (no continuación)

1. cd ~/projects-repo/ritmo-fuego-celestial-ai/docs/handoffs
2. cp SESSION-TEMPLATE.md SESSION-YYYY-MM-DD.md
3. Rellenar con el editor (o python3 replace para campos puntuales)
4. Actualizar INDEX.md (añadir entrada en "Archivos activos")
5. git add docs/handoffs/SESSION-YYYY-MM-DD.md docs/handoffs/INDEX.md
6. git commit -m "docs(handoffs): SESSION-YYYY-MM-DD — <título>"
7. git push origin main
