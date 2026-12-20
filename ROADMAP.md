# ROADMAP.md — Ritmo Fuego Celestial AI

## Resumen Ejecutivo

| Fase | Duración | Entregable principal | Estado |
|------|----------|---------------------|--------|
| **Fase 0: Legal & Seguridad** | Semanas 1-2 | Contratos, licencias, watermarking | 🟡 En progreso |
| **Fase 1: Repos & Arquitectura** | Semanas 3-4 | 4 repos configurados, ramas, permisos | ⏳ Pendiente |
| **Fase 2: Pipeline MVP** | Semanas 5-8 | Pipeline worship, preaching, meditation | ⏳ Pendiente |
| **Fase 3: Micros MVP** | Semanas 9-12 | 3 micros funcionales con health check | ⏳ Pendiente |
| **Fase 4: Traducción MVP** | Semanas 13-16 | 5 idiomas core, TMS, staging | ⏳ Pendiente |
| **Fase 5: Lanzamiento MVP** | Semanas 17-20 | 5 idiomas x 5 géneros x 3 verticales | ⏳ Pendiente |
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
- [ ] Definir `config/watermark.json` en el repo de pipeline (umbral ≥ 0.90, no hardcodeado).
- [x] `SECURITY.md` documenta que la voz está marcada.
- [x] `docs/runbook.md` incluye el comando de auditoría de watermark.

> **Regla (ADR 0002):** el watermark se aplica sobre WAV PCM crudo ANTES de la compresión MP3. Fail-closed: si el paso de watermark falla, el track no se publica. No existe ruta de publicación con audio sin marcar.

#### 0.3 Seguridad del Repo
- [x] Repo público con branch protection (activar en Settings: PR + required checks).
- [x] Secret scanning + push protection (activar en Settings → Code security).
- [x] Dependabot activo (`.github/dependabot.yml`).
- [x] `SECURITY.md` (política de reporte privado + CSP con lista cerrada de orígenes).
- [x] CODEOWNERS para zonas sensibles.

#### 0.4 Transparencia AI
- [x] Badge "AI" definido para la UI (clave `ui_global.badge_ai`).
- [x] Template de README por descarga. → `docs/README-DOWNLOAD-template.txt`
- [x] `COMPLIANCE.md` con cumplimiento del Artículo 50.
- [ ] **Validar ADR 0003 (C2PA)** en un sample real: incrustar manifiesto C2PA en un MP3 de prueba y verificar con un validator oficial (checklist en el propio ADR).

### Entregables
- Contratos firmados (PDF escaneado en `legal/contracts/signatures/`).
- Licencias en el repo. ✅
- ADRs 0002/0003 aceptados. ✅
- `SECURITY.md` y `COMPLIANCE.md` publicados. ✅

### Criterio de Aceptación
- [ ] Contrato de voz **firmado** y archivado.
- [ ] Anexos zh/hi con visto bueno de asesoría local.
- [ ] ADR 0003 validado con sample real (fail-open confirmado).
- [x] Resto de documentos legales y de seguridad en repo.

---

## Fase 1: Repos & Arquitectura (Semanas 3-4)

### Objetivo
Configurar los 4 repos, ramas, permisos y estructura base — incluida la infraestructura de salud del shell.

### Tareas

#### 1.1 Repo Público (`ritmo-fuego-celestial-ai`)
- [x] Repo público creado y conectado.
- [x] Rama `main` única con PR-only (branch protection).
- [x] Estructura de carpetas (`micros/`, `shared/`, `legal/`, `docs/`, `i18n/`).
- [x] `README.md` público.
- [x] CI de validación (`ci-global.yml`).
- [x] `index.json` del shell poblado con micros reales (F3). → S01 lo pobló con los 4 slots; F3 les puso contenido (worship S06, preaching S07, meditation S08)

#### 1.2 Content Store (Cloudflare R2)
- [ ] Crear bucket R2 con estructura `{micro}/{categoría}/{álbum}/{idioma}/{track_id}/`.
- [ ] **Configurar CORS del bucket** (origen: dominio del repo/site; métodos GET/HEAD; sin credenciales). Sin CORS, el health check en cliente y la carga de manifests fallan silenciosamente.
- [ ] Configurar `health.json` por micro (actualizado en cada deploy). — S110: el `health.json` existe en cada micro del repo (`status: built`, versión de `metadata.json`, `last_check` ISO-8601) validado por `validate-contracts.py`; falta subirlo al bucket y pasar a `ok` en el deploy (gated por F1.2).
- [ ] Configurar backup frío en Backblaze B2 y backup local cifrado.

#### 1.3 Repo de Pipeline (`ritmo-fuego-celestial-ai-pipeline`)
- [ ] Crear repo privado (org QUANTUM-FLUX-GROUP-HOLDINGS-LLC).
- [ ] Rama `main` única PR-only.
- [ ] Estructura (`pipeline/`, `.github/workflows/`, `config/`).
- [ ] Secrets (R2, PUBLIC_REPO_TOKEN).
- [ ] `validate-pipeline.yml` + `package.json` con coverage 80%.

#### 1.4 Repo Maestro Staging (`ritmo-fuego-celestial-ai-staging`)
- [ ] Crear repo privado, solo mantenedor.
- [ ] **Fuente canónica de textos legales** (VISION §6.7): todo texto aprobado se consolida aquí; el TMS es herramienta desechable.

#### 1.5 Repos Hijos Staging (`ritmo-fuego-celestial-ai-staging-{lang}`)
- [ ] Crear 10 repos privados (5 Nivel 1 en F4; 5 Nivel 2 en F6).
- [ ] Acceso: mantenedor + revisor de ese idioma.

#### 1.6 Monitoreo Externo
- [ ] Configurar monitor externo gratuito (UptimeRobot o Cloudflare Health Checks) sobre el shell y los 3 `health_url`.
- [ ] Canal de notificación al mantenedor (email/Telegram).
- [ ] Regla: el health check en cliente NO puede avisar de la caída del propio shell.

#### 1.7 GitHub Actions
- [ ] `sync-to-master.yml` (hijo → maestro).
- [ ] `sync-to-public.yml` (maestro → público).
- [x] `scheduled-healthcheck.yml` (cron cada 45 min, separado del CI).
- [ ] Tokens de menor privilegio.

### Criterio de Aceptación
- [ ] Los 4 repos existen y están configurados con PR-only.
- [ ] Los permisos granulares funcionan (revisor solo ve su idioma).
- [ ] Un `fetch()` desde el shell al `health.json` en R2 resuelve sin error CORS.
- [ ] El monitor externo detecta una caída simulada del shell y notifica.

---

## Fase 2: Pipeline MVP (Semanas 5-8)

### Objetivo
Construir el pipeline de generación para los 3 tipos de contenido, con watermark forense integrado (ADR 0002) y C2PA (ADR 0003).

### Tareas

#### 2.0 Pasos comunes (watermark + resumibilidad + benchmark)
- [ ] `pipeline/audio/watermark.py` (AudioSeal; contrato stdin/stdout del ADR 0002).
- [ ] `actions/setup-python` + cache de pip (torch) en los 3 workflows.
- [ ] Test positivo: audio corto marcado → `detect_confidence` ≥ 0.90.
- [ ] Test negativo: audio sin marcar → exit ≠ 0.
- [ ] Derivar `preview-30s` e `instrumental` del master YA marcado.
- [ ] **Estado por track en D1/SQLite** (`track_state`): reintento continúa desde el último track completado; idempotencia.
- [ ] 🆕 **Benchmark de peor caso (bloqueante para F2):** preaching de 40 min con torch cold-start dentro del timeout de 90 min. Medir antes de comprometer timeouts.
- [ ] Paso C2PA opcional (fail-open con alerta; ADR 0003) tras validación F0.4.

#### 2.1 Pipeline de Worship (`pipeline/worship/`)
- [ ] `generate.js` (orquestador; **invoca watermark.py como subproceso, fail-closed**).
- [ ] `generate-audio.js` (TTS → WAV → **watermark** → MP3).
- [ ] `generate-video.js` (Remotion/FFmpeg).
- [ ] `generate-image.js` (portadas + fondos).
- [ ] `generate-lyrics.js` (letras + timestamps).
- [ ] `publish-worship.yml` (workflow, timeout 60 min, resumible).

#### 2.2 Pipeline de Preaching (`pipeline/preaching/`)
- [ ] `generate.js` (orquestador; fail-closed).
- [ ] `generate-audio.js` (TTS tono docente → WAV → **watermark** → MP3).
- [ ] `generate-transcript.js` (transcripción + capítulos).
- [ ] `generate-image.js` (portadas + fondos).
- [ ] `publish-preaching.yml` (timeout 90 min; benchmark 40 min en §2.0).

#### 2.3 Pipeline de Meditation (`pipeline/meditation/`)
- [ ] `generate.js` (orquestador; fail-closed).
- [ ] `generate-audio.js` (TTS susurro + silencios + fade → WAV → **watermark** → MP3).
- [ ] `generate-timeline.js` (timeline de instrucciones; valida contra `timeline.schema.json`).
- [ ] `generate-image.js` (fondos + portadas).
- [ ] `publish-meditation.yml` (timeout 30 min, resumible).

#### 2.4 Lógica Compartida (`pipeline/shared/`)
- [ ] `compute-hashes.js` (hashes separados: audio, video, image).
- [ ] `upload-r2.js` (subida a Cloudflare R2).
- [ ] `generate-metadata.js` (metadata.json con version + hashes + watermark_id + changelog; valida contra `metadata.schema.json`).
- [ ] `validate-text.js` (límite 10,000 caracteres).
- [ ] `trim-changelog.js` (recorte de changelog a las últimas 10 entradas; historial en git).

#### 2.5 Tests con Mocks
- [ ] Mock de R2 (`@aws-sdk/client-s3`).
- [ ] Mock de GitHub API (`@octokit/rest`).
- [ ] Mock de TTS (metadata variable según input).
- [ ] Mock de Remotion/FFmpeg.
- [ ] Mock del paso watermark (tests Node rápidos; AudioSeal real solo en publish + CI nocturno).
- [ ] Coverage global 80%.

#### 2.6 Validación de Pipeline
- [ ] `validate-pipeline.yml` (lint, tests, build).
- [ ] `package.json` con `coverageThreshold.global` (80%).

### Criterio de Aceptación
- [ ] El pipeline genera contenido para los 3 tipos y **ningún audio se publica sin watermark verificado**.
- [ ] Los tests corren sin secrets en CI; coverage ≥ 80%.
- [ ] Un workflow interrumpido a mitad de álbum se reintenta y completa solo los tracks faltantes (track_state).
- [ ] `watermark_id` presente en el 100% de los metadata.json generados (validado en CI).
- [ ] **Benchmark de peor caso aprobado** (40-min preaching dentro de timeout).

---

## Fase 3: Micros MVP (Semanas 9-12)

### Objetivo
Construir los 3 micros funcionales con health check interno, y el shell con degradación elegante.

### Tareas

#### 3.1 Micro `ritmo-worship`
- [x] Estructura viva (Serie S06): `config.json`, `index.html`, `styles.css`, `script.js` (player, filtros, favoritos), `engine.js`, `maintenance.js`, `router.js`, `i18n/` (es/en; 30 idiomas = meta F4), `data/index.json`, `metadata.json`, `LICENSE-CONTENT.md`, `README.md`. `generator/` vive en el pipeline (S14).

#### 3.2 Micro `ritmo-preaching`
- [x] Ídem estructura (Serie S07): player + transcripción + capítulos; `transcript-engine.js`. Frontera y smokes 11/11.

#### 3.3 Micro `ritmo-meditation`
- [x] Ídem estructura (Serie S08): player + timer + loop + modo enfoque; `timeline-engine.js`. Smokes 12/12.

#### 3.4 Shell Global
- [x] `index.json` global con 4 micros (worship, preaching, meditation, study) en `built` — el ping decide la vida (S08/S107).
- [x] `engine.js` global (ping paralelo, timeout 5 s) — smoke-shell 7/7 (S110: un 200 con `status: built` no cuenta como vida).
- [x] `maintenance.js` global (health check periódico 45 s).
- [x] Degradación elegante (ocultar micros caídos; mensaje traducido si caen todos).
- [x] Verificación de aislamiento: `validate-micro.sh` + stubs de fetch de los smokes (prohibido ../ y /).
- [x] Aislamiento empírico §2.6.4 verificado: micro copiado fuera del repo vive por HTTP (S06, re-hecho S107 para study); el shell no toca `micros/` (smoke-shell).

#### 3.5 Tooling de Enforcement
- [x] ESLint `no-restricted-imports` (bidireccional). → `shared/tooling/eslint.config.mjs` — **en CI desde S109** (0 errores).
- [x] Stylelint (@import externo, variables CSS globales). → `shared/tooling/.stylelintrc.json` — **en CI desde S109**: vars con prefijo por espacio (`--rfc-shl-*`, `--rfc-wsh-*`, `--rfc-pre-*`, `--rfc-med-*`, `--rfc-stu-*`), 5 CSS normalizados; 0 errores.
- [x] Dependency Cruiser (acoplamiento entre espacios). → `shared/tooling/dependency-cruiser.cjs` — **en CI desde S109** (node_modules excluido; core de Node permitido en tooling; 0 violaciones).
- [x] `validate-micro.sh`. → `shared/tooling/`
- [x] Los tres linters integrados a `ci-global.yml` (S109) con `npm ci` sobre `package.json` raíz (solo devDeps de lint) y `package-lock.json` commiteado — cierra el TODO(F1/F3) de S108.
- [x] `validate-micro.sh` integrado a `ci-global.yml` (S06).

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
- [ ] Configurar Locize (verificar pricing real contra el presupuesto antes de comprometer el flujo).
- [ ] Integrar con `shared/i18n-global/`.
- [ ] CDN de Locize para actualizaciones sin redeploy.
- [ ] Regla de canonicidad: maestro staging es la fuente; export obligatorio tras cada aprobación.

#### 4.2 Textos Legales Globales
- [x] `shared/i18n-global/es.json` (fuente).
- [ ] Traducir a 5 idiomas core (es, en, pt, zh, hi).
- [ ] Revisión humana contratada (Nivel 1).
- [ ] Metadata `_meta` con `contract_ref` + `anexo_ref`.

#### 4.3 Textos de UI por Micro
- [ ] Crear `micros/{micro}/i18n/es.json` por micro.
- [ ] Traducir a 5 idiomas core.

#### 4.4 Revisión Doctrinal por Idioma
- [x] Checklists por vertical. → `legal/checklists/{preaching,meditation,worship,study}-v1.md`
- [ ] Asignar revisor doctrinal Nivel 1 por idioma (segundo checkpoint si el lingüista no tiene perfil teológico).
- [ ] Criterio: lingüística aprueba el idioma; doctrinal aprueba el contenido. **Ambas firmas para publicar.**
- [ ] Registrar en `_meta.doctrinal_review` (reviewer, fecha, alcance, checklist_ref).

#### 4.5 Staging Privado
- [ ] 5 repos hijos Nivel 1; permisos granulares; sync hijo → maestro → público.
- [ ] `i18n-staging/` con `status: "draft"` en maestro.

#### 4.6 Flujo de Traducción
- [ ] Mantenedor edita `es.json` → TMS detecta → traduce IA → revisor firma (PR) → consolidación en maestro → sync a público → micros cargan JSON.

### Criterio de Aceptación
- [ ] Los 5 idiomas core tienen textos legales con **doble firma registrada** (lingüística + doctrinal).
- [ ] Staging funciona (revisor solo ve su idioma).
- [ ] Sync hijo → maestro → público operativo; el maestro contiene todo lo aprobado.

---

## Fase 5: Lanzamiento MVP (Semanas 17-20)

### Objetivo
Lanzar el MVP con 5 idiomas x 5 verticales-piloto x 3 verticales.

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
- [ ] 🆕 **Analítica privacy-first** (Plausible/PostHog self-hosted) instrumentada desde el día 1 — sin ella, la métrica "1,000 usuarios" es invisible.

#### 5.3 Micros Funcionales
- [ ] `ritmo-worship` con 5 géneros x 5 idiomas.
- [ ] `ritmo-preaching` con 5 idiomas.
- [ ] `ritmo-meditation` con 5 idiomas.
- [ ] Shell con health check y degradación elegante.

#### 5.4 Promoción
- [ ] Video manifiesto de 60 s (voz original + subtítulos en 5 idiomas).
- [ ] Página "Cómo funciona" con diagrama del pipeline.
- [ ] Badge "AI" visible en cada track.
- [ ] Página de donaciones (Ko-fi o Buy Me a Coffee).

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
- [ ] Migrar a servidor propio al superar el **80% de la cuota mensual** de Actions (o GPU para watermarking a escala; el contrato stdin/stdout de watermark.py no cambia).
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
| **H4: Micros funcionales** | Semana 12 | 3 micros + shell aislado + health 3 capas + degradación |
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
| **Costos de TTS descontrolados** | Media | Medio | Límite 10,000 caracteres + mocks en CI |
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
| **Locize** | ~$7/mes | Verificar pricing actual en F4.1 |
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
| **Locize** | ~$50/mes | 30 idiomas |
| **Servidor propio (VPS)** | ~$100/mes | Al superar 80% de cuota Actions o GPU para watermarking |
| **Revisores** | ~$2,000/año | N1 + N2 |
| **Total Escala** | ~$3,000-4,000/año | A partir del mes 6 |

---

## Próximos Pasos Inmediatos

1. **Ahora:** firmar VOICE-CESSION-CONTRACT (bloqueante) + asesoría legal zh/hi + validar ADR 0003 con sample real.
2. **F1 (sem. 3):** crear repo pipeline + bucket R2 con CORS + monitor externo.
3. **F2 (sem. 5):** empezar pipeline de worship con `watermark.py` desde el día uno + benchmark 40-min.

---

**Versión:** 1.2.1
**Última actualización:** 2026-11-23
**Cambios vs 1.2.0:** Progreso real de Fase 0 marcado (contratos, licencias, tooling, workflows ya en repo); benchmark de peor caso F2.0; migración al 80% de cuota mensual; D1 track_state; analítica privacy-first; muestreo N3 ≥ 5% numérico; cifra canónica ~18,600; C2PA como tarea F0.4.
**Próxima revisión:** 2026-12-21
