# HANDOFF.md — Handoff Completo para Nueva Sesión
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Fecha del handoff:** 2026-11-24
**Destinatario:** nueva sesión de Lumo (o cualquier IA/mantenedor) que continúa el trabajo
**Repo:** https://github.com/QUANTUM-FLUX-GROUP-HOLDINGS-LLC/ritmo-fuego-celestial-ai.git
**Entorno local:** `~/projects/ritmo-fuego-celestial-ai` (Filesystem + Shell conectados, workdir permitido ahí)

---

## 1. QUÉ ES EL PROYECTO (contexto mínimo indispensable)

Proyecto **cristiano gratuito** de contenido generado por IA: música de adoración, predicaciones y meditaciones, en **30 idiomas** y **52 géneros**, en 3 verticales. Operado por **Quantum Flux Group Holdings LLC (Delaware, EE. UU.)** — entidad legal confirmada, aplica a todos los contratos.

Promesas públicas (MANIFESTO): gratuito, descargable, compartible (CC BY-NC-ND + anti-voz), transparencia radical ("100% AI-generated" siempre visible), revisión humana doble por idioma, watermark forense + C2PA. NO se vende nada; donaciones voluntarias (Ko-fi/BMAC) sin contraprestaciones.

## 2. REGLAS INNEGOCIABLES (leer antes de tocar nada)

1. **Palabra PROHIBIDA:** "sermón" en inglés está abolida del proyecto — la vertical se llama **PREACHING** en todo nombre de archivo, clave, workflow y texto. VISION §6.11 contiene la única meta-referencia permitida. Estado verificado: 0 ocurrencias en el repo.
2. **Nombres de archivo en inglés.** Documentos en español por decisión del mantenedor.
3. **Nombres oficiales de micros:** `ritmo-worship`, `ritmo-preaching`, `ritmo-meditation` — jamás variantes antiguas (ritmo-musical, ritmo-sermon…).
4. **Canonicidad:** VISION.md es la fuente de verdad; ningún documento puede contradecirlo. Una sola versión vigente por documento; versiones muertas → `docs/history/` con sufijo `-ARCHIVED`.
5. **Aislamiento de micros:** shell ↔ micro solo por fetch JSON; micro no importa código de otro micro ni de la raíz (CI lo verifica con eslint/dependency-cruiser).
6. **CTA real:** prohibido mencionar "la app" (no existe); CTA = sitio + donaciones.
7. **Cero binarios en git** (audio/video/imagen); contenido vive en Cloudflare R2.
8. **Cifra canónica de catálogo:** ~18,600 audios a escala. Toda otra cifra (45,000+, etc.) es drift — corregirla.
9. **Doble firma:** lingüística aprueba el idioma, doctrinal aprueba el contenido; ambas = condición de publicación (N1/N2). N3 = muestreo ≥ 5% tracks/idioma/semestre.
10. **Watermark fail-closed** (AudioSeal, WAV antes de MP3, `watermark_id` determinista) + **C2PA fail-open** (ADR 0003, validación pendiente).
11. **Staging en repos privados**, PR-only, TMS (Locize) desechable: el maestro staging es lo canónico.
12. **No emitir compatibilidad/renombrados circulares:** al corregir un nombre, entregar versión final, sin notas de migración.

## 3. ESTADO ACTUAL (verificado 2026-11-24)

- **Git:** 29 commits en `main`, todo pusheado, working tree limpio. Últimos: `af6338b` (docs operativos), `694aab9` (gobernanza), `a0568db` (pendientes 1-2-3 + catálogos), `0924b4e`/`55de56a` (barrido naming final).
- **Archivos:** 77 con contenido / 82 del árbol base. **Los 5 vacíos restantes son del shell:** `index.html`, `engine.js`, `script.js`, `styles.css`, `maintenance.js` — estos se construyen en Fase 3 (Semana 9-12), NO antes.
- **Corpus consolidado 100% entregado:** 12 ejemplos (3 preaching + 9 meditations) v1.1.1 en `docs/examples/`; índice espejo en EXAMPLES-INDEX.md 1.1.1 (anti-fantasma).
- **Legal completo salvo firmas:** VOICE-CESSION v1.0.0 (sin firmar), LEVEL-1-REVIEWER-CONTRACT v1.1.0 + 5 anexos N1 (SPANISH v1.1.1; ENGLISH/PORTUGUESE/CHINESE/HINDI v1.1.0), LEVEL-2-VOLUNTEER-AGREEMENT v1.1.0, 3 checklists doctrinales en `legal/checklists/`.
- **Docs de producto:** GENRES 1.0.0 (52 géneros, 5 pilotos), LANGUAGES 1.0.0 (30 idiomas × 3 niveles), THEOLOGICAL-REVIEW 1.0.0 (5 filtros + doble firma), STAGING, TRANSLATION, MONITORING, BACKUP, DEPLOYMENT, DONATIONS, FAQ, BRAND, PROMO, micros/README (placeholder justificado de F3).
- **Gobernanza:** CONTRIBUTING, CODE_OF_CONDUCT, GOVERNANCE, CHANGELOG (primer entrada 2026-11-23).
- **Infra CI:** ci-global, scheduled-healthcheck, validate-manifests, validate-legal-i18n, security, dependabot (PR merged), CODEOWNERS (@maximumflashpower), 7 schemas ajv reales (bug de schemas vacíos corregido en commit `499c041`), 5 archivos de tooling en `shared/tooling/`.
- **CI en verde** (el fallo de 5s por schemas vacíos está resuelto; Dep endabot merged; push conflicts resueltos vía `git pull --rebase` en el pasado).

## 4. 🔴 LOS 3 BLOQUEANTES OFICIALES (Pendientes 1-2-3)

Registrados formalmente en REVIEW-CHECKLIST §Críticos. Nada de esto depende de código:

1. **Firmar VOICE-CESSION-CONTRACT** (titular de la voz + LLC → PDF escaneado a `legal/contracts/signatures/`). Bloquea TODA generación de audio.
2. **Asesoría legal zh/hi** (validar CHINESE-APPENDIX e HINDI-APPENDIX, ambos con banner obligatorio) **+ registro de marca** (clases 9/41/42, presupuesto $500-1,500 reservado en ROADMAP). Bloquea revisores N1 de mandarín e hindi.
3. **Validar ADR 0003 (C2PA)** con sample real (checklist §4 de `docs/decisions/0003-c2pa-content-credentials.md`). Cierra F0.4.

## 5. HOJA DE RUTA DE CONTINUACIÓN (en orden)

### Fase 1 — Infra (F1.1-F1.6)
- Bucket Cloudflare R2 + CORS (origen del repo, GET/HEAD) — prerequisito de TODO lo dinámico.
- Repos privados: `...-pipeline`, `...-staging` (maestro), hijos `...-staging-{lang}`. Scripts `gh repo create` ofrecidos anteriormente; preguntar al mantenedor si quiere generarlos.
- Secrets del pipeline: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, PUBLIC_REPO_TOKEN (fine-grained).
- Monitor externo (UptimeRobot/Cloudflare) sobre shell + 3 health_url.

### Fase 2 — Pipeline (F2)
- Generación + watermark fail-closed + upload R2 + metadata ajv + commit de metadata al público.
- Benchmark de peor caso: **predicación adulto ES de 40 min** (única pieza del corpus que falta como ejemplo; worst case del timeout de `publish-preaching.yml`).
- `track-state.js` promovida a P0 (resumibilidad por track).

### Fase 3 — Shell + Micros (Semana 9-12)
- Los 5 archivos vacíos: `index.html`, `engine.js` (orquestador: fetch index.json + 3 health en paralelo, timeout 5s), `script.js`, `styles.css`, `maintenance.js`.
- Los 3 micros según contratos de VISION §2.2-§2.6: autónomos, extraíbles, sin sharing visual ni de código.
- Validar con `shared/tooling/validate-micro.sh` + aislamiento ESLint.

### Fase 4-5 — Revisores + MVP
- Contratar 5 N1 (es/en/pt/zh/hi) — zh/hi bloqueados por Pendiente 2.
- MVP ~350 audios, analítica privacy-first, KPI 1,000 usuarios.

### Deuda de contenido (ejemplos faltantes)
- Preaching: pt, zh, hi (N1) — y el adulto ES 40-min (benchmark F2).
- Meditation: cobertura completa ✓.
- **Worship: 0 ejemplos** — única vertical sin ninguno; crear el primero con PROMPT-LYRICS-MASTER + LYRICS-GUIDELINES (plantillas para géneros extra pendientes ahí).
- Ejemplos N2 (ar, fr, ru, ja, de) en F6.

### Fase 6 — Escala
- 18,600 audios, costos R2+B2 (BACKUP.md), IDN en i18n, migración al criterio 80% de cuota mensual.

## 6. MAPA RÁPIDO DEL REPO

```
VISION.md              ← fuente de verdad (v1.2.1)
ROADMAP.md             ← plan por fases, con progreso real (v1.2.1)
ARCHITECTURE.md / REPO-MAP.md / SECURITY.md / COMPLIANCE.md
MANIFESTO.md / EXAMPLES-INDEX.md / REVIEW-CHECKLIST.md (inventario 4 repos + pendientes)
LICENSE (MIT) / LICENSE-CONTENT.md (CC BY-NC-ND + anti-voz + C2PA)
CHANGELOG.md / CONTRIBUTING.md / CODE_OF_CONDUCT.md / GOVERNANCE.md
legal/contracts/       ← contratos + annexes/ (5 N1) + signatures/ (vacío hasta Pendiente 1)
legal/checklists/      ← preaching-v1, meditation-v1, worship-v1
docs/decisions/        ← ADR 0001 (micros), 0002 (AudioSeal), 0003 (C2PA)
docs/examples/         ← 12 ejemplos v1.1.1 (no commitear audio; son plantillas de texto)
docs/                  ← GENRES, LANGUAGES, THEOLOGICAL-REVIEW, STAGING, TRANSLATION,
                          MONITORING, BACKUP, DEPLOYMENT, DONATIONS, FAQ, BRAND, PROMO,
                          runbook.md
shared/contracts/      ← 7 JSON schemas (ajv)
shared/tooling/        ← eslint, stylelint, dependency-cruiser, validate-micro.sh, validate-manifest.sh
.github/workflows/     ← ci-global, scheduled-healthcheck, validate-manifests,
                          validate-legal-i18n, security
micros/                ← solo README placeholder (los micros nacen en F3)
config.json / index.json / i18n/ (es,en) / shared/i18n-global/es.json (fuente canónica)
```

## 7. FLUJO DE TRABAJO ESTABLECIDO (cómo se trabajó hasta hoy)

1. Entregar contenido por lotes/batches → **escribir directo a disco con fs_write** (los heredocs por terminal fallaron por escaping; solo usar terminal-script si el sistema rechaza un fs_write, como pasó con HINDI-APPENDIX.md).
2. Verificar con `find . -type f -empty` + `wc -l` + greps de consistencia.
3. Commit con mensaje convencional (`feat(docs):`, `fix(naming):`…) → `git push origin main`.
4. Barrido de naming después de cada lote (`grep -ri "sermon" --exclude-dir=.git .`).
5. Actualizar versiones y EXAMPLES-INDEX en el MISMO commit que el contenido (canonicidad).

## 8. ERRORES YA COMETIDOS (no repetir)

- Schemas JSON vacíos → ci-global rojo 5s. Solución: schemas reales (`499c041`).
- Heredocs con escaping roto → contenido corrupto. Solución: fs_write directo.
- Renombrados circulares con notas de compatibilidad → prohibido; entregar versión final limpia.
- Cifra "45,000+ audios" errónea → canónica ~18,600.
- Push rejected por commits remotos nuevos → `git pull --rebase` antes de push.
- Residuos de "sermon" en 8+ archivos descubiertos tardíamente → grep exhaustivo tras CADA lote.

## 9. PRIMER PASO SUGERIDO DE LA NUEVA SESIÓN

Preguntar al mantenedor cuál de estas rutas arranca:
(a) generar scripts `gh repo create` para los 4 repos (F1.3-F1.5),
(b) construir el ejemplo preaching adulto ES 40-min (benchmark F2 + último example del corpus N1),
(c) crear el primer ejemplo de worship (vertical con cobertura cero),
(d) rellenar plantillas de géneros extra en LYRICS-GUIDELINES,
(e) esperar resolución de los Pendientes 1-2-3 (acciones del mantenedor en el mundo físico).

---

**Handoff cerrado. El estado del repo es 100% reproducible desde esta sola sesión si se lee VISION → ROADMAP → REVIEW-CHECKLIST antes de tocar código.**
