# CONTINUITY.md — Contexto de continuidad entre chats/sesiones

> **Uso:** pegar el bloque "Mini-prompt" de este archivo en un chat nuevo (o
> adjuntar este archivo + el acta de la última sesión) para retomar sin perder
> contexto. Actualizar al cierre de cada sesión.

**Última actualización:** 2026-12-31
**Sesión de referencia:** SESSION-2026-12-31-05 (diseño visual + arquitectura del backend; ADR 0012; HEAD pipeline 87cce14, público 4d3db38)
**Repo público:** ritmo-fuego-celestial-ai — HEAD origin/main = 7d05547
**Repo pipeline:** ritmo-fuego-celestial-ai-pipeline — HEAD origin/main = 87cce14
**Repo staging (maestro):** ritmo-fuego-celestial-ai-staging — HEAD origin/main = 2d5f8ca

> **Nota:** HEAD refleja el último commit antes del sync; el commit del sync
> y el chore posterior quedan 1-2 commits por detrás por autorreferencia
> imposible (no es bug).

---

## Mini-prompt (copiar y pegar en el chat nuevo)

CONTEXTO DE CONTINUIDAD — Repo: ritmo-fuego-celestial-ai

Vengo de la sesión SESSION-2026-12-31-05 (diseño visual + arquitectura del backend; HEAD main = 4d3db38)
Estado al cierre:
- Repo público: HEAD = origin/main = 7d05547
- Repo pipeline: HEAD = origin/main = 87cce14
- Repo staging (maestro): HEAD = origin/main = 2d5f8ca
- Working tree limpio en los tres. Todo pusheado.
- Ramas remotas: SOLO origin/main en los tres.

Resumen de lo hecho (no repetir):
- **Pasos 10-12 (2026-12-30):** Paso 10 legal cerrado (P10-A..D: Estado explícito en LEVEL-1/LEVEL-2, anexos v1.1.0→v1.1.1, nota de hashes en signatures/README). Paso 11 handoffs cerrado (P11-A: ADRs 0008-0011 en INDEX; P11-B: archive/sessions → 2026-12-29-08). Paso 12 examples cerrado (P12-A/B: docs/examples/README.md creado; 43 examples -APPROVED; cobertura WORSHIP 6, PREACHING 5, MEDITATION 9, STUDY 23; G11 ROMANOS vs ROMANS cubierto). Opcionales 9-10 cerrados (G6, G9, G10, P10-E CHANGELOG). i18n: bloque A (parity doc) + C (canonicidad, 3 ubicaciones en docs/TRANSLATION.md) en ed51e4d; bloque B (workflows sync) YA estaba completo (verify-signatures.py: status approved + doble firma + regla 6). Deuda §5: 10/11 cerrados; #10 gitleaks-action@v2 = nota informativa no bloqueante.
- F1.2 cerrado: bucket R2 `ritmo-fuego-content` (ENAM), custom domain
  `content.ritmofuegocelestialai.com`, CORS (AllowedOrigins apex+www, GET/HEAD),
  API token S3 `pipeline-github-actions`, 4 `health.json` en R2 (`ok`),
  `index.json` con los 4 micros en `active`, `scheduled-healthcheck.yml` con 4 URLs
  activas, shell verificado en navegador (HTTP/2 200). DNS migrado a Cloudflare;
  `CNAME` corregido con bypass admin (`5d8f250`). PRs #79, #80, #81, pipeline #21.
- ROADMAP v1.23.0: F1.2 marcado [x]; matiz branch protection plan Free en F0.3/F1.3;
  runbook F1.2 en docs/runbooks/F1.2-F2.1-r2-deploy-health.md.
- SESSION-2026-12-29-06: ROADMAP v1.22.0 + README pipeline (cron semanal, canary
  180s, PUBLIC_REPO_TOKEN) + sync CONTINUITY.
- SESSION-2026-12-27-03 (pipeline): smoke test real (bug path master/.github/scripts/verify-signatures.py),
  regla 6 fase 2 (check_signed_after_last_commit con EXEMPT_PATHS exacta, no substring),
  re-sync CONTINUITY (dos CONTINUITY independientes), limpieza (46 refs recortadas).
- **F2.1 smoke test real (2026-12-28):** worship (0.9947), preaching (0.9752), meditation (0.9913); 8/8 uploaded en R2; pipeline funciona de punta a punta.
- **F0.4 C2PA (2026-12-28):** C2PA embebido en `smoke-test-025` (worship); validator oficial (`verify.contentauthenticity.org`) reconoce el C2PA (self-signed, "No reconocido" esperado); watermark 0.9978.
- **F1.6 monitor externo (2026-12-28):** UptimeRobot con 5 monitores (shell + 4 health_url), intervalo 5 min, alertas por email, 100% uptime.
- F4.5/F4.6 (2026-12-27): i18n-staging (5 idiomas draft), workflows de sync
  (sync-to-master.yml, sync-to-public.yml), convención usernames rfc-ai-<rol>-<idioma>,
  shared/i18n-global/ (5 idiomas).
- **Fix CI pipeline (SESSION-2026-12-31-04):** parser Python con limpieza ANSI (re.sub)
  + split("|") en lugar de awk; NO_COLOR=1 en step de tests; thresholds por archivo
  quitados (Node 22 los aplica por archivo; global >= 80%). PR #57 mergeado (f90840e);
  validate-pipeline en main en verde (run 53084381076). Acta en pipeline:
  SESSION-2026-12-31-04-pipeline.md (commit c3e78e6).
- **Backend diseño + arquitectura (SESSION-2026-12-31-05):** B0 `brand.json` + `DESIGN-VISUAL.md` + plantilla SVG con variante cover/background + watermark + pie track_id (13/13 tests); B1 `ARCHITECTURE.md` (contratos de datos, JS↔Python, fail-closed/fail-open, resumibilidad, observabilidad) con revisión manual contra el código; B2 ADR 0012 + fila en decisions/README; B5 decisión: mantener duplicación publish-* (reevaluar con study); B6 REPO-MAP v1.0.5 + actas + sync. Commit pipeline 87cce14.

Pendientes abiertos:
1. ~~TMS (Locize)~~ — **cerrado 2026-12-28:** no usar Locize (Git + PR; ver docs/TRANSLATION.md).
2. Cuentas de revisores rfc-ai-linguist-* / rfc-ai-doctrinal-*: pendiente de contratación.
3. ~~Workflows de sync: doble firma + status approved + quitar exit 1~~ — **cerrado 2026-12-30:** verify-signatures.py implementa status==approved + doble firma + regla 6. Solo falta smoke test del camino feliz.
4. Smoke test del camino feliz: requiere i18n firmado real (es.json sigue draft). Bloqueado.
5. Revisión VISION/ROADMAP: 2027-01-28.
6. ~~Canonicidad i18n~~ — **cerrado 2026-12-30:** 3 ubicaciones documentadas en docs/TRANSLATION.md (ed51e4d): i18n/ (shell) vs shared/i18n-global/ (legal) vs micros/*/i18n/ (UI).
7. i18n parity hi/pt/zh: bloqueado por traductor Nivel 1 (excepción CI --allow-missing hi,pt,zh activa). Causa raíz: PR #90.
8. ~~#10 deuda §5: gitleaks-action@v2 licencia~~ — **cerrado 2026-12-30:** nota informativa no bloqueante; decisión: mantener v2, migración descartada por ahora (ver CHANGELOG.md §Notas).
9. Opcionales Paso 10 no aplicados: P10-F (SPANISH v1.1.2 vs otros v1.1.1) — decisión: no tocar.
10. **F1.6 Telegram — cerrado 2026-12-30** (bot `@RitmoFuego_Healthbot`; token rotado y validado 2026-12-30: BotFather revoke + `TELEGRAM_BOT_TOKEN` actualizado en GitHub; prueba controlada con PR #118, revertido en `711197b`).

Reglas de la casa (recordatorio):
- Micros independientes (sin web/ ni app/; sin imports cruzados).
- Backend = repo pipeline separado. Frontend = inline en micros + raíz.
- Canonicidad: una versión vigente por documento.
- No PWA/app móvil.
- **Branch protection NO disponible en plan GitHub Free orgs** (API 403; `gh pr merge --auto`
  falla con "Protected branch rules not configured"). El merge manual
  (`gh pr merge <rama> --squash --delete-branch`) es el camino operativo. El check
  `validate` se ejecuta pero no hay enforcement: PR + merge manual es política del equipo.
- **Excepción documentada (2026-12-24):** el sync de CONTINUITY.md (solo líneas de HEAD
  y fecha) puede ir por push directo a main con bypass admin si el PR añade latencia sin
  valor. Cualquier otro cambio va por PR. Si se usa el bypass, anotarlo en el acta.
- **Sync de CONTINUITY (fix robusto):** calcular el hash dentro del propio Python con `subprocess.check_output(["git","log","-1","--format=%h","origin/main"])`; NO usar `export`/`os.environ` (falló 2026-12-31, dejó literal `<NUEVO_HASH>` en CONTINUITY).
- **Autorreferencia imposible:** el commit del sync no puede incluir su propio hash;
  CONTINUITY queda 1+ commit detrás del HEAD real. No es bug.
- **Verificación de coherencia:** anclar a "Repo público:" / "Repo pipeline:" (regex laxo
  pisa ambas líneas).
- **Heredoc:** SIEMPRE `python3 - <<'PY'` (con comillas). NUNCA `<<PY` sin comillas con
  backticks, `<...>`, `$VAR` o `!`. Variables de bash → `export VAR=...` + `os.environ["VAR"]`
  en Python.
- **Copy-paste de bloques `python3 - <<'PY' ... PY`:** pasar SOLO el comando (el heredoc completo). No mezclar markdown/texto fuera del `PY` en el mismo bloque: el shell ejecuta lo suelto como comandos y puede quedar un `>` esperando input (Ctrl+C para salir).
- **Heredoc con Markdown con bloques ` ``` `:** construir como lista de líneas
  (`lines = [...]`, `"\n".join(lines)`) y verificar `grep -c '```'` == 2 × nº de bloques.
- **Bloque Python en shell:** siempre `python3 - <<'PY' ... PY`. Si se pega Python suelto
  en bash, bash lo interpreta como comandos.
- **Diagnóstico de `X` en `gh run list`:** `gh run view <id> --log-failed` no muestra nada
  para `cancelled`. Usar `gh run view <id> --json jobs`.
- **No mezclar dos estrategias de git** sobre el mismo cambio (borrar rama de PR abierto
  lo cierra).
- **No hacer `git push` a rama con PR ya mergeado** (recrea rama huérfana). Para fix
  post-merge: rama nueva desde main actualizado + `git cherry-pick <hash>`.
- **`$EDITOR` no definido** en la shell habitual: editar con `python3`, `sed` o `nano` explícito.
- **No unificar grupo de concurrency `ci-global`** (decisión cerrada 2026-12-24): `validate`
  es check obligatorio; unificar deja `validate` en `cancelled` y bloquea el merge.
- **`gh pr merge --auto` asíncrono:** verificar con `gh pr view <rama> --json state,mergedAt`
  o `git pull` posterior. Si tras ~2 min sigue OPEN con checks verdes, `gh pr merge <rama>
  --squash --delete-branch` sin `--auto`.
- **Paths de workflows con checkouts múltiples:** invocar el script con el prefijo del path
  del checkout (`master/.github/scripts/...`), NO desde la raíz del workspace.
- **Exenciones en scripts de verificación:** lista blanca exacta (set de paths), NUNCA
  substring match (`"_example" in path` es bypassable).
- **INDEX.md obligatorio en cada sesión:** al crear SESSION-YYYY-MM-DD.md, añadir la
  entrada en INDEX.md en el mismo commit (o ejecutar `bash docs/scripts/rebuild-index.sh`).
- **Previsualización local del frontend:** `python3 -m http.server 8000` desde la raíz;
  abrir `http://localhost:8000/` (shell) o `/micros/{micro}/index.html`. El shell muestra
  "mantenimiento" en local porque `health_url` apunta a R2 (producción) y `engine.js` solo
  cuenta `status: ok|degraded` como vida (S110). No es bug.

Mi petición para esta sesión: [ESCRIBE AQUÍ QUÉ QUIERES HACER]

---

## Verificación rápida en el chat nuevo

- pwd → debe terminar en ritmo-fuego-celestial-ai
- git remote -v → confirmar repo público
- git status → limpio, al día con origin/main
- git log -1 --oneline origin/main → dd6f6e0 (o HEAD real)
- ls docs/handoffs/ → INDEX.md, README.md, SESSION-TEMPLATE.md, CONTINUITY.md, archive/

---

**Mantenimiento:** actualizar este archivo al cierre de cada sesión (fecha, HEAD, resumen, pendientes). El SESSION-YYYY-MM-DD.md de esa sesión es la fuente de detalle.

> **⚠️ Nota sobre el patrón de sync (descubierto 2026-12-31):** el script de sync de CONTINUITY **no debe** hacer reemplazo global de hashes. Debe actualizar SOLO las líneas del repo público (L9 cabecera, L23 sesión ref, L25 Mini-prompt). Los hashes de pipeline (L10, L26) y staging (L11, L27) tienen sus propios valores y NO deben pisarse. Patrón robusto:
>
> ```python
> patterns = [
>     (r"(\*\*Repo público:\*\* ritmo-fuego-celestial-ai — HEAD origin/main = )([0-9a-f]{7})", r"\g<1>" + new),
>     (r"(- Repo público: HEAD = origin/main = )([0-9a-f]{7})", r"\g<1>" + new),
>     (r"(HEAD main = )([0-9a-f]{7})", r"\g<1>" + new),
> ]
> for pat, repl in patterns:
>     s, n = re.subn(pat, repl, s, count=1)
> ```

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
