# ROADMAP.md — Ritmo Fuego Celestial AI

## Resumen Ejecutivo

| Fase | Duración | Entregable principal | Estado |
|------|----------|---------------------|--------|
| **Fase 0: Legal & Seguridad** | Semanas 1-2 | Contratos, licencias, watermarking | 🟡 En progreso |
| **Fase 1: Repos & Arquitectura** | Semanas 3-4 | 4 repos configurados, ramas, permisos | 🟡 En progreso (repo público, pipeline, R2, staging y monitor vivos; backup frío, secrets y tokens pendientes) |
| **Fase 2: Pipeline MVP** | Semanas 5-8 | Pipeline worship, preaching, meditation (+ study, §6.5) | 🟡 En progreso (watermark/C2PA/derive/track-state + generadores audio/lyrics/transcript/timeline vivos; faltan generate-image en preaching/meditation y smoke test del camino feliz) |
| **Fase 3: Micros MVP** | Semanas 9-12 | 4 micros funcionales con su interfaz + shell con health check | 🟡 En progreso (interfaz viva; audio real verificado en smoke test; R2/health cerrado; falta health check en 3 capas end-to-end) |
| **Fase 4: Traducción MVP** | Semanas 13-16 | 5 idiomas core, TMS, staging | ⏳ Pendiente |
| **Fase 5: Lanzamiento MVP** | Semanas 17-20 | 5 idiomas x 5 géneros x 4 verticales | ⏳ Pendiente |
| **Fase 6: Escala** | Mes 6+ | 30 idiomas x 52 géneros | ⏳ Pendiente |

---

## Fase 0: Legal & Seguridad (Semanas 1-2)

### Objetivo
Blindar el proyecto legalmente antes de escribir una línea de código público.

### Tareas

#### 0.1 Contratos y Licencias
- [x] Redactar **contrato marco** de revisores Nivel 1 (con cláusula 6 de confidencialidad + checkpoint doctrinal). → `legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md`
- [x] Redactar **5 anexos** (es, en, pt, zh, hi). → `legal/contracts/annexes/` — **🔴 pendiente asesoría de abogado por jurisdicción para zh y hi** (presupuesto reservado, ver sección Presupuesto).
- [x] Redactar **acuerdo de voluntario** Nivel 2 (con confidencialidad simplificada). → `legal/volunteer-agreements/LEVEL-2-VOLUNTEER-AGREEMENT.md`
- [x] Crear `LICENSE` (MIT — © Ritmo Fuego Celestial AI LLC).
- [x] Crear `LICENSE-CONTENT.md` (CC BY-NC-ND 4.0 + addendum anti-voz).
- [ ] Registrar la marca "Ritmo Fuego Celestial AI" (clases 9, 41, 42).
- [x] **Contrato de cesión de voz** (consentimiento documentado del titular). → `legal/contracts/VOICE-CESSION-CONTRACT.md` — 🔴 **firmarlo es bloqueante; sin firma no se genera audio.**

#### 0.2 Protección de Voz
- [x] ADR 0002 aceptado (`docs/decisions/0002-audioseal-python.md`).
- [x] Esquema de `watermark_id` en metadatos (determinista: micro + album_id + track_id + language + version) — formalizado en `shared/contracts/metadata.schema.json`.
- [x] `pipeline/config/watermark.json` en el repo de pipeline (umbral 0.90, `sample_rate` 16000, modelos AudioSeal 16 bits — no hardcodeado; S-sesión de pipeline).
- [x] `SECURITY.md` documenta que la voz está marcada.
- [x] `docs/runbook.md` incluye el comando de auditoría de watermark.

> **Regla (ADR 0002):** el watermark se aplica sobre WAV PCM crudo ANTES de la compresión MP3. Fail-closed: si el paso de watermark falla, el track no se publica. No existe ruta de publicación con audio sin marcar.

#### 0.3 Seguridad del Repo
- [x] Repo público con PR + required checks. **Matiz 2026-12-29:** la API de branch protection devuelve 403 en plan GitHub Free para organizaciones (`Upgrade to GitHub Pro or make this repository public...`) aunque el repo sea público. Consecuencia: `gh pr merge --auto` falla con `Protected branch rules not configured for this branch`; el merge manual (`gh pr merge <rama> --squash --delete-branch`) es el camino operativo. El check `validate` sigue ejecutándose en cada PR, pero **no hay enforcement**: el flujo PR + merge manual es política del equipo, no enforcement de plataforma. Documentado en `CONTINUITY.md` (2026-12-29).
- [x] Secret scanning + push protection (activar en Settings → Code security).
- [x] Dependabot activo (`.github/dependabot.yml`).
- [x] `SECURITY.md` (política de reporte privado + CSP con lista cerrada de orígenes).
- [x] CODEOWNERS para zonas sensibles.

#### 0.4 Transparencia AI
- [x] Badge "AI" definido para la UI (clave `ui_global.badge_ai`).
- [x] Template de README por descarga. → `docs/README-DOWNLOAD-template.txt`
- [x] `COMPLIANCE.md` con cumplimiento del Artículo 50.
- [x] **Validar ADR 0003 (C2PA)** en un sample real: incrustar manifiesto C2PA en un MP3 de prueba y verificar con un validator oficial (checklist en el propio ADR). **No bloqueante para F2.0**: el paso C2PA del pipeline es fail-open con alerta (ver F2.0); esta validación cierra el ADR 0003 como aceptado pleno. — **S2026-12-28:** `smoke-test-025` (worship) con C2PA embebido; validator oficial reconoce el C2PA (self-signed, "No reconocido" esperado); watermark 0.9978.

### Entregables
- Contratos firmados (PDF escaneado **fuera del repo**, referenciados por hash en `legal/contracts/signatures/README.md`) — el directorio `signatures/` está vacío por diseño (S2026-12-21).
- Licencias en el repo. ✅
- ADRs 0002/0003 aceptados. ✅
- `SECURITY.md` y `COMPLIANCE.md` publicados. ✅

### Criterio de Aceptación
- [ ] Contrato de voz **firmado** y archivado.
- [ ] Anexos zh/hi con visto bueno de asesoría local.
- [x] ADR 0003 validado con sample real (fail-open confirmado; self-signed, "No reconocido" esperado — S2026-12-28).
- [x] Resto de documentos legales y de seguridad en repo.

---

## Fase 1: Repos & Arquitectura (Semanas 3-4)

### Objetivo
Configurar los 4 repos, ramas, permisos y estructura base — incluida la infraestructura de salud del shell.

### Tareas

#### 1.1 Repo Público (`ritmo-fuego-celestial-ai`)
- [x] Repo público creado y conectado. — S121: verificado `private: false` tras hacerlo público (estaba privado: Pages 422 y branch protection 403).
- [~] Rama `main` única con PR-only (branch protection). — S121: protección puesta por API (`required_status_checks: ["validate"]`, PR). **Matiz 2026-12-29:** API 403 en plan Free orgs; sin enforcement, merge manual es política del equipo (ver F0.3 y CONTINUITY).
- [x] Estructura de carpetas (`micros/`, `shared/`, `legal/`, `docs/`, `i18n/`).
- [x] `README.md` público.
- [x] CI de validación (`ci-global.yml`).
- [x] `index.json` del shell poblado con micros reales (F3). → S01 lo pobló con los 4 slots; F3 les puso contenido (worship S06, preaching S07, meditation S08)
- [x] `.gitignore` estricto (`node_modules/`, `__pycache__/`, `.env*`, `dist/`, `build/`, logs, coverage, temporales) + untrack de `node_modules/` — S2026-12-21 (el repo tenía `node_modules/` trackeado; `git ls-files node_modules` = 0 tras el fix).
- [x] Higiene documental: `docs/handoffs/` archivado (167 archivos movidos a `archive/{shell,original,esqueleto,sessions}/`) + `INDEX.md` — S2026-12-21.
- [x] Split `EXAMPLES-INDEX.md` / `EXAMPLES-CHANGELOG.md` + `docs/scripts/rebuild-examples-index.sh` (idempotente) — S2026-12-21.
- [x] `docs/legal/contracts/signatures/` documentado como vacío por diseño (`.gitkeep` + `README.md`) — S2026-12-21.
- [x] Decisión `micros/*` duplicado por vertical (no `_shared/`) documentada en `ARCHITECTURE.md` — S2026-12-21. Revisar si dos verticales convergen, se añade una quinta, o se introduce bundler.

#### 1.2 Content Store (Cloudflare R2)
- [x] Crear bucket R2. **Cerrado 2026-12-29 (S2026-12-29-07):** bucket `ritmo-fuego-content` (ENAM, cuenta `5fd0d212672ada3e6ee2aa06d5411fb6`), custom domain `content.ritmofuegocelestialai.com` conectado (registro R2 proxied, resuelve), DNS migrado a Cloudflare. Estructura `{micro}/health.json` creada (4 micros); la estructura de audio `{micro}/{categoría}/{álbum}/{idioma}/{track_id}/` se llenará en F2.1.
- [x] **Configurar CORS del bucket.** **Cerrado 2026-12-29:** `AllowedOrigins` con `https://ritmofuegocelestialai.com` y `https://www.ritmofuegocelestialai.com`; `AllowedMethods: [GET, HEAD]`; `AllowedHeaders: [*]`; `MaxAgeSeconds: 3600`. El shell hace fetch al custom domain sin errores CORS (verificado en navegador).
- [x] Configurar `health.json` por micro. **Cerrado 2026-12-29:** los 4 `health.json` subidos a R2 (`<micro>/health.json`) con `status: ok` y `last_check` real; `index.json` con los 4 micros en `active`; `scheduled-healthcheck.yml` ya pinge los 4 `health_url` (cron cada 45 min); shell verificado en navegador con los 4 micros vivos. **Deuda conocida:** `last_check` se actualiza a mano en cada deploy (MVP); que el pipeline o `maintenance.js` lo actualice automáticamente queda fuera de alcance F1.2.
- [ ] Configurar backup frío en Backblaze B2 y backup local cifrado.

#### 1.3 Repo de Pipeline (`ritmo-fuego-celestial-ai-pipeline`)
- [x] Repo privado creado (org QUANTUM-FLUX-GROUP-HOLDINGS-LLC) — verificado S111: `isPrivate: true`, rama `main`, clon local en `~/projects-repo/`.
- [ ] Rama `main` única PR-only (branch protection en Settings). **Matiz 2026-12-29:** repo privado en plan Free → branch protection no disponible (misma limitación que el público); merge manual es el camino operativo. Ver `CONTINUITY.md` (2026-12-29).
- [x] Estructura (`pipeline/` con `audio/`, `config/`, `shared/`, `tests/`; `.github/workflows/publish-watermark-test.yml`).
- [ ] Secrets (R2, PUBLIC_REPO_TOKEN) — la familia `R2_*` y las claves C2PA existen como secrets del repo; falta `PUBLIC_REPO_TOKEN`.
- [ ] `validate-pipeline.yml` + `package.json` con coverage 80% (el repo tiene `pytest.ini` y tests; falta el workflow de validación y el `package.json`).

#### 1.4 Repo Maestro Staging (`ritmo-fuego-celestial-ai-staging`)
- [x] Crear repo privado, solo mantenedor. — **S2026-12-27:** maestro staging creado (`ritmo-fuego-celestial-ai-staging`); `i18n-staging/` con 5 idiomas (`status: draft`).
- [ ] **Fuente canónica de textos legales** (VISION §6.7): todo texto aprobado se consolida aquí; el TMS es herramienta desechable.

#### 1.5 Repos Hijos Staging (`ritmo-fuego-celestial-ai-staging-{lang}`)
- [x] Crear 10 repos privados (5 Nivel 1 en F4; 5 Nivel 2 en F6). — **S2026-12-27:** 11 repos staging creados (maestro + 10 hijos); revisores pendientes de contratación.
- [ ] Acceso: mantenedor + revisor de ese idioma.

#### 1.6 Monitoreo Externo
- [x] Configurar monitor externo gratuito (UptimeRobot) sobre el shell y los 4 `health_url`. — **S2026-12-28:** 5 monitores HTTP(S), intervalo 5 min, alertas por email. Cloudflare Health Checks no disponible en plan Free.
- [x] Canal de notificación al mantenedor (email/Telegram). — Email activo (UptimeRobot, S2026-12-28); Telegram operativo (@RitmoFuego_Healthbot, alerta en `if: failure()` del `scheduled-healthcheck.yml`, S2026-12-30).
- [ ] Regla: el health check en cliente NO puede avisar de la caída del propio shell.

#### 1.7 GitHub Actions
- [~] `sync-to-master.yml` (hijo → maestro). — **S2026-12-27/02:** creado y endurecido con `exit 1`; regla 6 (signed_at vs último commit) implementada con normalización de prefijo; smoke test feliz pendiente.
- [~] `sync-to-public.yml` (maestro → público). — **S2026-12-27/02:** creado y endurecido con `exit 1`; regla 6 implementada; smoke test feliz pendiente.
- [x] `scheduled-healthcheck.yml` (cron cada 45 min, separado del CI).
- [ ] Tokens de menor privilegio.

**Workflows existentes (estado a 2026-12-21):**

| Workflow | Propósito | Estado |
|---|---|---|
| `ci-global.yml` | Validación global (20+ steps: JSON, timeline, smokes, eslint, stylelint, depcruise, CSP, JSON-LD, sitemap, contratos) — **concurrency** (S2026-12-24; cancela ráfagas de pushes) | ✅ activo |
| `scheduled-healthcheck.yml` | Cron cada 45 min (ping `health_url` de micros `active`) | ✅ activo (4 URLs activas desde F1.2, 2026-12-29) |
| `security.yml` | Secret scanning + dependency checks — **concurrency** (S2026-12-24) | ✅ activo (TODO F0.3: Scorecard, Dependabot) |
| `validate-examples-index.yml` | Idempotencia `EXAMPLES-INDEX.md` ↔ `docs/examples/` | ✅ activo — S2026-12-21 |
| `validate-legal-i18n.yml` | JSON i18n global + `_meta.source` | ✅ activo |
| `validate-manifests.yml` | Formato de manifiestos de micros | ✅ activo |
| `validate-timeline.yml` | Timelines de `docs/examples/**` (susceptibles) | ✅ activo |

> **Nota S2026-12-24 (pipeline):** `publish-watermark-test.yml` pasa a cron semanal (domingos 03:17 UTC; antes diario) y canary 180s en push (antes 2400s completo en cada push que toca audio). El benchmark completo (2400s) se conserva en schedule/dispatch. `validate-docs` con concurrency (cancela runs encolados de docs). Detalle en `SESSION-2026-12-24-pipeline.md` (repo pipeline).

### Criterio de Aceptación
- [ ] Los 4 repos existen y están configurados con PR-only.
- [ ] Los permisos granulares funcionan (revisor solo ve su idioma).
- [ ] Un `fetch()` desde el shell al `health.json` en R2 resuelve sin error CORS.
- [ ] El monitor externo detecta una caída simulada del shell y notifica.

---

## Fase 2: Pipeline MVP (Semanas 5-8)

### Objetivo
Construir el pipeline de generación para los 3 tipos de contenido (worship, preaching, meditation) — study en §6.5 — con watermark forense integrado (ADR 0002) y C2PA (ADR 0003).

### Tareas

#### 2.0 Pasos comunes (watermark + resumibilidad + benchmark)
- [x] `pipeline/audio/watermark.py` (AudioSeal; contrato stdin/stdout del ADR 0002) — repo pipeline.
- [x] `actions/setup-python` + cache de pip (torch) en el workflow activo (`publish-watermark-test.yml`).
- [x] Test positivo: audio corto marcado → `detect_confidence` ≥ 0.90 (`test_audioseal_real.py`).
- [x] Test negativo: audio sin marcar → exit ≠ 0 (mismo test, negativo).
- [x] Derivar `preview-30s` e `instrumental` del master YA marcado (`pipeline/audio/derive.py` + `test_derive_audioseal_real.py`).
- [x] **Estado por track en SQLite** (`track_state`): `pipeline/shared/track-state.js`; reintento continúa desde el último track completado; idempotencia.
- [x] **Benchmark de peor caso (bloqueante para F2):** `pipeline/tests/audio/test_benchmark_40min.py` en el workflow activo (`BENCH_SECONDS`, canary 180 / full 2400). **S2026-12-24:** canary 180s en push, 2400s en schedule/dispatch (el benchmark completo se conserva en la ventana semanal).
- [x] Paso C2PA opcional (fail-open con alerta; ADR 0003) — `pipeline/audio/c2pa.py`; `embedded` real registrado (sesión 2026-12-05). La validación con validator oficial sigue en F0.4.

#### 2.1 Pipeline de Worship (`pipeline/worship/`)
- [x] `generate.js` (orquestador; **invoca watermark.py como subproceso, fail-closed**). — **S2026-12-29:** existe (`pipeline/worship/generate.js`); tests 29/29, coverage 98% líneas. **Smoke test real 2026-12-28:** `smoke-test-012` pasó (8/8 uploaded, watermark 0.9947).
- [x] `generate-audio.js` (TTS → WAV → **watermark** → MP3). — **S2026-12-29:** existe.
- [x] `generate-video.js` (Remotion/FFmpeg). — **S2026-12-29:** existe.
- [x] `generate-image.js` (portadas + fondos). — **S2026-12-29:** existe (solo worship).
- [x] `generate-lyrics.js` (letras + timestamps). — **S2026-12-29:** existe.
- [x] `publish-worship.yml` (workflow, timeout 60 min, resumible). — **S2026-12-29:** existe.

#### 2.2 Pipeline de Preaching (`pipeline/preaching/`)
- [x] `generate.js` (orquestador; fail-closed). — **S2026-12-29:** existe (`pipeline/preaching/generate.js`).
- [x] `generate-audio.js` (TTS tono docente → WAV → **watermark** → MP3). — **S2026-12-29:** existe.
- [x] `generate-transcript.js` (transcripción + capítulos). — **S2026-12-29:** existe.
- [x] `generate-image.js` (portadas + fondos). — **S2026-12-31:** implementado en `pipeline/worship/generate-image.js` (compartido, paleta por `spec.micro`; preaching/meditation ya lo invocan desde sus orquestadores). Tests de paleta añadidos en el repo pipeline.
- [x] `publish-preaching.yml` (timeout 90 min; benchmark 40 min en §2.0). — **S2026-12-29:** existe.

#### 2.3 Pipeline de Meditation (`pipeline/meditation/`)
- [x] `generate.js` (orquestador; fail-closed). — **S2026-12-29:** existe (`pipeline/meditation/generate.js`).
- [x] `generate-audio.js` (TTS susurro + silencios + fade → WAV → **watermark** → MP3). — **S2026-12-29:** existe.
- [x] `generate-timeline.js` (timeline de instrucciones; valida contra `timeline.schema.json`). — **S2026-12-29:** existe.
- [x] `generate-image.js` (fondos + portadas). — **S2026-12-31:** mismo generador compartido que preaching (paleta meditation); invocado desde `meditation/generate.js`.
- [x] `publish-meditation.yml` (timeout 30 min, resumible). — **S2026-12-29:** existe.

#### 2.4 Lógica Compartida (`pipeline/shared/`)
- [x] `compute-hashes.js` (hashes separados: audio, video, image). **S2026-12-25:** implementado en `pipeline/shared/compute-hashes.js` + 2 tests (PR #41).
- [x] `pipeline/shared/r2_upload.py` (subida a Cloudflare R2; fail-open con alerta — el nombre JS previsto se realizó en Python, repo pipeline). **Nota de arquitectura:** el pipeline es mixto JS + Python — orquestación/generación en JS (`generate*.js`), watermark (AudioSeal/torch) y R2 upload (boto3) en Python; contrato stdin/stdout entre ambos. Pendiente: ADR que lo formalice.
- [x] `generate-metadata.js` (metadata.json con version + hashes + watermark_id + changelog; valida contra `metadata.schema.json`). **S2026-12-25:** implementado en `pipeline/shared/generate-metadata.js` (esquema Camino A: micro, album_id, language, version, generated_at, tracks, errors, complete, changelog) + 1 test (PR #41).
- [x] `validate-text.js` (límite 10,000 caracteres). **S2026-12-25:** implementado en `pipeline/shared/validate-text.js` + 3 tests; integrado en `worship/generate-audio.js` (cubre las 3 verticales por delegación) (PR #42).
- [x] `trim-changelog.js` (recorte de changelog a las últimas 10 entradas; historial en git). **S2026-12-25:** implementado en `pipeline/shared/trim-changelog.js` + 2 tests; integrado vía `buildMetadata` (PR #41).

#### 2.5 Tests con Mocks
- [x] Mock de R2 (`@aws-sdk/client-s3`) — **S2026-12-25:** `pipeline/shared/mock-r2.js` + 4 tests (PR #44).
- [~] Mock de GitHub API (`@octokit/rest`). **No aplica:** el pipeline no llama a GitHub API (verificado con grep). Se omite hasta que haya uso real.
- [x] Mock de TTS (metadata variable según input). **S2026-12-25:** `tts-adapter.js` mock existente + 6 tests (PR #44).
- [x] Mock de Remotion/FFmpeg. **S2026-12-25:** `pipeline/shared/mock-ffmpeg.js` + 3 tests (PR #44).
- [x] Mock del paso watermark (tests Node rápidos; AudioSeal real solo en publish + CI nocturno). **S2026-12-25:** `pipeline/shared/mock-watermark.js` + 3 tests (PR #44).
- [x] Coverage global 80%. **S2026-12-25:** coverage 100% líneas / 97.83% branches / 100% funciones (PR #45).

#### 2.6 Validación de Pipeline
- [x] `validate-pipeline.yml` (lint, tests, build). **S2026-12-25:** workflow con JS coverage + Python pytest (PR #45).
- [x] `package.json` con `coverageThreshold.global` (80%). **S2026-12-25:** script `test:coverage` con threshold 80% líneas/branches/funciones (PR #45).

### Criterio de Aceptación
- [x] El pipeline genera contenido para los 3 tipos y **ningún audio se publica sin watermark verificado**. — **Smoke test real 2026-12-28:** worship (0.9947), preaching (0.9752), meditation (0.9913); 8/8 uploaded en R2.
- [ ] Los tests corren sin secrets en CI; coverage ≥ 80%.
- [ ] Un workflow interrumpido a mitad de álbum se reintenta y completa solo los tracks faltantes (track_state).
- [ ] `watermark_id` presente en el 100% de los metadata.json generados (validado en CI).
- [ ] **Benchmark de peor caso aprobado** (40-min preaching dentro de timeout).

---

## Fase 3: Micros MVP (Semanas 9-12)

### Objetivo
Construir los 4 micros funcionales con su interfaz y health check interno, y el shell con degradación elegante.

### Tareas

#### 3.1 Micro `ritmo-worship`
- [x] Estructura viva (Serie S06): `config.json`, `index.html`, `styles.css`, `script.js` (player, filtros, favoritos), `engine.js`, `maintenance.js`, `router.js`, `i18n/` (es/en; 30 idiomas = meta F4), `data/index.json`, `metadata.json`, `LICENSE-CONTENT.md`, `README.md`. `generator/` vive en el pipeline (S14).

#### 3.2 Micro `ritmo-preaching`
- [x] Ídem estructura (Serie S07): player + transcripción + capítulos; `transcript-engine.js`. Frontera y smokes 11/11.

#### 3.3 Micro `ritmo-meditation`
- [x] Ídem estructura (Serie S08): player + timer + loop + modo enfoque. Smokes 12/12. (El `timeline-engine.js` que citaba esta casilla no existe en disco: la timeline la construye el pipeline en F2.3 y el micro la consume por fetch.)

#### 3.3b Micro `ritmo-study`
- [x] Estructura viva (S107, ADR 0004): `index.html`, `styles.css`, `script.js`, `engine.js`, `maintenance.js`, `router.js`, `i18n/` es/en, `data/index.json` (23 estudios), `metadata.json`, `health.json`, `LICENSE-CONTENT.md`, `README.md`; progreso por parte (`RFC_STUDY_PROGRESS`); router `#/`, `#/series/:series_id`, `#/audience/:audience`; smoke 13/13.

#### 3.4 Shell Global
- [x] `index.json` global con 4 micros (worship, preaching, meditation, study) en `built` — el ping decide la vida (S08/S107).
- [x] `engine.js` global (ping paralelo, timeout 5 s) — smoke-shell 7/7 (S110: un 200 con `status: built` no cuenta como vida).
- [x] `maintenance.js` global (health check periódico 45 s).
- [x] Degradación elegante (ocultar micros caídos; mensaje traducido si caen todos).
- [x] Verificación de aislamiento: `validate-micro.sh` + stubs de fetch de los smokes (prohibido ../ y /).
- [x] Aislamiento empírico §2.6.4 verificado: micro copiado fuera del repo vive por HTTP (S06, re-hecho S107 para study); el shell no toca `micros/` (smoke-shell).

#### 3.4b Interfaz (frontend) — no hay fase aparte
La interfaz es el `index.html` + `styles.css` + `script.js` de cada micro (sin framework, sin build) y el shell de la raíz. Tareas explícitas que faltaban por poner:
- [x] Interfaz viva de los 4 micros: player, router por hash, i18n es/en, favoritos, export (S06–S08, S107).
- [x] Shell: lista de micros, toggle de idioma, degradación elegante, `ai-badge` (S01/S05).
- [x] Tokens de color finales (hex de marca) — S112: 5 paletas propias (shell cobre, worship fuego, preaching oro, meditation hielo, study índigo), `on-accent` AA, tabla en `docs/BRAND.md` §3.
- [x] Identidad visual propia de `ritmo-study` — S112: tinta fría + índigo/violeta apagado (ADR 0004), tokens y cabecera en su `styles.css`.
- [x] `docs/brand-assets/` — S112: `logo.svg`, `favicon.svg`, `badge-ai.svg` (vectorial); S114: `og-image.png` (1200×630, generada con Chrome headless desde HTML — 51.754 bytes).
- [x] Accesibilidad revisada en los 5 espacios (shell + 4 micros): foco/teclado, contraste, `aria-live`, `prefers-reduced-motion` — S112: `:focus-visible` en los 5, contraste AA verificado, `prefers-reduced-motion` en los 5, `aria-live` en las 5 vistas. S113: `lang` dinámico real en `<html>` (shell y 4 micros, al cambiar idioma), chip de timer con `color` propio en meditation (negro heredado = 1.1:1 → fg 15.7:1), Lighthouse accessibility 100/100 en los 5.
- [x] Responsive/móvil verificado (layout a 320–768 px) sin scroll horizontal — S113: medido en Chrome headless a 320/375/412/768 px en los 5 `index.html`: `scrollWidth == innerWidth` en todos. Antes: el header del shell a 320 px desbordaba a 373 px (ahora `flex-wrap` + `margin-left:auto`); micros con `flex-wrap` en cabecera y `min-height` en la nav.
- [x] Rendimiento y calidad: Lighthouse ≥ 90 en `index.html` de shell y micros (sin webfonts externas, sin build) — S113 (Lighthouse 12.8.2, Chrome headless): performance shell 100 · worship 100 · preaching 99 · meditation 100 · study 100; accessibility 100/100 en los 5. CLS 0.58/0.37 (preaching/meditation) → ≤ 0.07 tras reservar la fila de chips en la nav.
- [x] Estados vacíos y de error por micro (catálogo vacío, fetch fallido, i18n ausente) con mensaje traducido

**Piezas de frontend SEO/seguridad (S118–S124), todas en disco y validadas por CI:**
- [x] `en/index.html` del shell (S118) + `index-en.html` por micro (S119), `hreflang` recíproco en los 9 pares.
- [x] `404.html` propio en la raíz (`noindex`, fuera del sitemap) — S122.
- [x] `sitemap.xml` (10 URLs con `xhtml:link` alternates) + `robots.txt` — S120; juez `validate-sitemap.py`.
- [x] JSON-LD schema.org en las 10 páginas (`WebSite`/`CollectionPage`) — S123; juez `validate-jsonld.py`.
- [x] CSP en `<meta http-equiv>` en las 11 páginas (lista cerrada + sha256 inline) — S124; juez `validate-csp.py`.

> **Arquitectura del frontend — independencia por micro:** el frontend vive **inline** en cada micro (`micros/{micro}/index.html`, `index-en.html`, `styles.css`, `script.js`, `engine.js`, `router.js`, `i18n/`, `data/`, `config.json`, `metadata.json`, `health.json`, `LICENSE-CONTENT.md`, `README.md`) y en la raíz del shell (`index.html`, `en/index.html`, `styles.css`, `script.js`, `engine.js`). **No hay `web/` ni `app/`** — agrupar los micros bajo una carpeta común rompería el aislamiento (código compartido, CSS común, bundler que mezcle): está prohibido por `validate-micro.sh` + ESLint `no-restricted-imports` bidireccional + `depcruise`. Es JAMstack sin build ni framework (`package.json` sin `dependencies`), servido por GitHub Pages. Cada micro se puede copiar fuera del repo y vive por HTTP (verificado S06/S107); el shell oculta micros caídos y sobrevive a `micros/` vacía. El **backend** (pipeline: watermark, R2, track-state, tests) vive en el repo separado `ritmo-fuego-celestial-ai-pipeline` (F1.3), no aquí. **No hay app móvil/PWA** — si se quiere, es decisión nueva (no contemplada en F0–F6). — S113: `ui.empty_catalog` es/en en los 4 micros (catálogo vacío → párrafo `empty` traducido, no rejilla en blanco); `engine.t(key, fallback)` para que un boot sin diccionario muestre texto por defecto y no la llave cruda; worship deja de hardcodear el error en español. Smoke TEST nuevo por micro (11/11 · 12/12 · 13/13 · 14/14).

**Previsualización local del frontend (sin build):** `python3 -m http.server 8000` desde la raíz del repo y abrir `http://localhost:8000/` (shell) o `http://localhost:8000/micros/{micro}/index.html`. Los micros renderizan su interfaz (cargan su `data/index.json` local). El shell muestra "Los micros están en mantenimiento" en local porque `index.json` apunta `health_url` a `https://content.ritmofuegocelestialai.com/<micro>/health.json` (R2, producción) y `engine.js` solo cuenta como vivo `status: ok|degraded` — un `health.json` en `built` no cuenta como vida (S110). Es el comportamiento esperado hasta F1.2/F2.1 (bucket R2 + deploy + health real); no es un bug del frontend.

#### 3.5 Tooling de Enforcement
- [x] ESLint `no-restricted-imports` (bidireccional). → `shared/tooling/eslint.config.mjs` — **en CI desde S109** (0 errores).
- [x] Stylelint (@import externo, variables CSS globales). → `shared/tooling/.stylelintrc.json` — **en CI desde S109**: vars con prefijo por espacio (`--rfc-shl-*`, `--rfc-wsh-*`, `--rfc-pre-*`, `--rfc-med-*`, `--rfc-stu-*`), 5 CSS normalizados; 0 errores.
- [x] Dependency Cruiser (acoplamiento entre espacios). → `shared/tooling/dependency-cruiser.cjs` — **en CI desde S109** (node_modules excluido; core de Node permitido en tooling; 0 violaciones).
- [x] `validate-micro.sh`. → `shared/tooling/`
- [x] Los tres linters integrados a `ci-global.yml` (S109) con `npm ci` sobre `package.json` raíz (solo devDeps de lint) y `package-lock.json` commiteado — cierra el TODO(F1/F3) de S108.
- [x] `validate-micro.sh` integrado a `ci-global.yml` (S06).
- [x] `validate-sitemap.py` integrado a `ci-global.yml` (S120): sitemap.xml ↔ hreflang de las 10 páginas, exit real.
- [x] `validate-examples-index.yml` (workflow aparte, patrón `validate-*.yml`): idempotencia `EXAMPLES-INDEX.md` ↔ `docs/examples/` — S2026-12-21. Se dispara solo cuando cambian `docs/examples/**`, `EXAMPLES-INDEX.md` o `docs/scripts/rebuild-examples-index.sh`.
- [x] Decisión `micros/*` duplicado por vertical (no `_shared/`): documentada en `ARCHITECTURE.md` — S2026-12-21. Criterios de revisión: dos verticales convergen, se añade una quinta, o se introduce bundler.

### Criterio de Aceptación
- [x] Cada micro se extrae y funciona solo, con y sin shell (verificado con `validate-micro.sh` y aislamiento empírico).
- [x] El shell oculta micros caídos y sobrevive a `micros/` vacía (smoke-shell TEST 1-4).
- [x] El CI falla si cualquier dirección shell↔micro importa código en vez de fetch JSON (validate-micro en ci-global).
- [ ] Health check funciona en las tres capas (cliente + cron + monitor externo).

---

## Fase 4: Traducción MVP (Semanas 13-16)

### Objetivo
Configurar el sistema de traducción para 5 idiomas core, con revisión lingüística **y teológica** (doble firma).

### Tareas

#### 4.1 TMS (Locize)
- [~] Configurar Locize (verificar pricing real contra el presupuesto antes de comprometer el flujo). — **S2026-12-28:** decisión: **no usar Locize por ahora** (Git + PR; ver `docs/TRANSLATION.md`).
- [ ] Integrar con `shared/i18n-global/`. — **No aplica** (sin Locize).
- [ ] CDN de Locize para actualizaciones sin redeploy. — **No aplica** (sin Locize).
- [x] Regla de canonicidad: maestro staging es la fuente; export obligatorio tras cada aprobación. — **S2026-12-28:** canonicidad en Git (maestro staging); sin TMS.

#### 4.2 Textos Legales Globales
- [x] `shared/i18n-global/es.json` (fuente).
- [x] Traducir a 5 idiomas core (es, en, pt, zh, hi). **S2026-12-27:** i18n-global pt/zh/hi creados (PR #90); jueces validate-sitemap/jsonld/csp actualizados y pasando (25 páginas, 25 URLs).
- [ ] Revisión humana contratada (Nivel 1).
- [ ] Metadata `_meta` con `contract_ref` + `anexo_ref`.

#### 4.3 Textos de UI por Micro
- [x] `micros/{micro}/i18n/es.json` y `en.json` en los 4 micros (8 archivos, S06–S08/S107).
- [x] Traducir a 5 idiomas core (hoy es/en; 30 idiomas = meta F4/F6). **S2026-12-27:** i18n pt/zh/hi en 4 micros (12 archivos) + páginas estáticas index-{pt,zh,hi}.html (12 archivos); hreflang completo en 25 páginas; sitemap 25 URLs (PR #90).

#### 4.4 Revisión Doctrinal por Idioma
- [x] Checklists por vertical. → `legal/checklists/{preaching,meditation,worship,study}-v1.md`
- [ ] Asignar revisor doctrinal Nivel 1 por idioma (segundo checkpoint si el lingüista no tiene perfil teológico).
- [ ] Criterio: lingüística aprueba el idioma; doctrinal aprueba el contenido. **Ambas firmas para publicar.**
- [ ] Registrar en `_meta.doctrinal_review` (reviewer, fecha, alcance, checklist_ref).

#### 4.5 Staging Privado
- [x] 5 repos hijos Nivel 1; permisos granulares; sync hijo → maestro → público. — **S2026-12-27:** 11 repos staging creados; `i18n-staging/` con `status: draft`.
- [x] `i18n-staging/` con `status: "draft"` en maestro. — **S2026-12-27:** 5 archivos (es, en, pt, zh, hi).

#### 4.6 Flujo de Traducción
- [ ] Mantenedor edita `es.json` → TMS detecta → traduce IA → revisor firma (PR) → consolidación en maestro → sync a público → micros cargan JSON.

### Criterio de Aceptación
- [ ] Los 5 idiomas core tienen textos legales con **doble firma registrada** (lingüística + doctrinal).
- [ ] Staging funciona (revisor solo ve su idioma).
- [ ] Sync hijo → maestro → público operativo; el maestro contiene todo lo aprobado.

---

## Fase 5: Lanzamiento MVP (Semanas 17-20)

### Objetivo
Lanzar el MVP con 5 idiomas x 5 géneros-piloto x 4 verticales (study llega en §6.5).

### Tareas

#### 5.1 Contenido MVP
- [ ] 5 géneros piloto (Trap, Gospel, Bachata, Meditación, Preaching).
- [ ] 5 idiomas core.
- [ ] 50 tracks worship x 5 idiomas = 250 audios.
- [ ] 10 preachings x 5 idiomas = 50 audios.
- [ ] 10 meditaciones x 5 idiomas = 50 audios.
- [ ] **Total: ~350 audios (todos con watermark verificado).**

#### 5.2 Pipeline de Publicación
- [ ] Publicar en R2 con `metadata.json` (hashes + watermark_id).
- [ ] Commit de metadata al repo público; CI verde.
- [ ] **Auditoría de muestra:** watermark en 10 audios aleatorios (confianza ≥ 0.90) antes del anuncio.
- [ ] 🆕 **Analítica privacy-first** (Plausible/PostHog self-hosted) instrumentada desde el día 1 — sin ella, la métrica "1,000 usuarios" es invisible. **Pendiente: ADR que decida proveedor** (Plausible vs PostHog) antes de F5.2.

#### 5.3 Micros Funcionales
- [ ] `ritmo-worship` con 5 géneros x 5 idiomas.
- [ ] `ritmo-preaching` con 5 idiomas.
- [ ] `ritmo-meditation` con 5 idiomas.
- [ ] Shell con health check y degradación elegante.
- **`ritmo-study` se despliega en F6.5** (no en F5): el micro está construido desde S107 (F3.3b) y tiene `health.json`, pero su audio bíblico requiere traducciones PD de la tabla ADR 0004 §4 y el pipeline de study (F6.5) — por eso el MVP cuenta 3 micros desplegados (worship, preaching, meditation) y 4 construidos. La tabla de Métricas de Éxito refleja "Micros: 3" en MVP y "Micros: 4" en Escala.

#### 5.4 Promoción
- [ ] Video manifiesto de 60 s (voz original + subtítulos en 5 idiomas).
- [ ] Página "Cómo funciona" con diagrama del pipeline.
- [ ] Badge "AI" visible en cada track.
- [ ] Página de donaciones (Ko-fi o Buy Me a Coffee).
- [x] `docs/brand-assets/` (logo, favicon, og-images, badge AI) — S114: los 4 assets existen (`logo.svg`, `favicon.svg`, `badge-ai.svg`, `og-image.png`); citado por BRAND.md 1.2.0.

#### 5.5 Lanzamiento
- [ ] Repo público anunciado.
- [ ] Monitoreo de las 3 capas.
- [ ] Recoger feedback.

### Criterio de Aceptación
- [ ] MVP público y funcional; auditoría de watermark 10/10.
- [ ] Health check en 3 capas verde.
- [ ] Analítica activa midiendo usuarios.
- [ ] Donaciones activas.

---

## Fase 6: Escala (Mes 6+)

### Objetivo
Escalar a 30 idiomas x 52 géneros, con 90% coverage y servidor propio si es necesario.

### Tareas

#### 6.1 Expansión de Idiomas
- [ ] 5 idiomas Nivel 2 (ar, fr, ru, ja, de) con revisores voluntarios + doble firma + `maintainer_approval`.
- [ ] 20 idiomas Nivel 3 (IA only, muestreo doctrinal **≥ 5% de tracks por idioma/semestre** — criterio numérico, no decorativo).
- [ ] Repos hijos staging para los 25 nuevos idiomas.

#### 6.2 Expansión de Géneros
- [ ] 47 géneros restantes de worship.
- [ ] Catálogo total canónico: **~18,600 audios** (VISION §4.2 — toda otra cifra es drift).
- [ ] Manifests con trim-changelog activo.

#### 6.3 Pipeline Escalado
- [ ] Coverage 90%.
- [ ] Migrar a servidor propio al superar el **80% de la cuota mensual** de Actions (o GPU para watermarking a escala; el contrato stdin/stdout de watermark.py no cambia). **S2026-12-24:** el recorte de CI (cron semanal, canary 180s, concurrency x4, paths-ignore Trivy) aleja el umbral — enero proyectado < 2.000 brutos.
- [ ] Procesamiento paralelo.

#### 6.4 Monitoreo y Mejora
- [ ] Health check de 3 capas.
- [ ] Auditoría trimestral de watermark (muestra aleatoria, ≥ 0.90).
- [ ] Mejoras de calidad; nuevos géneros según demanda.

#### 6.5 Vertical Study (`ritmo-study`)

- [x] Micro `ritmo-study` construido (S107): series con progreso por parte + 23 estudios del disco; biblioteca de audio bíblico navegable pendiente de entradas (no se inventan).
- [ ] Pipeline de study (`pipeline/study/`): series expositivas multi-parte conforme a PROMPT-STUDY-MASTER; workflow resumible.
- [ ] Audio bíblico: SOLO traducciones PD de la tabla ADR 0004 §4 (regla dura — fuera de tabla, no-generación).
- [ ] Benchmark propio de peor caso para lectura continua de capítulos largos (sumar al de preaching 40-min).
- [ ] Entrada por libros clave (Génesis, Salmos, Mateo, Juan, Romanos) por idioma, no por portada completa (ADR 0004).

### Criterio de Aceptación
- [ ] 30 idiomas activos; 52 géneros activos; coverage ≥ 90%.
- [ ] Muestreo doctrinal Nivel 3 ≥ 5% documentado.
- [ ] Auditoría trimestral de watermark ≥ 0.90.
- [ ] Pipeline escala sin cuellos de botella (o migración ejecutada al 80% de cuota).
- [ ] `ritmo-study` desplegado con audio bíblico PD (tabla ADR 0004 §4) y benchmark de lectura continua.

---

## Hitos Clave

| Hito | Fecha estimada | Criterio |
|------|----------------|----------|
| **H1: Legal blindado** | Semana 2 | Contrato de voz firmado + 5 anexos + ADR 0002/0003 validados |
| **H2: Repos configurados** | Semana 4 | 4 repos + PR-only + CORS R2 + monitor externo |
| **H3: Pipeline funcional** | Semana 8 | 3 workflows resumibles + watermark fail-closed + benchmark 40-min + coverage 80% |
| **H4: Micros funcionales** | Semana 12 | 4 micros + interfaz viva + shell aislado + degradación (health 3 capas end-to-end: canal Telegram operativo; verificación pendiente) |
| **H5: Traducción MVP** | Semana 16 | 5 idiomas + doble firma + staging privado |
| **H6: Lanzamiento MVP** | Semana 20 | ~350 audios + auditoría 10/10 + analítica activa |
| **H7: Escala completa** | Mes 6+ | 30 x 52 + ~18,600 audios + coverage 90% + muestreo ≥ 5% |

---

## Riesgos y Mitigaciones

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| **Demanda legal por voz** | Baja | Alto | Contrato de cesión firmado + watermarking AudioSeal + fail-closed (ADR 0002) |
| **Demanda legal por contenido AI** | Media | Alto | Transparencia AI + licencia CC BY-NC-ND + C2PA (ADR 0003) |
| **Error doctrinal por traducción IA** | Media | Alto | Checkpoint teológico por idioma con doble firma (F4.4) |
| **Colapso del repo por binarios** | Alta (sin separación) | Alto | Content store externo + manifiestos fragmentados + trim-changelog + .gitignore estricto |
| **Mezcla de código entre micros o con el shell** | Alta (sin enforcement) | Alto | ESLint + Stylelint + depcruise + CI bidireccional |
| **Filtración de borradores** | Media | Medio | Staging privado + permisos granulares + confidencialidad contractual |
| **Costos de TTS descontrolados** | Media | Medio | Límite 10,000 caracteres + mocks en CI. **S2026-12-25:** MeloTTS deprecated (2026-11-20); Google Cloud TTS (1M chars/mes gratis) recomendada; Deepgram Aura-2-es ($0.03/1k chars) alternativa de pago; Azure F0 restringido comercialmente |
| **Timeout de workflow con predicaciones largas** | Media | Alto | Benchmark de peor caso en F2.0 antes de comprometer timeouts |
| **Cuello de botella en GitHub Actions** | Media (al escalar) | Medio | Migración al 80% de cuota mensual + resumibilidad D1 |
| **Locize sube precios o desaparece** | Media | Alto | Repo maestro staging como fuente canónica |
| **CORS mal configurado en R2** | Alta (si se olvida) | Alto | Tarea explícita F1.2 + test de aceptación con fetch real |
| **El shell cae y nadie se entera** | Media | Medio | Monitor externo (tercera capa) con notificación |
| **Rechazo del público cristiano** | Media | Alto | Voz humana original + transparencia + revisión doctrinal por idioma |

---

## Métricas de Éxito

| Métrica | MVP (Semana 20) | Escala (Mes 6+) |
|---------|-----------------|-----------------|
| **Idiomas** | 5 | 30 |
| **Géneros** | 5 | 52 |
| **Audios** | ~350 | **~18,600 (cifra canónica)** |
| **Audios con watermark verificado** | 100% | 100% (auditoría trimestral) |
| **Micros** | 3 | 4 (`ritmo-study`, §6.5) |
| **Coverage** | 80% | 90% |
| **Health check** | 3 capas | 3 capas + servidor/GPU si migró |
| **Doble firma registrada** | 5/5 idiomas N1 | 10/10 N1-N2; N3 muestreo ≥ 5% |
| **Donaciones** | Activas | Sostenibles |
| **Usuarios (analítica privacy-first)** | 1,000 | 50,000+ |

---

## Presupuesto Estimado (MVP)

| Concepto | Costo estimado | Notas |
|----------|----------------|-------|
| **Cloudflare R2** | ~$5/mes | Storage + egress gratis |
| **Backblaze B2 (backup)** | ~$3/mes | Backup frío |
| **Locize** | $0 | **No aplica** — decisión 2026-12-28: Git + PR (ver `docs/TRANSLATION.md`) |
| **GitHub Actions** | $0 (free tier) | Cache pip para torch; benchmark F2.0 antes de asumir cuota |
| **Monitor externo** | $0 | UptimeRobot free tier |
| **Analítica privacy-first** | $0 | Plausible self-hosted o PostHog free tier |
| **Dominio** | ~$15/año | ritmofuegocelestialai.com |
| **Revisores lingüísticos (N1)** | ~$500-1,000 | 5 idiomas x ~10,000 palabras |
| **Revisión doctrinal** | ~$300-600 | Segundo checkpoint si el lingüista no tiene perfil teológico |
| **Asesoría legal por jurisdicción** | ~$500-1,500 | Anexos zh/hi + registro de marca + revisión del contrato de voz |
| **Total MVP** | ~$1,350-3,200 | Primeros 6 meses |

---

## Presupuesto Estimado (Escala)

| Concepto | Costo estimado | Notas |
|----------|----------------|-------|
| **Cloudflare R2** | ~$50/mes | 150 GB storage |
| **Backblaze B2** | ~$10/mes | Backup frío |
| **Locize** | $0 | **No aplica** — decisión 2026-12-28: Git + PR |
| **Servidor propio (VPS)** | ~$100/mes | Al superar 80% de cuota Actions o GPU para watermarking |
| **Revisores** | ~$2,000/año | N1 + N2 |
| **Total Escala** | ~$3,000-4,000/año | A partir del mes 6 |

---

## Próximos Pasos Inmediatos

1. **Ahora:** firmar VOICE-CESSION-CONTRACT (bloqueante) + asesoría legal zh/hi + validar ADR 0003 con sample real.
2. **F1 (sem. 3):** crear repo pipeline + bucket R2 con CORS + monitor externo.
3. **F2 (sem. 5):** empezar pipeline de worship con `watermark.py` desde el día uno + benchmark 40-min.

---
**Versión:** 1.24.0
**Última actualización:** 2026-12-30
**Cambios vs 1.23.0 (S2026-12-30):** revisión de coherencia con el estado real del repo (HEAD `fa979c8`): Resumen Ejecutivo F1/F2/F3 actualizado (R2/staging/monitor ya vivos; generadores audio/lyrics/transcript/timeline vivos, faltan images preaching/meditation + smoke feliz; audio real y deploy ya cerrados); F0.4 criterio ADR 0003 marcado `[x]` (self-signed, S2026-12-28); F1.1 branch protection con matiz Free orgs (coherente con F0.3/F1.3); F1.6 canal de notificación `[~]` (email activo, Telegram pendiente); presupuesto MVP y Escala sin Locize (no aplica, decisión 2026-12-28); H4 matizado (health 3 capas end-to-end pendiente). Higiene documental: `docs/history/` creado (`1dd47cf`), rangos archive en INDEX cuadrados (S111 ausente; sessions 2026-11-24-02 → 2026-12-29), cierre formal #10 gitleaks (`9f13b32`), acta SESSION-2026-12-30-13 (`fa979c8`). VISION v1.3.1 sin cambios.
**Cambios vs 1.20.0 (S2026-12-28):** revisión 2026-12-28 con insumos de la sesión de recorte de Actions 2026-12-24 (SESSION-2026-12-24-pipeline.md + SESSION-2026-12-24.md): F1.7 (tabla de workflows) — nota de concurrency en `ci-global`/`security` (24-dic) y `publish-watermark-test` con cron semanal (domingos 03:17 UTC) + canary 180s en push; F2.0 (benchmark) — matiz: benchmark completo 2400s en schedule/dispatch, canary 180s en push; F6.3 (migración al 80% de cuota) — nota: el recorte del 24-dic aleja el umbral (enero proyectado < 2.000 brutos). Decisión cerrada 24-dic: NO unificar concurrency push+PR en `ci-global` (`validate` es check obligatorio; unificar deja `validate` en `cancelled` y bloquea el merge). VISION v1.3.1 sin cambios sustantivos en el cuerpo (§8.4 vigente).
**Cambios vs 1.21.0 (S2026-12-29):** revisión con insumos de las sesiones 2026-12-29-02 → -05: F0.3 (branch protection: matiz de plan Free orgs — no disponible, merge manual es política del equipo, documentado en CONTINUITY); F1.3 (misma limitación en el pipeline privado); F1.2 (runbook completo: checklist §0 + pasos 1–7 + verificación + rollback, bloqueado sin mantenedor); F2.1 (nota: generadores pendientes, dependen de F1.2 para publicar audio). VISION v1.3.1 sin cambios.
**Cambios vs 1.22.0 (S2026-12-29-07):** cierre de F1.2 — bucket R2 `ritmo-fuego-content` (ENAM), custom domain `content.ritmofuegocelestialai.com`, CORS, 4 `health.json` en R2 (`ok`), `index.json` en `active`, `scheduled-healthcheck.yml` con 4 URLs activas, shell verificado en navegador. DNS migrado a Cloudflare; `CNAME` corregido (bypass admin, `5d8f250`). F1.2 cerrado y verificado en producción.
**Cambios vs 1.19.0 (S2026-12-21):** F3.4b — documentada la previsualización local del frontend: `python3 -m http.server 8000` + `index.json` apunta `health_url` a R2 (producción) + `engine.js` solo cuenta `status: ok|degraded` como vida (un `health.json` en `built` no cuenta, S110) → el shell muestra "mantenimiento" en local hasta F1.2/F2.1; no es un bug. Los micros individuales sí renderizan (cargan su `data/index.json` local).
**Cambios vs 1.18.0 (S2026-12-21):** F3.4b — piezas SEO/seguridad S118–S124 reclamadas explícitamente (`en/index.html`, `index-en.html` por micro, `404.html`, `sitemap.xml`+`robots.txt`, JSON-LD, CSP) + nota de arquitectura del frontend: vive inline en cada micro + raíz, **no hay `web/` ni `app/`** (independencia por micro enforced por `validate-micro.sh` + ESLint + depcruise: 0 imports cruzados, 0 `@import`, 0 violaciones); backend en repo separado `ritmo-fuego-celestial-ai-pipeline` (F1.3); no hay app móvil/PWA (decisión nueva si se quiere). Verificado en disco: 4 micros con `index.html`+`index-en.html`+`i18n/{en,es}`+`styles.css`+tokens propios; shell con `index.html`+`en/index.html`; 9 og-images; `BRAND.md` con paletas.
**Cambios vs 1.17.0 (S2026-12-21):** revisión del roadmap + higiene del repo: F0.1 (entregable de `signatures/` corregido: vacío por diseño, firmas fuera del repo); F0.4 (C2PA: validación oficial no bloqueante para F2.0, objetivo antes de F5); F1.1 (tareas de higiene de la sesión: `.gitignore` estricto + untrack `node_modules`, archivo de handoffs + `INDEX.md`, split `EXAMPLES-INDEX.md`/`EXAMPLES-CHANGELOG.md` + script idempotente, `signatures/` documentado, decisión `micros/*` duplicado); F1.2 (health.json: ESTÁTICO, `last_check` decorativo, `maintenance.js` no lo toca); F1.7 (tabla consolidada de workflows: 7 activos); F2.4 (nota pipeline mixto JS+Python, ADR pendiente); F3.5 (`validate-examples-index.yml` + decisión micros duplicados); F5.2 (ADR analítica pendiente); F5.3 (`ritmo-study` diferido a F6.5: MVP 3 micros desplegados, 4 construidos).
**Cambios vs 1.16.0 (S124):** CSP en `<meta http-equiv="Content-Security-Policy">` en las 11 páginas (lista cerrada: `default-src 'none'`, `script-src 'self'` + sha256 de los `<script>` inline, `style-src 'self'` + sha256 del `<style>` de 404, `img-src 'self' data:`, `connect-src`/`media-src` = `'self'` + `https://content.ritmofuegocelestialai.com`, `frame-ancestors` NO en meta); juez nuevo `validate-csp.py` en `ci-global` (falsable); `DEPLOYMENT.md` 1.11.0; `REPO-MAP.md` 1.14.0; Chrome headless: 0 violaciones CSP; `SECURITY.md` §3.5 pasa de promesa a artefacto.
**Cambios vs 1.15.0 (S123):** JSON-LD schema.org en las 10 páginas (`WebSite` en el shell, `CollectionPage` en los 4 micros; `url` = canonical, `name` = title, `description` = meta, `inLanguage` = lang, `publisher` Organization, `license` CC BY-NC-ND 4.0) — el etiquetado machine-readable del Art. 50 (EU AI Act) que SECURITY §4.3 y COMPLIANCE §1.2 prometían; `404.html` sin JSON-LD; juez nuevo `validate-jsonld.py` en `ci-global` (falsable); `DEPLOYMENT.md` 1.10.0; `REPO-MAP.md` 1.13.0; Lighthouse `/` 100/100/93/100.
**Cambios vs 1.14.0 (S122):** SEO técnico II — `<link rel="canonical">` autorreferente en las 10 páginas (idéntico a su `<loc>` del sitemap y a su `og:url`); `404.html` propio en la raíz (`noindex`, sin hreflang, sin canonical, enlaces a `/` y `/en/`); `validate-sitemap.py` con dos jueces nuevos (canonical único y correcto; `404.html` existe, noindex, fuera del sitemap); `DEPLOYMENT.md` 1.9.0; `REPO-MAP.md` 1.12.0; Lighthouse: `/` 100/100/93/100 (el 93 son los health NXDOMAIN, F1.2).
**Cambios vs 1.13.0 (S121 cierre):** DNS del mantenedor apuntado a GitHub Pages (apex A 185.199.108-111.153, `www` CNAME `quantum-flux-group-holdings-llc.github.io`), cert Let's Encrypt aprobado (apex + www, expira 2027-03-20), `https_enforced: true`; `https://ritmofuegocelestialai.com/` 15/15 rutas 200 por HTTPS, `http://` → 301 `https://`, `www` → 301 apex. Checklist §4 de DEPLOYMENT: Pages [x], DNS [x]; queda Search Console/Bing (cuenta del mantenedor) y R2/CORS (F1.2). `DEPLOYMENT.md` 1.8.0.
**Cambios vs 1.12.0 (S121 apertura):** repo hecho público (Pages no se puede habilitar en privado con plan free: 422); GitHub Pages habilitado (branch main, root) + `CNAME` `ritmofuegocelestialai.com` + branch protection con `validate`; sitio vivo en `quantum-flux-group-holdings-llc.github.io/ritmo-fuego-celestial-ai/` (10 páginas 200, sitemap 10 URLs, tarjetas `image/png`); DNS del dominio sigue en parking GoDaddy (pendiente, mantenedor); `DEPLOYMENT.md` 1.7.0 (§5.3, checklist §4).
**Cambios vs 1.11.0 (S120):** SEO técnico — `sitemap.xml` (10 URLs: 5 es + 5 en, con `xhtml:link` alternates idénticos a los `hreflang` de cada página) y `robots.txt` (Allow / + Sitemap); juez `validate-sitemap.py` en `ci-global` (bijección sitemap ↔ páginas con hreflang, falsable); `DEPLOYMENT.md` 1.6.0 §5.2 y paso 3 del deploy.
**Cambios vs 1.10.0 (S119):** página estática en inglés por micro (`micros/ritmo-{worship,preaching,meditation,study}/index-en.html`, junto al `index.html`, `RFC_SHELL_FORCE_LANG='en'`, sin `<base>`); las 4 tarjetas `-en` de S117 quedan cableadas; `hreflang` recíproco en los 9 pares de página; `en/index.html` enlaza a las páginas inglesas (`RFC_SHELL_EN_LINKS`); chips del timer de meditation traducidos (es↔en); frontera de `validate-micro.sh` con la única excepción de la URL canónica del propio micro; Lighthouse 100/100/100/100 en los 4 `index-en.html`, `en/` 100/100/93/100; smokes 8/11/12/14/14 + export 64.
**Cambios vs 1.9.0 (S118):** página estática en inglés del shell, `en/index.html` (`<base href="/">` + `RFC_SHELL_FORCE_LANG='en'`, `og:image` → `og-image-en.png`, `og:locale` en_US, `hreflang` recíproco es/en/x-default en ambas páginas); Lighthouse en `en/` 100/100/93/100; responsive 320/375/768 sin overflow. Serie de interfaz cerrada.
**Cambios vs 1.8.0 (S117):** 5 tarjetas sociales en inglés (`og-image-en.png` + `og-image-{worship,preaching,meditation,study}-en.png`, 1200×630, 39–46 KB) — generadas y en el repo, **sin cablear** (Open Graph no tiene `og:image` por locale; HTML estático); `BRAND.md` 1.4.0 y `DEPLOYMENT.md` 1.3.0 lo documentan; sin cambios en los HTML → Lighthouse sin medir de nuevo (puntuaciones idénticas a S116).
**Cambios vs 1.7.0 (S116):** una tarjeta social por micro (`og-image-{worship,preaching,meditation,study}.png`, 1200×630) y `og:image`/`og:image:alt` propios en cada `index.html`; `og:locale:alternate` en_US en los 5; `DEPLOYMENT.md` 1.2.0 (paso 3 con el `curl -I` de la tarjeta, tabla de las 5 URLs).
**Cambios vs 1.6.0 (S115):** `docs/DEPLOYMENT.md` 1.1.0 §5.1 (ruta de `og-image.png` en el dominio, nada que subir a R2, comprobación `curl -I` tras el primer deploy; monitor 3 → 4 health_url); `og:image:width/height/alt`, `og:locale`, `og:site_name` en los 5 `index.html`. Sin cambios de puntuación Lighthouse (100/100/100/100 en los 4 micros; shell 100/100/93/100).
**Cambios vs 1.5.0 (S114):** `og-image.png` 1200×630 en `docs/brand-assets/` (F5.4); `meta description` + Open Graph + favicon data-URI por espacio en los 5 `index.html` (SEO 90 → 100 y best-practices 96 → 100 en los 4 micros); 3.4b cerrada al 100 %.
**Cambios vs 1.4.0 (S113):** 3.4b cerrada: responsive 320–768 sin scroll horizontal (medido en Chrome headless), Lighthouse ≥ 90 en los 5 (perf 99–100, a11y 100), estados vacíos/error traducidos por micro, `lang` dinámico; CLS de preaching/meditation 0.58/0.37 → ≤ 0.07; chip de timer de meditation con color propio (1.1:1 → AA).
**Cambios vs 1.3.0 (S112):** 3.4b: tokens de color finales [x], identidad visual de study [x], `docs/brand-assets/` [x]; accesibilidad con avance (`:focus-visible`, contraste AA, `prefers-reduced-motion`, `aria-live`).
**Cambios vs 1.2.1 (S111):** Fase 3 con `ritmo-study` (3.3b) y sección 3.4b «Interfaz (frontend)» (tokens, identidad study, brand-assets, a11y, responsive, Lighthouse, estados vacíos); F2.0/F2.4/F1.3/F4.3 puestos contra el disco (watermark.py, benchmark, track_state, c2pa, r2_upload, repo pipeline, i18n es/en); «3 micros» → 4 y «3 health_url» → 4; estado de F1/F2/F3 en el resumen ejecutivo.
**Próxima revisión:** 2027-01-28
