# ARCHITECTURE.md — Arquitectura Técnica
## Ritmo Fuego Celestial AI

**Versión:** 1.2.1
**Última actualización:** 2026-12-31
**Fuente de verdad:** VISION.md v1.3.1 (este documento deriva de ella y no la contradice)

---

## 1. Visión General

Ritmo Fuego Celestial AI se organiza en **5 piezas** — 4 micros construidos (4 con `health.json` en R2 `ok`; 3 con contenido de audio en MVP — worship, preaching, meditation; `ritmo-study` desplegable en F6.5, ADR 0004) + 1 shell — y **4 tipos de repositorios**. Cada micro es autónomo, extraíble y funcional por sí mismo. El contenido (audio, video, imagen) vive fuera del repo, en un Content Store externo (Cloudflare R2).

**Titular:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)
**Dominio oficial:** `https://ritmofuegocelestialai.com`

**Los 4 micros oficiales:**

| Micro | Vertical | Duración | Video |
|---|---|---|---|
| `ritmo-worship` | Música de adoración, 52 géneros | 2-5 min/track | ✅ (music video + lyric video) |
| `ritmo-preaching` | Predicaciones | 20-40 min | ❌ |
| `ritmo-meditation` | Meditaciones guiadas | 3-7 min | ❌ (fondo estático) |
| `ritmo-study` | Estudio expositivo + audio bíblico PD | 15-35 min/parte (series) | ❌ (sin video; audio + texto, ADR 0004) |

> Cuarto micro (ADR 0004): `ritmo-study` — vertical de contenido ya abierta; micro desplegable en F6.5. La arquitectura de tres micros desplegados + shell no cambia hasta esa fase.

---

## 2. Diagrama de Repositorios

```
┌─────────────────────────────────────────────────────────────┐
│ REPO PÚBLICO                                                │
│ ritmo-fuego-celestial-ai/                                   │
│ - micros/ (código de los 4 micros)                          │
│ - shared/i18n-global/ (publicado, solo idiomas aprobados)   │
│ - legal/ (contratos firmados)                               │
│ - docs/ (documentación, ADRs, ejemplos)                     │
│ - metadata.json de álbumes (referencias al content store)   │
│ Visibilidad: PÚBLICO · Ramas: main (PR-only)                │
└─────────────────────────────────────────────────────────────┘
        ▲
        │ commit SOLO metadata.json (sin binarios)
        │
┌─────────────────────────────────────────────────────────────┐
│ REPO DE PIPELINE (PRIVADO)                                  │
│ ritmo-fuego-celestial-ai-pipeline/                          │
│ - pipeline/worship/ · pipeline/preaching/                  │
│   pipeline/meditation/                                      │
│ - pipeline/audio/watermark.py  (ADR 0002 — fail-closed)     │
│ - pipeline/shared/ (compute-hashes, upload-r2, metadata,   │
│   track_state D1/SQLite)                                    │
│ - .github/workflows/ (publish-*.yml, validate-pipeline.yml) │
│ - secrets (R2, PUBLIC_REPO_TOKEN)                           │
│ Visibilidad: PRIVADO · Ramas: main                          │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ REPO MAESTRO STAGING (PRIVADO)                              │
│ ritmo-fuego-celestial-ai-staging/                           │
│ - shared/i18n-staging/ (consolidado, FUENTE CANÓNICA legal) │
│ Visibilidad: PRIVADO (solo mantenedor) · Ramas: main        │
└─────────────────────────────────────────────────────────────┘
        ▲
        │ sync aprobados (PR)
        │
┌─────────────────────────────────────────────────────────────┐
│ REPOS HIJOS STAGING (PRIVADOS, uno por idioma)              │
│ ritmo-fuego-celestial-ai-staging-{lang}/                    │
│ - {lang}.json (borrador del revisor, firma vía PR)          │
│ Visibilidad: PRIVADO (mantenedor + revisor de ese idioma)   │
└─────────────────────────────────────────────────────────────┘
```

**Regla:** el repo público jamás contiene lógica de pipeline, secrets ni borradores. Los flujos siempre apuntan hacia arriba: hijo → maestro → público.

---

## 3. Estructura de un Micro

```
micros/{micro}/
├── config.json        # rutas (repo_base, content_store_base, shared_i18n_base)
├── index.html         # entry point propio
├── styles.css         # CSS interno, sin imports globales
├── script.js          # JS interno, sin imports globales
├── engine.js          # motor de render propio
├── maintenance.js     # health check interno (solo su micro)
├── router.js          # navegación interna
# NOTA: los generadores NO viven en el micro. Viven en el repo pipeline
# (pipeline/worship/, pipeline/preaching/, pipeline/meditation/).
# El micro solo consume el contenido generado vía fetch a R2 + metadata.
├── i18n/              # 30 archivos JSON (UI del micro)
├── data/
│   ├── index.json     # índice liviano (~30 KB)
│   └── {categoría}/{álbum}/manifest.json  (~150 KB por álbum)
├── assets/
├── metadata.json      # AI disclosure, watermark_id, licencia
├── LICENSE-CONTENT.md
└── README.md          # cómo extraer y ejecutar el micro solo
```

La duplicación de código entre micros es el **precio deliberado de la independencia** (VISION §2.3, §3.3).

---

## 4. Flujo de Datos

### 4.1 Publicación de un Álbum

```
[1. workflow_dispatch en repo pipeline]
    inputs: album_id, version, genre, language
        ↓
[2. Pipeline genera contenido]
    audio:  TTS → WAV PCM crudo
    video:  Remotion/FFmpeg (solo worship)
    image:  portadas + fondos
    lyrics: letras + timestamps (solo worship)
        ↓
[3. WATERMARK (ADR 0002, fail-closed)]
    WAV crudo → watermark.py (AudioSeal, stdin/stdout)
    → WAV marcado → compresión MP3
    Si detect_confidence < 0.90: EXIT ≠ 0 → NO se publica
    preview-30s e instrumental se derivan del master YA marcado
        ↓
[4. Hashes]
    compute-hashes.js → sha256 separados: audio, video, image
        ↓
[5. Metadata]
    generate-metadata.js → metadata.json
    (version + hashes + watermark_id + changelog ≤ 10 entradas)
    Validado contra shared/contracts/metadata.schema.json (ajv)
        ↓
[6. Track state]
    track_state (D1/SQLite): registro por track
    → reintento continúa desde el último completado; idempotente
        ↓
[7. Upload a R2]
    r2_upload.py → audio/, video/, image/, lyrics/, metadata.json
        ↓
[8. Commit al repo público]
    SOLO metadata.json → micros/{micro}/data/{genre}/{album}/
        ↓
[9. CI valida]
    ci-global.yml: JSON válido, hashes formato sha256:[64 hex],
    watermark_id presente, ajv schemas
        ↓
[10. Micros cargan metadata + contenido desde R2]
    Los 4 micros reflejan el nuevo álbum vía fetch
```

### 4.2 Triple Capa de Salud (Degradación Elegante)

```
CAPA 1 — INTERNA (por micro):
    maintenance.js del micro hace fetch a SU health.json
CAPA 2 — GLOBAL (shell):
    engine.js del shell pingea en paralelo los 4 health_url
    (timeout 5 s; oculta micros caídos; mensaje si caen los 4)
CAPA 3 — EXTERNA:
    Monitor (UptimeRobot / Cloudflare) vigila al shell —
    el health check en cliente no puede avisar de su propia muerte
```

Escenario de degradación:

```
[Shell carga index.json]
        ↓
[Ping paralelo a 4 health_url]
    ├─ ritmo-worship/health.json    → timeout ❌
    ├─ ritmo-preaching/health.json   → 200 OK ✅
    └─ ritmo-meditation/health.json  → 200 OK ✅
        ↓
[Shell filtra: solo muestra preaching + meditation, sin error]
        ↓
[Health check periódico cada 30-60 s]
    └─ si worship responde de nuevo → reaparece solo
```

**Requisito técnico:** CORS del bucket R2 (origen del repo, GET/HEAD, sin credenciales) — tarea obligatoria de Fase 1. Sin CORS, todo el health check en cliente falla silenciosamente.

---

## 5. Content Store (Cloudflare R2)

### 5.1 Estructura

```
content-store/
├── ritmo-worship/
│   └── {categoría}/{álbum}/{idioma}/{track_id}/
│       ├── audio/ (master.mp3, preview-30s.mp3, instrumental.mp3)
│       ├── video/ (music-video.mp4, lyric-video.mp4)
│       ├── image/ (cover, artist, background, thumbnail)
│       ├── lyrics/
│       ├── metadata.json
│       ├── LICENSE-CONTENT.md
│       └── README.txt
├── ritmo-preaching/
│   └── {idioma}/{preaching_id}/
├── ritmo-meditation/
│   └── {idioma}/{meditation_id}/
└── ritmo-study/
    └── {idioma}/{study_id}/
```

**Regla de carpeta autónoma:** cada carpeta `{track_id}/` se puede copiar a otro repo, USB o Archive.org y funciona sola (VISION §3.2).

### 5.2 Backups

- **Primario:** Cloudflare R2 (egress gratis).
- **Backup frío:** Backblaze B2 (o Archive.org).
- **Backup local:** disco externo cifrado.

---

## 6. Contratos Entre Piezas

La única frontera entre shell, micros y content store es **HTTP + JSON**. Cero imports de código cruzados (VISION §2.6.2).

| Interacción | Mecanismo | Prohibido |
|---|---|---|
| Shell → micros | `fetch` a `health.json` + URLs de `index.json` | `import`, `<script src>` hacia `micros/` |
| Micro → shell | nada | importar código del shell o de otro micro |
| Micros → contenido | `fetch` a manifests y archivos de R2 (según `config.json`) | audio/video local en el repo |
| Micros → textos legales | `fetch` a `shared/i18n-global/*.json` | importar de `shared/` |
| Pipeline → público | commit de metadata.json vía token de menor privilegio | lógica de pipeline en el repo público |

Los contratos formales (JSON Schema, validados con ajv en CI) viven en `shared/contracts/`:

| Schema | Contrato |
|---|---|
| `metadata.schema.json` | metadata.json de álbum (incluye `watermark_id` determinista) |
| `manifest.schema.json` | manifest por álbum (tracks + hashes + watermark_id) |
| `index.schema.json` | index.json global y por micro |
| `health.schema.json` | health.json por micro |
| `config.schema.json` | config.json de micro y shell |
| `timeline.schema.json` | timeline de meditación (silencio ≥ 50%) |
| `preaching-timeline.schema.json` | timeline + capítulos de predica |

---

## 7. Tooling de Enforcement

| Herramienta | Qué hace | Dónde |
|-------------|----------|-------|
| **ESLint `no-restricted-imports`** | Bloquea imports entre micros Y shell↔micros, ambas direcciones (en CI desde S109) | `shared/tooling/eslint.config.mjs` |
| **Stylelint** | Prohíbe `@import` externo y exige prefijo por espacio en las variables CSS (`--rfc-shl-*`, `--rfc-wsh-*`, `--rfc-pre-*`, `--rfc-med-*`, `--rfc-stu-*`; en CI desde S109) | `shared/tooling/.stylelintrc.json` |
| **Dependency Cruiser** | Detecta acoplamiento entre espacios (shell/micros/shared); en CI desde S109 | `shared/tooling/dependency-cruiser.cjs` |
| **`package.json` + `package-lock.json` (raíz)** | Solo devDependencies de lint/aislamiento para CI (`eslint`, `stylelint`, `stylelint-config-standard`, `dependency-cruiser`); el sitio no tiene build | `/` |
| **`validate-micro.sh`** | Verifica archivos obligatorios + aislamiento por carpeta | `shared/tooling/` |
| **`validate-manifest.sh`** | Validación ajv de manifiestos (formato `watermark_id` incluido) | `shared/tooling/` |
| **CI `ci-global.yml`** | Lint, schemas, aislamiento, JSON — en cada push/PR | `.github/workflows/` |
| **`validate-sitemap.py`** | Sitemap ↔ hreflang de las 10 páginas | `shared/tooling/scripts/` |
| **`validate-jsonld.py`** | JSON-LD schema.org en las 10 páginas | `shared/tooling/scripts/` |
| **`validate-csp.py`** | CSP en `<meta http-equiv>` de las 11 páginas | `shared/tooling/scripts/` |
| **`validate-examples-index.yml`** | Idempotencia `EXAMPLES-INDEX.md` ↔ `docs/examples/` | `.github/workflows/` |
| **`validate-index.yml`** | Idempotencia `INDEX.md` ↔ `docs/handoffs/SESSION-*.md` | `.github/workflows/` |
| **`validate-legal-i18n.yml`** | JSON i18n global + `_meta.source` | `.github/workflows/` |
| **`validate-timelines.yml`** | Timelines de `docs/examples/**` | `.github/workflows/` |

---

## 8. Watermark y C2PA (defensa en profundidad)

1. **Watermark forense (AudioSeal, ADR 0002):** capa invisible, fail-closed, aplicada sobre WAV antes de MP3. Es la evidencia forense.
2. **Content Credentials (C2PA, ADR 0003):** capa visible y verificable por el usuario (manifiesto firmado embebido). Fail-open con alerta. Es la transparencia operativa.

Ambas se registran en `metadata.json` (`watermark_id` siempre; `c2pa_manifest_id` cuando aplique).

---

## 9. Glosario

| Término | Definición |
|---------|------------|
| **Micro** | Unidad autónoma de producto: `ritmo-worship`, `ritmo-preaching`, `ritmo-meditation`; `ritmo-study` desde F6.5 (ADR 0004) |
| **Shell** | Capa fina en la raíz: registro, routing y salud global. No es producto |
| **Content Store** | Cloudflare R2 para audio/video/imagen |
| **Manifiesto** | JSON que referencia contenido del content store |
| **Hash** | SHA-256 del conjunto de archivos de un tipo (audio, video, image) |
| **Health Check** | Ping a `health.json` para detectar disponibilidad |
| **Monitor externo** | Tercero que vigila al shell (3ª capa de salud) |
| **Degradación elegante** | Ocultar micros caídos, mostrar solo los disponibles |
| **Staging** | Repo privado con borradores previos a publicación |
| **TMS** | Translation Management System — **no se usa** (Git + PR; ver `docs/TRANSLATION.md`) |
| **Watermarking** | Marca imperceptible en audio (AudioSeal) |
| **C2PA** | Content Credentials: manifiesto criptográfico de origen |
| **Track state** | Estado por track (D1/SQLite) para workflows resumibles |
| **HITL** | Human-in-the-Loop |

---

**Versión:** 1.2.1
**Última actualización:** 2026-12-31
**Titular:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)
**Dominio oficial:** https://ritmofuegocelestialai.com
**Licencia del código:** MIT
**Licencia del contenido:** CC BY-NC-ND 4.0 + addendum anti-voz

---

## Micros — verticales (`micros/`)

### Estado actual
Cada vertical (`ritmo-meditation`, `ritmo-preaching`, `ritmo-study`, `ritmo-worship`)
es un micrositio autocontenido con estructura casi idéntica:

- `config.json`
- `data/index.json`
- `engine.js`
- `health.json`
- `i18n/{en,es,hi,pt,zh}.json`
- `index.html`, `index-en.html`
- `LICENSE-CONTENT.md`
- `maintenance.js`
- `metadata.json`
- `README.md`
- `router.js`
- `script.js`
- `styles.css`

`ritmo-preaching` añade `transcript-engine.js`.

### Decisión
Se mantiene la **duplicación por vertical** (no se extrae `_shared/`) porque:

1. Cada vertical evoluciona su `engine.js` y `styles.css` de forma independiente
   (p. ej. `transcript-engine.js` solo en preaching).
2. El despliegue es por micrositio (GitHub Pages + CNAME), no monolítico.
3. El coste de un paquete compartido (`_shared/`) supera el beneficio mientras
   las divergencias sean pequeñas pero reales.

### Revisión
Revisar esta decisión si:
- Dos o más verticales convergen en `engine.js`/`styles.css` idénticos.
- Se añade una quinta vertical.
- Se introduce un build step (bundler) en el repo.

Fecha: 2026-12-21

---

## i18n — canonicidad

Tres ubicaciones de textos i18n:

| Ubicación | Rol | Idiomas | Fuente de verdad |
|---|---|---|---|
| `shared/i18n-global/` | Textos globales (legal, UI del shell) | 5 (es, en, pt, zh, hi) | ✅ **Global** |
| `micros/*/i18n/` | Textos por micro | 5 cada uno | Derivado de `shared/i18n-global/` |
| `i18n/` raíz | Legacy del shell | 2 (es, en) | ⚠️ **Legacy** — no es global |

**Regla:** `shared/i18n-global/` es la fuente de verdad global. `i18n/` raíz se conserva como legacy del shell (solo en, es); no se usa para textos globales nuevos.

---

