# Ritmo Fuego Celestial AI

> "La AI trabajando para el Reino de Dios."

Repositorio de contenido cristiano **100% generado por inteligencia artificial**, organizado en **cuatro micros independientes** detrás de un **shell global**. Gratuito, descargable y compartible; sostenido solo por donaciones voluntarias. Los 30 idiomas son la **meta** de la Fase 4: hoy la interfaz de los micros habla **es/en** y los catálogos son multi-idioma (es/en/pt/zh/hi).

Titular: **Ritmo Fuego Celestial AI LLC** (EE. UU.)

## Estructura

| Pieza | Espacio | Qué es |
|---|---|---|
| `ritmo-worship` | `micros/ritmo-worship/` | Música de adoración en 52 géneros (2-5 min por track) |
| `ritmo-preaching` | `micros/ritmo-preaching/` | Predicaciones de 20-40 min, tono docente |
| `ritmo-meditation` | `micros/ritmo-meditation/` | Meditaciones guiadas de 3-7 min, voz susurrada |
| `ritmo-study` | `micros/ritmo-study/` | Estudios expositivos en series (15-35 min/parte) + audio bíblico de dominio público |
| **Shell** | `/` (raíz) | Registro de micros, routing y salud global. No es producto |

**Pipeline de producción:** el código que genera, marca y firma el audio vive en el repo separado `ritmo-fuego-celestial-ai-pipeline` (este repositorio es contenido y registro, no ejecuta producción).

**Estado hoy:** los cuatro micros existen con su interfaz completa (catálogo, player, router, i18n es/en, favoritos, export) y el shell los registra; el audio real aún no está publicado — los `sha256`/`audio_url` de los catálogos son placeholders declarados que llenará el pipeline (F2.1). El shell muestra "Los micros están en mantenimiento" hasta que exista el bucket R2 y el health real (F1.2/F2.1); es comportamiento esperado, no un bug. No hay frontend separado: la "interfaz" son las páginas estáticas de cada micro (HTML + CSS + JS sin framework) y el shell de la raíz, con versiones en inglés (`en/index.html` y `index-en.html` por micro).

## Reglas de oro

1. **Cada micro es autónomo:** se copia su carpeta y funciona solo; solo cambia su `config.json`.
2. **Frontera shell↔micros:** solo `fetch` de JSON por HTTP. Cero imports de código en ambas direcciones.
3. **El repo es liviano:** audio/video/imagen viven en un Content Store externo (Cloudflare R2), referenciado por manifiestos JSON. Prohibido subir binarios.
4. **Watermark fail-closed (ADR 0002):** ningún audio se publica sin marca forense AudioSeal verificada (confianza ≥ 0.90), aplicada sobre WAV antes de comprimir a MP3. El instrumental exige además `watermark_id` obligatorio desde la sesión 14 (exit 2 antes de tocar disco).
5. **Transparencia radical:** badge "AI" visible, metadatos `synthetic_voice: true` + `ai_disclosure`, C2PA Content Credentials (ADR 0003) **firmadas por Ritmo Fuego Celestial AI LLC** (ES256, certificado CA-firmado vigente, expira 2029-03-08 — `RUNBOOK-C2PA.md`; el par self-signed de v1 quedó retirado) y README por descarga.

## Documentación

- [`VISION.md`](VISION.md) — fuente de verdad del proyecto
- [`ROADMAP.md`](ROADMAP.md) — 6 fases, de legal a escala
- [`ARCHITECTURE.md`](ARCHITECTURE.md) — arquitectura técnica
- [`REPO-MAP.md`](REPO-MAP.md) — árbol del repo comentado
- [`SECURITY.md`](SECURITY.md) / [`COMPLIANCE.md`](COMPLIANCE.md)
- [`EXAMPLES-INDEX.md`](EXAMPLES-INDEX.md) / [`EXAMPLES-CHANGELOG.md`](EXAMPLES-CHANGELOG.md) — índice y changelog de ejemplos aprobados
- [`docs/PIPELINE-OPS.md`](docs/PIPELINE-OPS.md) — operación del pipeline: logs vía API, mapa de canales, contrato del `watermark_id`
- [`docs/handoffs/`](docs/handoffs/) — actas de sesión: `INDEX.md` + activos; las sesiones históricas viven en `archive/{shell,original,esqueleto,sessions}/`
- [`docs/decisions/`](docs/decisions/) — ADRs (AudioSeal, C2PA, pipeline mixto JS+Python, analítica privacy-first)
- [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) · [`docs/MONITORING.md`](docs/MONITORING.md) · [`docs/BACKUP.md`](docs/BACKUP.md) · [`docs/DONATIONS.md`](docs/DONATIONS.md) · [`docs/FAQ.md`](docs/FAQ.md)
- [`docs/STAGING.md`](docs/STAGING.md) · [`docs/TRANSLATION.md`](docs/TRANSLATION.md) · [`docs/GENRES.md`](docs/GENRES.md) · [`docs/LANGUAGES.md`](docs/LANGUAGES.md) · [`docs/BRAND.md`](docs/BRAND.md) · [`docs/PROMO.md`](docs/PROMO.md)
- [`docs/history/`](docs/history/) — versiones muertas con sufijo `-ARCHIVED`

## Licencias

- **Código:** MIT ([LICENSE](LICENSE)) — © Ritmo Fuego Celestial AI LLC
- **Contenido:** CC BY-NC-ND 4.0 + addendum anti-extracción de voz ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)) — © Ritmo Fuego Celestial AI LLC
- La voz es propiedad de Ritmo Fuego Celestial AI LLC, cedida con consentimiento documentado (`legal/contracts/VOICE-CESSION-CONTRACT.md`). Prohibido usarla para entrenar modelos de IA.

## Donaciones

El proyecto no vende nada. Si quieres sostenerlo: **https://ritmofuegocelestialai.com** — las donaciones son voluntarias y no otorgan derechos adicionales.

## Contacto

- General: hello@ritmofuegocelestialai.com
- Seguridad (reporte privado): security@ritmofuegocelestialai.com
- Legal: legal@ritmofuegocelestialai.com

---

*Ritmo Fuego Celestial AI — todo el contenido de este repositorio es sintético y está etiquetado como tal (EU AI Act, Art. 50). Los manifiestos C2PA de procedencia los firma Ritmo Fuego Celestial AI LLC.*
