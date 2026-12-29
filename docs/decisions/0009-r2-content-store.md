# ADR 0009 — Cloudflare R2 como content store

- **Estado:** Aceptado
- **Fecha:** 2026-11-24
- **Decisores:** Mantenedor + Ritmo Fuego Celestial AI LLC
- **Impacto:** pipeline (upload R2), micros (fetch R2), CORS, custom domain, CSP (`connect-src`/`media-src`)
- **Relacionado:** ADR 0001 (micros), ADR 0006 (pipeline mixto), ARCHITECTURE §5, SECURITY §3.5

---

## 1. Contexto

El contenido (audio, video, imagen) debe vivir **fuera del repo** por tamaño y
por separación de responsabilidades: el repo público no debe cargar GBs de
binarios, y GitHub no es CDN. Se necesita un content store externo accesible
por HTTP desde los micros (fetch JSON + audio) y desde el pipeline (upload).

Requisitos:
- Acceso HTTP público (los micros lo fetchan cross-origin; CORS obligatorio).
- Egress barato o gratis (el audio se descarga muchas veces).
- Compatible con Cloudflare (ya en stack para DNS).
- Upload desde el pipeline (API S3-compatible).

## 2. Decisión

**Cloudflare R2 como content store.** Configuración vigente:

- **Bucket:** `ritmo-fuego-content` (ENAM — Eastern North America).
- **Custom domain:** `content.ritmofuegocelestialai.com` (CNAME al bucket).
- **CORS:** `AllowedOrigins` = apex `https://ritmofuegocelestialai.com` + `https://www.ritmofuegocelestialai.com`, métodos GET/HEAD, sin credenciales.
- **Upload:** API S3-compatible de R2 desde el pipeline (secrets: `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET`), token de API `pipeline-github-actions`.
- **Estructura:** `micros/{micro}/tracks/{track}/audio.mp3`, `.../metadata.json`, `.../health.json`.

## 3. Consecuencias

**Positivas:**
- Egress gratis (R2): el audio se sirve sin costo variable, crítico para un catálogo descargable.
- S3-compatible: el pipeline usa SDK estándar (boto3); sin lock-in de protocolo.
- Custom domain + CORS: los micros consumen el contenido con una URL limpia.
- Alineado con Cloudflare (DNS + R2): una sola cuenta.

**Negativas / costos aceptados:**
- Dependencia de Cloudflare R2 (si cambia el pricing de egress, revisar).
- CORS debe mantenerse al día: si se añade un origen nuevo, actualizar la policy.
- CSP de las páginas debe incluir `connect-src`/`media-src` con `https://content.ritmofuegocelestialai.com` (ADR 0011).

## 4. Alternativas consideradas

| Opción | Por qué se descartó |
|---|---|
| Audio local en el repo | GitHub no es CDN; repo público con GBs de audio degrada clon/descarga; límites de tamaño |
| AWS S3 | Egress de pago (~$0.09/GB) — el audio se descarga muchas veces; costo prohibitivo a escala |
| Backblaze B2 | Egress gratis pero requiere integrar con Cloudflare para servir; R2 ya está en stack |
| GitHub Releases | Sin CDN real; límites de tamaño por release; no apto para streaming/fetch por pista |
| Google Cloud Storage | Egress de pago; sin ventaja sobre S3/R2 para este caso |

## 5. Criterios de aceptación

- [x] Bucket R2 `ritmo-fuego-content` creado (ENAM, 2026-11-24)
- [x] Custom domain `content.ritmofuegocelestialai.com` configurado + CNAME
- [x] CORS con AllowedOrigins apex+www, GET/HEAD
- [x] Upload verificado desde pipeline (F2.1 smoke test: 8/8 uploaded)
- [x] 4 health.json en R2 con status `ok` (F1.2 cerrado 2026-12-29)
- [x] CSP de 11 páginas actualizada con `https://content.ritmofuegocelestialai.com` (ADR 0011, S124)
