# Handoffs — Índice

## Archivos activos (raíz de `docs/handoffs/`)

### Meta / plantillas
- `README.md` — cómo usar esta carpeta de handoffs
- `SESSION-TEMPLATE.md` — plantilla para nuevas sesiones (copiar y renombrar a `SESSION-YYYY-MM-DD.md`)
- `CONTINUITY.md` — contexto de continuidad entre chats/sesiones (mini-prompt + reglas + pendientes; actualizar al cierre)

### Sesiones (más reciente primero)
- `SESSION-2026-12-31-05.md` — Diseño visual + arquitectura del backend (pipeline) + ADR 0012
- `SESSION-2026-12-31-04.md` — Fix CI del pipeline (coverage por archivo en Node 22) + PR 4 pendiente
- `SESSION-2026-12-31-03.md` — Verificación de los 5 pendientes abiertos (todos siguen bloqueados)
- `SESSION-2026-12-31-02.md` — corrección de CONTINUITY + regla de sync robusto
- `SESSION-2026-12-31-01.md` — verificación de bloqueos + higiene documental (INDEX)
- `SESSION-2026-12-30-18.md` — rotación y validación del token Telegram (F1.6)
- `SESSION-2026-12-30-17.md` — cierre F1.6 Telegram + fix UA Cloudflare BIC

### Otros documentos activos
- `ADDENDUM-S39-FIX.md` — addendum de la sesión S39 (corrección puntual; ver archivo)
- `C2PA-F04-CENSO-B12.md` — censo C2PA F0.4 (B12)
- `SOURCES-ZH-HI-B11-CENSO.md` — fuentes zh/hi (censo B11)
- `i18n-signature-example.json` — ejemplo de referencia para firmar `i18n-staging/<lang>.json` (status approved + doble firma); exento en `verify-signatures.py`; no usar en producción

### Decisiones (ADRs)
- `../decisions/0000-template.md` — Plantilla de ADR
- `../decisions/0001-micros-por-vertical.md`
- `../decisions/0002-audioseal-python.md`
- `../decisions/0003-c2pa-content-credentials.md`
- `../decisions/0004-study-vertical.md`
- `../decisions/0005-multi-repo-i18n-governance.md`
- `../decisions/0006-pipeline-mixto-js-python.md`
- `../decisions/0007-analitica-privacy-first.md`
- `../decisions/0008-no-locize-git-pr.md`
- `../decisions/0009-r2-content-store.md`
- `../decisions/0010-github-pages-hosting.md`
- `../decisions/0011-csp-lista-cerrada.md`
- `../decisions/README.md` — Índice de ADRs

### Runbooks
- `../runbooks/F1.2-F2.1-r2-deploy-health.md` — cierre F1.2 (R2 + custom domain + CORS + health)
- `../runbooks/F2.1-smoke-test-camino-feliz.md` — smoke test del camino feliz (bloqueado por es.json draft)

## Archivo histórico
- `archive/shell/` — Handoffs por sesión de shell (S01–S124; S111 ausente — hueco histórico, no regenerar)
- `archive/original/` — Handoffs originales (B01–B29)
- `archive/esqueleto/` — Handoffs de esqueleto
- `archive/sessions/` — Sesiones fechadas (2026-11-24-02 → 2026-12-30-16; actualizado 2026-12-30)

> Nota: los archivos en `archive/` se conservan solo como referencia histórica.
> No se mantienen activamente.