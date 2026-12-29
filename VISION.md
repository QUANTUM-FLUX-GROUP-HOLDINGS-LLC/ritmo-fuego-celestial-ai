# VISION.md — Ritmo Fuego Celestial AI

## 1. Propósito y Misión

### 1.1 Qué es este repositorio
Ritmo Fuego Celestial AI es un repositorio de contenido cristiano **100% generado por inteligencia artificial**, disponible en **30 idiomas** (meta F6; hoy **es/en** en UI, 5 idiomas core en F4) y organizado en **cuatro micros construidos** (worship, preaching, meditation, study — tres desplegados en MVP, `ritmo-study` desplegable en F6.5) tras un **shell global**:

- **`ritmo-worship`**: música de adoración en **52 géneros** (Afrobeats, Trap, Bachata, Gospel, etc.)
- **`ritmo-preaching`**: predicaciones de **20-40 minutos** en 30 idiomas
- **`ritmo-meditation`**: meditaciones guiadas de **3-7 minutos** con voz suave y silencios, para reflexión y descanso
- **`ritmo-study`**: estudio teológico expositivo en series + audio bíblico de dominio público (ADR 0004; micro construido S107, desplegable en F6.5)

### 1.2 Misión
"La AI trabajando para el Reino de Dios."

El repositorio es **gratuito, descargable y compartible**. Se sostiene únicamente con **donaciones voluntarias**. No hay venta, no hay suscripción, no hay lucro.

### 1.3 Transparencia radical
El nombre del repositorio incluye **"AI"** de forma visible. Cada track, predicación y meditación lleva un **badge "AI"** y metadatos que declaran:
- `synthetic_voice: true`
- `ai_disclosure: "100% AI-generated"`
- `source_voice_owner: Ritmo Fuego Celestial AI LLC`

La voz original es humana (cedida por su titular mediante `legal/contracts/VOICE-CESSION-CONTRACT.md`), pero todo el output final es sintético, traducido y adaptado por IA.

### 1.4 Analogía del Papa en latín
El modelo mental del producto es la analogía del Papa hablando en latín: la voz original (latín) es la fuente de autoridad; la IA traduce y adapta a cada idioma sin que el fiel sienta que "le cambiaron la voz". El mensaje es el mismo, adaptado a la lengua y cultura de cada usuario.

---

## 2. Arquitectura: Tres Micros Independientes + Un Shell

### 2.1 Principio Rector
El repositorio se organiza en **cuatro piezas**: **cuatro micros construidos** (worship, preaching, meditation, study — tres desplegados en MVP, `ritmo-study` en F6.5) y **un shell global**.

| Micro | Propósito | Tono | Duración | Identidad visual |
|-------|-----------|------|----------|------------------|
| `ritmo-worship` | Adoración, expresión | Agresivo, energético, melódico | 2-5 min por track | Dark theme, acentos fuego |
| `ritmo-preaching` | Enseñanza, discipulado | Sobrio, claro, didáctico | 20-40 min | Neutros cálidos, lectura cómoda |
| `ritmo-meditation` | Reflexión, descanso | Calmado, lento, contemplativo | 3-7 min | Minimalista, tonos fríos, fade suave |
| `ritmo-study` | Estudio expositivo en series + audio bíblico PD | Docente, denso, serio | 15-35 min por parte (series multi-parte) | A definir — identidad visual propia (ADR 0004) |

> **Cuarta vertical (ADR 0004):** `ritmo-study` — estudio teológico expositivo + audio bíblico de dominio público (regla dura §4 del ADR). Vertical de contenido abierta (suelo + ejemplos es/en); micro desplegable en F6.5 (ROADMAP). La arquitectura de tres micros + shell vigente no cambia hasta esa fase.

El shell **no es un producto**: es una capa fina de descubrimiento y salud global (ver §2.6).

Cada micro es una **unidad autónoma, extraíble y funcional por sí misma**, con identidad visual, tono, duración y experiencia de usuario propias. Cada micro contiene TODO su código, estilos, engines, assets, datos, i18n y licencias internamente.

### 2.2 Estructura de Cada Micro

```
micros/{micro}/
├── config.json        # rutas (repo_base, content_store_base, shared_i18n_base)
├── index.html         # entry point propio (es)
├── index-en.html      # página estática en inglés (S119)
├── styles.css         # CSS interno, sin imports globales
├── script.js          # JS interno, sin imports globales
├── engine.js          # motor de render propio
├── maintenance.js     # motor de mantenimiento propio
├── router.js          # navegación interna
├── health.json        # health estático (status, versión, last_check) — se sube al bucket en F1.2
├── i18n/              # 30 archivos JSON (UI del micro); hoy es/en
├── data/              # catálogo de contenido
│   ├── index.json     # índice liviano
│   └── {categoría}/{álbum}/manifest.json
├── metadata.json      # AI disclosure, watermark_id, licencia
├── LICENSE-CONTENT.md # CC BY-NC-ND + addendum anti-voz
└── README.md          # cómo extraer y ejecutar el micro solo
> **Nota:** el `generator/` **no vive en el micro** — vive en el repo pipeline (`ritmo-fuego-celestial-ai-pipeline`, §7.1). El micro solo consume el contenido generado vía `data/index.json` + fetch. No hay `assets/` en el micro (los assets visuales están en `docs/brand-assets/` y el content store externo). `ritmo-preaching` añade `transcript-engine.js` (delta).

### 2.3 Prohibiciones Absolutas (dentro del espacio micro)

Estas prohibiciones se aplican **al interior de cada micro** y a las relaciones **entre micros y con el shell**. El shell global tiene su propio régimen (§2.6).

- ❌ PROHIBIDO que un micro importe código de runtime de otro micro, de `shared/` o de la raíz del repo (espacio shell).
- ❌ PROHIBIDO compartir dependencias npm en runtime entre micros.
- ❌ PROHIBIDO que un micro dependa de `data/` o `assets/` de otro micro.
- ❌ PROHIBIDO compartir identidad visual entre micros.
- ❌ PROHIBIDO usar variables CSS globales que afecten a múltiples micros.

**Nota sobre los nombres:** `engine.js`, `maintenance.js` o `script.js` pueden existir simultáneamente en la raíz (shell) y dentro de un micro. No son el mismo archivo ni comparten una sola línea de código. La igualdad de nombre no implica dependencia; la regla es de **espacio**, no de nombre.

### 2.4 Criterio de Aceptación de un Micro
Un micro está bien diseñado si:
1. Se puede copiar su carpeta a un repositorio nuevo.
2. Funciona sin tocar `shared/`, la raíz del repo ni otros micros.
3. Su `README.md` explica cómo extraerlo y ejecutarlo solo.
4. No importa código de runtime de otro micro, de `shared/` ni del shell.
5. Su identidad visual es completamente propia.
6. Funciona con el shell eliminado y con el shell presente, sin cambios de código.

### 2.5 Regla de "Solo Cambia la Ruta"
Al extraer un micro, **lo ÚNICO que cambia es su `config.json`**:

```json
{
  "micro": "ritmo-worship",
  "repo_base": "https://.../micros/ritmo-worship/",
  "content_store_base": "https://content.../ritmo-worship/",
  "shared_i18n_base": "https://.../shared/i18n-global/"
}
```

El código (engine.js, script.js, styles.css, generator/) no cambia. Solo cambia config.json. Todas las URLs se construyen a partir de config.json, nunca hardcodeadas.

### 2.6 El Shell: Cuarta Pieza, Régimen Propio

| Pieza | Espacio | ¿Producto? | ¿Extraíble? |
|-------|---------|------------|-------------|
| `ritmo-worship` | `micros/ritmo-worship/` | Sí | Sí, autosuficiente |
| `ritmo-preaching` | `micros/ritmo-preaching/` | Sí | Sí, autosuficiente |
| `ritmo-meditation` | `micros/ritmo-meditation/` | Sí | Sí, autosuficiente |
| **Shell** | `/` (raíz) | **No** | No aplica; no es unidad de producto |

#### 2.6.1 Responsabilidades del shell (cerradas por lista)

1. Cargar `index.json` (registro de micros + `health_url`).
2. Enrutar al micro seleccionado (redirección por URL, sin lógica de producto).
3. Ping en paralelo a `health_url` con timeout de 5 s.
4. Ocultar micros caídos y mostrar mensaje global de mantenimiento (`i18n/` del shell).
5. Repetir el health check cada 30-60 s para detectar recuperación.

**Fuera de lista, fuera del shell.** Cualquier funcionalidad de reproducción, filtros, favoritos, transcripción, timer o UI de contenido pertenece al micro.

#### 2.6.2 Contrato de aislamiento shell ↔ micros

La única frontera permitida entre shell y micros es **HTTP + JSON**:

- El shell **jamás importa** código de un micro (`import`, `<script src>` hacia `micros/`).
- Ningún micro **jamás importa** código del shell.
- Comunicación = fetch de JSON declarado en `index.json` y `config.json`. Nada más.
- El shell puede caer entero; los 3 micros siguen funcionando (son extraíbles y autónomos).
- Un micro puede caer; el shell sigue sirviendo los demás.

#### 2.6.3 Archivos del shell (espacio raíz)

```
/                        ← ESPACIO SHELL
├── index.html           ← enruta, no renderiza producto
├── styles.css           ← estilos SOLO del shell (neutral, placeholder)
├── script.js            ← lógica SOLO del shell (routing + render de lista)
├── engine.js            ← capa de salud GLOBAL (pings, timeouts, ocultar caídos)
├── maintenance.js       ← health check periódico + mensaje de mantenimiento
├── index.json           ← registro de micros + health_url por micro
├── config.json          ← repo_base + content_store_base
├── en/index.html        ← shell en inglés (S118)
├── 404.html             ← página no encontrada propia (S122)
├── sitemap.xml          ← 10 URLs con hreflang (S120)
├── robots.txt           ← Allow / + Sitemap (S120)
└── i18n/                ← SOLO shell: título, error global, msg. mantenimiento Más los archivos SEO/seguridad S118-S124 (ver ROADMAP F3.4b): en/index.html, 404.html, sitemap.xml, robots.txt, JSON-LD y CSP en las 11 páginas.

#### 2.6.4 Criterio de aceptación del shell

1. Borrar la carpeta `micros/` no rompe el shell (muestra lista vacía o mensaje, sin excepciones JS).
2. Borrar todos los archivos de la raíz no rompe ningún micro servido directamente.
3. Ninguna línea de un archivo de micro referencia `../` ni la raíz (verificado por ESLint `no-restricted-imports`).
4. Ningún archivo de la raíz referencia archivos internos de un micro más allá de las URLs declaradas en `index.json`.
5. Con los 3 micros caídos, el shell muestra el mensaje de mantenimiento traducido, no un error.

### 2.7 Tooling compartido: `shared/` no ejecutable en runtime

`shared/` contiene **contratos (JSON Schema) y tooling de build/CI**. Es la única pieza que los micros pueden *referenciar* (sus contratos) pero jamás *importar* en runtime. Las herramientas ejecutables (`validate-micro.sh`, ESLint, Stylelint, dependency-cruiser) corren en CI, nunca en el navegador del usuario.

---

## 3. Generador de Contenido por Micro (Carpeta Autónoma)

### 3.1 Lección del Repo Anterior
El repo anterior colapsó porque el generador de video creaba una carpeta con todo (audio, video, letras, imagen), pero el código del generador se mezcló entre micros y fue imposible separar.

**Regla de oro: "Lo que el generador crea junto, debe poder separarse junto."**

### 3.2 Carpeta Generada por Track

```
content-store/{micro}/{categoría}/{álbum}/{idioma}/{track_id}/
├── audio/
│   ├── master.mp3              # hashes.audio
│   ├── preview-30s.mp3         # hashes.audio
│   └── instrumental.mp3        # hashes.audio
├── video/                      # solo ritmo-worship
│   ├── music-video.mp4         # hashes.video
│   └── lyric-video.mp4         # hashes.video
├── image/
│   ├── cover.jpg               # hashes.image
│   ├── artist.jpg              # hashes.image
│   ├── background.jpg          # hashes.image
│   └── thumbnail.jpg           # hashes.image (NO en hashes.video)
├── lyrics/                     # solo ritmo-worship
├── metadata.json
├── LICENSE-CONTENT.md
└── README.md
```

**Regla:** esta carpeta se puede copiar a otro repo, a un USB, o a Archive.org, y funciona sola.

### 3.3 Generador en el Repo Pipeline (no en el micro)
El generador **vive en el repo pipeline** (`ritmo-fuego-celestial-ai-pipeline`, §7.1), no en los micros. Cada micro **consume** el contenido generado vía manifiestos (`data/index.json` + fetch al content store). La duplicación de código entre micros aplica al **runtime** (`engine.js`, `styles.css`, `script.js`), no al generador. El pipeline es **mixto JS + Python**: orquestación/generación en JS, watermark (AudioSeal/torch) y R2 upload (boto3) en Python, con contrato stdin/stdout entre ambos (ADR pendiente, ROADMAP F2.4).

### 3.4 Video con Plantillas (Remotion/FFmpeg)
El video-engine.js usa plantillas con Remotion/FFmpeg, no IA generativa de video. Es más barato, más rápido, más controlable, y coherente con el modelo gratis + donación.

---

## 4. Separación: Repo de Código vs. Content Store

### 4.1 Principio Rector
El repositorio Git contiene SOLO código, contratos, metadatos y tooling. El contenido de audio vive FUERA del repo, en un Content Store separado, referenciado por URL desde los manifiestos JSON.

### 4.2 Justificación — Catálogo canónico
- `ritmo-worship`: 52 géneros x 10 canciones x 30 idiomas ≈ **15,600 audios**.
- `ritmo-preaching`: ~1,500 audios.
- `ritmo-meditation`: ~1,500 audios.
- **Total estimado: ~18,600 audios, ~100-150 GB.**

> Cifra canónica: **~18,600**. Toda otra cifra de catálogo en cualquier documento es un error de drift. Git no está diseñado para binarios de este volumen.

### 4.3 Prohibiciones Absolutas
- ❌ PROHIBIDO subir archivos de audio/video/imagen pesados al repo Git.
- ❌ PROHIBIDO usar Git LFS para audio.
- ❌ PROHIBIDO que un micro dependa de audio local dentro del repo.

### 4.4 Content Store
- **Primario:** Cloudflare R2 (egress gratis).
- **Backup frío:** Backblaze B2 o Archive.org.
- **Backup local:** Disco externo cifrado.

### 4.5 Manifiestos Fragmentados: Índice + Manifiesto por Álbum
- `index.json` (liviano, ~30 KB): lista de géneros y álbumes.
- `manifest.json` por álbum (~150 KB): detalle de los tracks de ese álbum.
- ❌ PROHIBIDO un manifiesto global único (sería 50-100 MB).
- **Control de crecimiento:** el `changelog` de cada manifest se recorta a las últimas N entradas (N = 10 por defecto, `trim-changelog.js`). El historial completo vive en git history, no en el JSON.

### 4.6 Hashes Separados por Tipo de Contenido

| Hash | Archivos incluidos | Cargado por |
|------|--------------------|-------------|
| `hashes.audio` | master.mp3, preview-30s.mp3, instrumental.mp3 | Reproductor de audio |
| `hashes.video` | music-video.mp4, lyric-video.mp4 (**solo worship**) | Reproductor de video |
| `hashes.image` | cover.jpg, artist.jpg, background.jpg, thumbnail.jpg | UI de lista, portada, fondo |

**Reglas:**
- Todo lo que es audio va en `hashes.audio`. Sin excepciones.
- `thumbnail.jpg` va en `hashes.image`, NO en `hashes.video`.
- No hay hashes separados (`hashes.preview`, `hashes.instrumental`, `hashes.thumbnail`).

### 4.7 Cálculo de Hashes en el Pipeline
Los hashes se calculan en el pipeline de publicación, no en el CI del repo. El CI del repo solo valida formato (`sha256:[64 hex]`) y existencia.


---

## 5. Degradación Elegante: Health Check por Micro

### 5.1 Principio Rector
Si un micro falla, el shell lo detecta, oculta su URL y muestra solo los micros disponibles. El usuario nunca ve un error por micro individual.

### 5.2 Escenarios
- `ritmo-worship` falla → se muestran `ritmo-preaching` y `ritmo-meditation`.
- `ritmo-preaching` falla → se muestran `ritmo-worship` y `ritmo-meditation`.
- Los micros desplegados fallan (hoy 3 en MVP; 4 cuando study se despliegue en F6.5) → mensaje global de mantenimiento.
- Un micro se recupera → aparece automáticamente en el próximo ciclo de health check (30-60 s). No existe "recuperación automática < 60 s" garantizada: es re-detección, no autocuración.

### 5.3 Implementación
- Cada micro publica un `health.json` en su content store.
- El shell hace ping a cada `health_url` en paralelo (timeout 5 s).
- Si responde 200 en < 5 s → micro visible.
- Health check periódico cada 30-60 s para detectar recuperación.
- **Triple capa de salud:** health check en cliente (sin backend) + cron `scheduled-healthcheck.yml` + monitor externo gratuito (UptimeRobot o Cloudflare Health Checks). El health check en cliente NO puede avisar de su propia muerte; el monitor externo vigila al shell.
- **Requisito técnico:** CORS. Los pings `fetch()` cruzan orígenes (repo ↔ content store). La configuración CORS del bucket R2 es tarea obligatoria de la Fase 1, no opcional.

### 5.4 Doble Capa de Salud (código)
- **Capa global (espacio shell):** `engine.js` y `maintenance.js` de la raíz prueban los 3 micros vía `health_url`.
- **Capa interna (espacio micro):** `engine.js` y `maintenance.js` de cada micro prueban solo su micro.

Son implementaciones distintas que **no comparten código** (regla §2.6.2). Se comunican solo por HTTP/URL.

### 5.5 Health Check Estático + Dinámico
- **Estático en el content store:** `health.json` se actualiza en el deploy. Confirma que el deploy pasó, no que el servicio esté vivo.
- **Dinámico en el cliente:** el engine interno calcula el estado real en cada check. Es la señal de verdad.

---

## 6. Traducción: UI por Micro + Textos Legales Globales

### 6.1 Dos Tipos de Textos
- **Texto de UI del micro:** vive en `micros/{micro}/i18n/`. Propio del micro.
- **Texto legal global:** vive en `shared/i18n-global/`. Idéntico en los 3 micros (disclaimer AI, licencia, aviso de voz, donaciones, addendum anti-voz).

### 6.3 Flujo de Actualización
1. Mantenedor edita `shared/i18n-global/es.json` (solo español).
2. TMS (Locize) detecta el cambio y marca 29 idiomas como pendientes.
3. TMS traduce (IA + revisión humana).
4. Revisor firma (lingüística + doctrinal) vía PR al repo hijo staging.
5. Consolidación al repo maestro staging (fuente canónica).
6. Sync maestro → público; los 3 micros cargan el JSON actualizado vía fetch.

### 6.4 Tres Niveles de Traducción Legal

| Nivel | Idiomas | Método | Revisor | Aprobación |
|-------|---------|--------|---------|------------|
| 1 — Contratado | es, en, pt, zh, hi | IA + contratado | Profesional | Firma + contract_ref |
| 2 — Voluntario | ar, fr, ru, ja, de | IA + voluntario | Comunidad | Firma + maintainer_approval |
| 3 — IA only | 20 restantes | IA + muestreo | Muestreo ≥ 5% | No |

### 6.5 Contratos por Nivel
- **Contrato marco (Nivel 1):** `legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md` — incluye checkpoint doctrinal (doble firma).
- **Anexos (5):** `legal/contracts/annexes/{SPANISH,ENGLISH,PORTUGUESE,CHINESE,HINDI}-APPENDIX.md`.
- **Nivel 2:** `legal/volunteer-agreements/LEVEL-2-VOLUNTEER-AGREEMENT.md` (ar, fr, ru, ja, de).
- Firmas PDF: **fuera del repo**, referenciadas por hash en `legal/contracts/signatures/README.md` — el directorio está vacío por diseño (S2026-12-21, ROADMAP F0.1).
- Metadata `_meta` incluye `contract_ref` + `anexo_ref`.

### 6.6 Confidencialidad
El contrato marco incluye **cláusula 6 de confidencialidad**: el revisor no puede filtrar borradores antes de la publicación oficial.

### 6.7 Staging en Repo Privado Separado
- **Repo público:** solo contenido publicado (`status: "published"`).
- **Repo privado maestro:** consolidación de aprobados (solo mantenedor). **Fuente de verdad canónica de los textos legales** — si el TMS desaparece o sube precios, el maestro contiene todo lo aprobado con firma.
- **Repos privados hijos:** uno por idioma (revisor de ese idioma).

**Regla:** el TMS es herramienta, no archivo. Todo texto legal aprobado se exporta y consolida en el repo maestro. Ningún `contract_ref` apunta solo al TMS.

### 6.8 Permisos Granulares por Rol

| Rol | Repo maestro | Repo de su idioma | Repo de otros idiomas |
|-----|--------------|------------------|------------------------|
| Mantenedor | Admin | Admin | Admin |
| Revisor Nivel 1 | Sin acceso | Write | Sin acceso |
| Revisor Nivel 2 | Sin acceso | Write | Sin acceso |
| Resto del equipo | Sin acceso | Sin acceso | Sin acceso |

### 6.9 Consolidación en el Maestro (No Submódulos)
El repo maestro consolida **copias reales** de los archivos aprobados vía GitHub Action. Sin submódulos.

### 6.10 Una Sola Rama `main` + PR-only
En todos los repos solo existe `main`, **y todo cambio entra por Pull Request** (branch protection con required checks). Los revisores nunca pushean directo a `main` de sus repos hijos; el merge lo ejecuta el mantenedor, dando trazabilidad firmada de cada aprobación.

### 6.11 Canonicidad Documental
Una sola versión vigente por documento. Versiones muertas se archivan en `docs/history/`; nunca conviven dos "vigentes". Los nombres de archivo son en inglés; la vertical de predicación es PREACHING (prohibido "SERMON" en nombres de archivo).

---

## 7. Arquitectura de 4 Repos

| Repo | Visibilidad | Ramas | Secrets | Propósito |
|------|-------------|-------|---------|-----------|
| `ritmo-fuego-celestial-ai` | Público | main (PR-only) | Ninguno | Contenido publicado, código de micros y shell |
| `...-pipeline` | Privado | main (PR-only) | R2 + PUBLIC_REPO_TOKEN | Generación, hashes, upload, commit metadata |
| `...-staging` (maestro) | Privado | main (PR-only) | MASTER_STAGING_TOKEN | Consolidación de aprobados (canónico) |
| `...-staging-{lang}` (hijos) | Privado | main (PR-only) | MASTER_STAGING_TOKEN | Revisión por idioma |

### 7.1 Repo de Pipeline (Privado)
Contiene:
- `pipeline/` (lógica de generación: `audio/watermark.py`, `audio/c2pa.py`, `audio/derive.py`, `shared/track-state.js`, `shared/r2_upload.py`, `tests/audio/test_benchmark_40min.py` — mixto JS + Python)
- `.github/workflows/` (workflows de publicación)
- `config/` (géneros, idiomas, `watermark.json`)
- Secrets (R2, PUBLIC_REPO_TOKEN)

**Prohibido:** que el repo público contenga lógica de pipeline o secrets.

### 7.2 Workflows por Tipo de Contenido

| Workflow | Tipo | Timeout | Video | Transcripción | Duración |
|----------|------|---------|-------|---------------|----------|
| `publish-worship.yml` | Música | 60 min | ✅ | ❌ | 2-5 min |
| `publish-preaching.yml` | Predicación | 90 min | ❌ | ✅ | 20-40 min |
| `publish-meditation.yml` | Meditación | 30 min | ❌ | ✅ (timeline) | 3-7 min |

**Regla:** un workflow por tipo. Prohibido workflow unificado con `content_type`.

**Resumibilidad:** cada workflow persiste su progreso por track (estado en D1/SQLite, `track_state`). Un fallo a mitad de álbum se reintoma desde el último track completado, no desde cero. Idempotencia: re-ejecutar un track ya publicado es no-op.

---

## 8. Pipeline en GitHub Actions (MVP)

### 8.1 Principio Rector
El pipeline de publicación corre en GitHub Actions durante el MVP. Sin infraestructura propia. Secrets gestionados por GitHub. Logs auditables.

### 8.2 Secrets Necesarios
- `R2_ACCOUNT_ID`
- `R2_ACCESS_KEY_ID`
- `R2_SECRET_ACCESS_KEY`
- `R2_BUCKET`
- `PUBLIC_REPO_TOKEN`

### 8.3 Flujo del Workflow
1. `workflow_dispatch` con inputs (album_id, version, genre, language).
2. Generación de contenido (WAV PCM crudo, video, image, lyrics).
3. Watermarking forense del audio (ver §9.1) — fail-closed, sobre WAV crudo ANTES de compresión MP3.
4. Compresión MP3 + derivados (`preview-30s`, `instrumental`) del master YA marcado.
5. Cálculo de hashes (`compute-hashes.js`) — después del watermark, para que el hash corresponda al MP3 final marcado.
6. Generación de `metadata.json` (con `watermark_id` en el 100%).
7. Upload al content store (R2).
8. Commit de metadata.json al repo público.
9. Notificación de éxito/fallo.

### 8.4 Límites y Migración
- Free: 2,000 min/mes. Pro: 3,000 min/mes.
- 1 álbum ≈ 10-30 min de Actions.
- **Criterio de migración unificado:** migrar a servidor propio cuando el uso mensual supere **el 80% de la cuota** (1,600 min/mes en Free) o se necesite paralelismo/GPU. Este criterio reemplaza cualquier mención anterior a "3,000 min/año".
- **Benchmark obligatorio (F2.0):** antes de comprometer la Fase 2, correr el peor caso real — preaching de 40 min con torch cold-start — dentro del timeout de 90 min. No publicar timeouts sin medir.

### 8.5 Validación de Pipeline: Solo Código
El workflow `validate-pipeline.yml` valida solo código (lint, tests, build). No valida secrets (riesgo de exposición en logs).

### 8.6 Coverage Global
- MVP: 80% global. Escala: 90% global.
- Umbral en `package.json` (`coverageThreshold.global`), en el repo de pipeline.
- Excluye configuración, migraciones, tests, node_modules, `*.config.js`.

### 8.7 Tests con Mocks
- R2: mock de `@aws-sdk/client-s3`.
- GitHub API: mock de `@octokit/rest`.
- TTS: mock con metadata variable según input.
- Remotion/FFmpeg: mock de render.
- Watermark: mock del paso Python para tests Node rápidos; los tests reales de AudioSeal corren solo en el workflow de publish y CI nocturno.
- Sin secrets en CI. Sin tocar R2 real ni repo público real.
- `text_length` es parte de la validación; límite máximo de texto: 10,000 caracteres (mismo para los 3 tipos en MVP).

---

## 9. Seguridad y Protección de Voz

### 9.1 Watermarking Forense
- **AudioSeal (Meta AI):** MIT, open source. **Runtime Python/torch, no Node.**
- Cada render de audio lleva watermark imperceptible.
- `watermark_id` en metadata.json: determinista (micro + album + track + idioma + versión), presente en el 100% de los tracks publicados (validado en CI).
- Umbral de detección ≥ 0.90, configurado en `config/watermark.json`, no hardcodeado.
- Detecta deepfakes y extracción no autorizada de voz.

**Fail-closed (ADR 0002):** el watermark se aplica sobre WAV PCM crudo ANTES de la compresión MP3, como paso dedicado del workflow (setup-python + torch), invocado desde Node como subproceso. Si el paso de watermark falla, el track no se publica. **No existe ruta de publicación con audio sin marcar.** Derivados (`preview-30s`, `instrumental`) se generan del master YA marcado.

**Complemento (ADR 0003):** C2PA Content Credentials — manifiesto criptográfico firmado embebido en cada archivo, unificando "watermark + badge" y satisfaciendo el Art. 50 con etiquetado machine-readable. C2PA implementado en F2.0 (fail-open con alerta); validación oficial en F0.4 — **no bloqueante para F2.0**, objetivo antes de F5 (ROADMAP v1.19.0, F0.4).

### 9.2 Licencias
- **Código:** MIT (`LICENSE`) — © Ritmo Fuego Celestial AI LLC.
- **Contenido:** CC BY-NC-ND 4.0 + addendum anti-extracción de voz (`LICENSE-CONTENT.md`).
- **Voz:** propiedad de Ritmo Fuego Celestial AI LLC, cedida con consentimiento documentado (`VOICE-CESSION-CONTRACT.md`).
- **Prohibición explícita:** extracción, clonación o uso para entrenamiento de modelos de IA sin autorización.

### 9.3 Seguridad del Repositorio
- Branch protection + required checks (PR-only en todos los repos).
- Secret scanning + push protection.
- Dependabot / SCA.
- `SECURITY.md` para reportar vulnerabilidades.
- Least-privilege `GITHUB_TOKEN`.
- CSP con lista cerrada de orígenes permitidos (repo, content store R2, CDN i18n) — implementada en las 11 páginas (S124), validada por validate-csp.py en ci-global.

### 9.4 Transparencia AI (Cumplimiento Legal)
- Badge "AI" visible en UI (no ocultable).
- Metadatos `synthetic_voice: true`, `ai_disclosure: "100% AI-generated"`.
- `README.txt` en cada descarga declarando origen AI (template: `docs/README-DOWNLOAD-template.txt`).
- Cumplimiento del **Artículo 50 del EU AI Act** (machine-readable + perceptible).

### 9.5 Revisión Teológica por Idioma
El contenido doctrinal traducido por IA puede introducir errores de matiz teológico invisibles para un lingüista pero graves para la comunidad. Cada idioma Nivel 1 y Nivel 2 incluye **checkpoint de revisión teológica** además de la lingüística, con checklists por vertical (`legal/checklists/{preaching,meditation,worship,study}-v1.md`). El badge "AI" es transparencia, no escudo doctrinal. Nivel 3: muestreo doctrinal periódico ≥ 5% de tracks.

---

## 10. Modelo Gratis + Donación

### 10.1 Principio
El repositorio es gratuito, descargable y compartible. Se sostiene con donaciones voluntarias. No hay venta, no hay suscripción, no hay lucro.

### 10.2 Obligaciones Legales Que SIGUEN Aplicando
- Licencia explícita (CC BY-NC-ND + addendum anti-voz).
- Donaciones ≠ venta: comunicación clara, sin beneficios exclusivos.
- Transparencia AI: badge + metadatos + README por descarga.
- Watermarking forense: protege la voz de deepfakes.
- Fiscalidad de donaciones: consultar a contador en la jurisdicción.

### 10.3 Plataformas de Donación
- Ko-fi o Buy Me a Coffee (0% o bajo fee).
- Sin facturación de servicio.
- Sin condicionar la descarga a la donación.

---

## 11. Criterios de Aceptación Globales

1. **Cuatro piezas:** 4 micros construidos (worship, preaching, meditation, study — 4 desplegados (study incluido; health en R2 `ok`)) + 1 shell con régimen propio (§2.6).
2. **Micros independientes:** cada micro se extrae y funciona solo.
3. **Solo cambia la ruta:** al extraer, solo se edita `config.json`.
4. **Aislamiento por espacios:** las prohibiciones rigen el espacio micro y sus fronteras; los nombres de archivo no son la regla.
5. **Frontera shell↔micro:** solo fetch de JSON por HTTP; cero imports cruzados en ambas direcciones.
6. **Repo liviano:** < 50 MB (solo código y metadatos); changelog de manifests recortado.
7. **Content store externo:** audio/video/imagen fuera del repo.
8. **Manifiestos fragmentados:** index + manifiesto por álbum.
9. **Hashes separados:** audio, video (solo worship), image.
10. **Degradación elegante:** si un micro falla, se oculta; los demás siguen.
11. **Triple capa de salud:** interna del micro, global del shell, monitor externo + cron.
12. **CORS como requisito:** la configuración del content store es tarea de Fase 1.
13. **Traducción UI/legal separada:** UI por micro, legal global.
14. **3 niveles de traducción legal:** contratado (5), voluntario (5), IA only (20, muestreo ≥ 5%).
15. **Contrato marco + anexos:** 1 contrato, 5 anexos; acuerdo voluntario para Nivel 2.
16. **Confidencialidad:** cláusula 6 en contrato marco.
17. **Revisión teológica por idioma:** checkpoint explícito en Niveles 1 y 2, con checklists por vertical.
18. **Staging en repo privado:** borradores no visibles al público.
19. **Maestro = fuente canónica:** el repo maestro staging es el archivo de verdad legal; el TMS es herramienta desechable.
20. **Permisos granulares:** cada revisor ve solo su idioma.
21. **Consolidación en maestro:** copias reales, no submódulos.
22. **Una sola rama `main` con PR-only:** en público, maestro e hijos.
23. **4 repos:** público, pipeline (privado), maestro staging (privado), hijos staging (privados).
24. **Pipeline en GitHub Actions:** MVP sin infraestructura propia.
25. **Workflow por tipo:** worship, preaching, meditation; resumibles por track (estado en D1).
26. **Validación solo de código:** lint, tests, build (no secrets).
27. **Coverage global:** 80% MVP, 90% escala.
28. **Tests con mocks:** sin secrets, sin R2 real, sin repo público real.
29. **Límite de texto:** 10,000 caracteres (mismo para los 3 tipos en MVP).
30. **Watermarking forense:** AudioSeal en cada render, antes de compresión lossy, vía paso Python dedicado, fail-closed; complementado con C2PA (ADR 0003).
31. **Transparencia AI:** badge + metadatos + README por descarga.

---

## 12. Glosario

| Término | Definición |
|---------|------------|
| **Micro** | Unidad autónoma de producto (`ritmo-worship`, `ritmo-preaching`, `ritmo-meditation`, `ritmo-study`) — 4 construidos, 4 desplegados (study incluido; health en R2 `ok`) |
| **Shell** | Capa fina en la raíz: registro, routing y salud global. No es producto ni comparte código con los micros |
| **Espacio micro / espacio shell** | Fronteras de aislamiento (§2.3 rige el micro; §2.6 rige el shell) |
| **Content Store** | Almacenamiento externo (Cloudflare R2) para audio/video/imagen |
| **Manifiesto** | JSON que referencia el contenido del content store |
| **Hash** | SHA-256 del conjunto de archivos de un tipo (audio, video, image) |
| **Health Check** | Ping a health.json para detectar si un micro está disponible |
| **Monitor externo** | Servicio de terceros (UptimeRobot, Cloudflare) que vigila al shell cuando el shell no puede vigilarse a sí mismo |
| **Degradación elegante** | Ocultar micros caídos, mostrar solo los disponibles |
| **Staging** | Repo privado con borradores, antes de publicar |
| **TMS** | Translation Management System (Locize); herramienta, no archivo |
| **Watermarking** | Marca imperceptible en audio para rastrear origen (AudioSeal) |
| **C2PA** | Content Credentials: manifiesto criptográfico firmado que acredita origen y cadenas de edición (ADR 0003) |
| **Doble firma** | Aprobación lingüística + doctrinal, ambas obligatorias para publicar |
| **HITL** | Human-in-the-Loop (humano revisa output de IA) |

---

**Versión:** 1.3.1
**Última actualización:** 2026-12-28
**Cambios vs 1.3.0 (S2026-12-28):** revisión 2026-12-28 sin cambios sustantivos en el cuerpo (la sesión del 24-dic fue mantenimiento de CI). Se refleja la revisión con bump de versión y fecha; §8.4 (criterio del 80% de cuota) sigue vigente — el recorte del 24-dic aleja el umbral (enero proyectado < 2.000 brutos), sin cambiar el criterio.
**Cambios vs 1.2.1 (S2026-12-21):** coherencia con el estado real y el ROADMAP v1.19.0 — §1.1/§2.1/§5.2/§11/§12: cuatro micros construidos (tres desplegados en MVP, study en F6.5); §1.1: 30 idiomas aclarado como meta F6 (hoy es/en); §2.2: estructura real del micro (sin generator/ ni assets/; + health.json, index-en.html); §3.3: generador en el repo pipeline (no en el micro), mixto JS+Python; §5.2: los micros desplegados fallan; §6.5: firmas fuera del repo (signatures/ vacío por diseño); §7.1: pipeline con c2pa.py, derive.py, track-state.js, r2_upload.py, benchmark 40-min; §8.3: orden corregido (watermark -> compresión -> hashes -> metadata); §9.1: C2PA no bloqueante para F2.0; §9.3: CSP implementada en 11 páginas (S124); §2.6.3: en/index.html, 404.html, sitemap.xml, robots.txt.
**Cambios vs 1.2.0:** Entidad legal resuelta (Ritmo Fuego Celestial AI LLC, Delaware) en §1.3 y §9.2; checklists doctrinales referenciados en §9.5; muestreo Nivel 3 ≥ 5%; PR-only unificado en §6.10; VOICE-CESSION-CONTRACT enlazado.
**Cambios vs 1.1.0:** Micros renombrados (worship/preaching/meditation); cifras canónicas §4.2 (~18,600); criterio de migración al 80% de cuota mensual + benchmark de peor caso (§8.4); workflows renombrados; resumibilidad en D1 (§7.2); C2PA/ADR 0003 (§9.1); canonicidad documental (§6.11).
**Próxima revisión:** 2027-01-28
**Licencia del código:** MIT — © Ritmo Fuego Celestial AI LLC
**Licencia del contenido:** CC BY-NC-ND 4.0 + addendum anti-voz
