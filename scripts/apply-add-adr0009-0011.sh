#!/usr/bin/env bash
# apply-add-adr0009-0011.sh — crea ADRs 0009 (R2), 0010 (GitHub Pages), 0011 (CSP)
# + 3 filas en docs/decisions/README.md.
# Idempotente. Uso: bash scripts/apply-add-adr0009-0011.sh [--commit]
set -euo pipefail
cd "$(dirname "$0")/.."
COMMIT=0
[[ "${1:-}" == "--commit" ]] && COMMIT=1

ADR_DIR="docs/decisions"
README="$ADR_DIR/README.md"

echo "==> 1/2: Crear los 3 ADRs"
for f in 0009-r2-content-store.md 0010-github-pages-hosting.md 0011-csp-lista-cerrada.md; do
  if [[ -f "$ADR_DIR/$f" ]]; then
    echo "    skip: $f ya existe"
  else
    echo "    crear: $f"
  fi
done

python3 - "$ADR_DIR" <<'PY'
import os, sys

adr_dir = sys.argv[1]
files = {
"0009-r2-content-store.md": """# ADR 0009 — Cloudflare R2 como content store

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
""",

"0010-github-pages-hosting.md": """# ADR 0010 — GitHub Pages como hosting de la shell y los micros

- **Estado:** Aceptado
- **Fecha:** 2026-11-22
- **Decisores:** Mantenedor + Ritmo Fuego Celestial AI LLC
- **Impacto:** deploy (GitHub Pages + CNAME), SEO (sitemap, robots, en/index.html), CSP (`<meta>` en vez de headers)
- **Relacionado:** ADR 0001, ARCHITECTURE, SECURITY §3.5, DEPLOYMENT

---

## 1. Contexto

La shell (`/`) y los micros (`/micros/ritmo-*`) son **sitios estáticos**
(HTML + CSS + JS inline, sin backend). El backend es el pipeline (repo separado,
ADR 0006) y el content store es R2 (ADR 0009). El hosting debe:

- Servir estáticos sin backend.
- Ser gratis o de costo mínimo (proyecto sin ánimo de lucro, donaciones).
- Aceptar custom domain + HTTPS.
- Integrarse con el repo (deploy desde main sin CI extra).
- No requerir PWA ni app móvil (decisión cerrada).

## 2. Decisión

**GitHub Pages como hosting**, con **un micrositio por micro** (no monolítico):

- Shell: `/` (y `/en/`).
- Micros: `/micros/ritmo-{worship,preaching,meditation,study}/` (cada uno con `index.html` e `index-en.html`).
- Custom domain: `ritmofuegocelestialai.com` (CNAME).
- `.nojekyll` en la raíz: desactiva Jekyll para no procesar `.md` como páginas.
- SEO: `sitemap.xml`, `robots.txt`, `en/index.html`, `404.html`, JSON-LD (S118–S124).
- CSP: `<meta http-equiv>` porque GitHub Pages no permite cabeceras propias (ADR 0011).

## 3. Consecuencias

**Positivas:**
- Gratis para repos públicos, sin cuenta adicional (ya usan GitHub para el repo).
- Deploy automático desde `main` (branch source = `main`).
- Custom domain + HTTPS (Let's Encrypt automático).
- Sin build step: los estáticos se sirven tal cual, coherente con "no hay web/ ni app/" (VISION).

**Negativas / costos aceptados:**
- **No permite cabeceras HTTP propias** → CSP se entrega vía `<meta http-equiv>`, con limitaciones (`frame-ancestors` se ignora en meta; requiere proxy/R2 si se necesita).
- Límites de GitHub Pages (100 GB/mes de tráfico soft, ~1 GB de repo). Apto para el MVP; si el tráfico crece, migrar a Cloudflare Pages o CDN.
- Sin server-side: redirects, headers condicionales, auth → no disponibles.

## 4. Alternativas consideradas

| Opción | Por qué se descartó |
|---|---|
| Netlify | Gratis con límites, pero requiere cuenta/CI adicional; sin ventaja sobre Pages para estáticos sin build |
| Vercel | Igual que Netlify; orientado a frameworks con build, innecesario aquí |
| Cloudflare Pages | Ya usan Cloudflare (R2/DNS), pero GitHub Pages es gratis sin config extra y el repo ya está en GitHub |
| Self-hosted (VPS + nginx) | Costo recurrente + mantenimiento + TLS manual; innecesario para estáticos |
| GitHub Releases + zip | Sin CDN real; no apto para micrositios con routing |

## 5. Criterios de aceptación

- [x] Shell + 4 micros desplegados en GitHub Pages (custom domain `ritmofuegocelestialai.com`)
- [x] `.nojekyll` en la raíz (Jekyll desactivado, `.md` servidos como texto)
- [x] Custom domain + HTTPS activo
- [x] SEO: `sitemap.xml`, `robots.txt`, `en/index.html`, `404.html`, JSON-LD (S118–S124)
- [x] CSP vía `<meta http-equiv>` en 11 páginas (ADR 0011, S124)
""",

"0011-csp-lista-cerrada.md": """# ADR 0011 — Content-Security-Policy de lista cerrada

- **Estado:** Aceptado
- **Fecha:** 2026-12-21 (S124)
- **Decisores:** Mantenedor + Ritmo Fuego Celestial AI LLC
- **Impacto:** 11 páginas HTML (shell + micros + 404), workflow `ci-global` (`validate-csp.py`), DEPLOYMENT, SECURITY §3.5
- **Relacionado:** ADR 0009 (R2 en `connect-src`/`media-src`), ADR 0010 (GitHub Pages → meta), SECURITY §3.5, VISION §9.3

---

## 1. Contexto

`SECURITY.md` §3.5 declaraba "CSP con lista cerrada de orígenes permitidos"
como promesa. El sitio es estático en GitHub Pages (ADR 0010), que **no permite
cabeceras HTTP propias** → la única vía para entregar CSP es
`<meta http-equiv="Content-Security-Policy">`.

Los orígenes legítimos son:
- El propio repo (`'self'`).
- El content store R2 (`https://content.ritmofuegocelestialai.com`).
- CDN de i18n (si se activa en el futuro).
- Datos inline mínimos (imágenes `data:`).

## 2. Decisión

**CSP de lista cerrada** en `<meta http-equiv="Content-Security-Policy">` en
las **11 páginas** (`/`, `/en/`, 4 `/micros/ritmo-*/`, 4 `index-en.html`,
`404.html`), tras `viewport` y antes del primer `<script>`/`<link rel="stylesheet">`:

- `default-src 'none'`
- `script-src 'self'` + sha256 de cada bloque inline (1 por página en las `-en`)
- `style-src 'self'` + sha256 del `<style>` de `404.html`
- `img-src 'self' data:`
- `font-src 'self'`
- `connect-src` y `media-src` = `'self'` + `https://content.ritmofuegocelestialai.com`
- `base-uri 'self'`
- `form-action 'none'`
- `object-src 'none'`
- `frame-ancestors` **no se declara** (en `<meta>` se ignora; requeriría cabecera → proxy/R2)

Juez en CI: `shared/tooling/scripts/validate-csp.py` (en `ci-global`), que
comprueba que cada página tenga CSP en meta, con hashes derivados del propio HTML.

## 3. Consecuencias

**Positivas:**
- Lista cerrada = superficie de ataque mínima (XSS, exfiltración, iframes no autorizados).
- Verificable en CI: `validate-csp.py` falla si una página pierde la CSP o cambia un hash sin actualizar el meta.
- Coherente con la ausencia de webfonts externas (BRAND S112: pila de sistema).

**Negativas / costos aceptados:**
- `frame-ancestors` no se puede declarar en `<meta>`: la página podría ser embebida en un iframe (mitigación futura: cabecera vía proxy/R2 o no aplica).
- Editar un `<script>` o `<style>` inline cambia su hash → la CSP de esa página debe actualizarse; `validate-csp.py` lo detecta y dice el hash que falta.
- `style-src 'self'` + hash para 404: si se añade un `<style>` inline en otra página, hay que ampliar el hash.

## 4. Alternativas consideradas

| Opción | Por qué se descartó |
|---|---|
| Sin CSP | Reduce seguridad; `SECURITY.md` §3.5 la declara como promesa; el repo es público y debe dar ejemplo |
| CSP abierta (`default-src *`) | Anula el beneficio de seguridad; no aporta |
| Cabeceras HTTP propias | GitHub Pages no las permite; requeriría proxy/CDN adicional (fuera del MVP) |
| Nonce por request | Requiere server-side; el sitio es estático |
| `unsafe-inline` | Permitiría todo el inline sin hash; anula parte del beneficio; los hashes son derivables y verificables en CI |
| CSP solo en la shell (no en micros) | Inconsistente; los micros son la superficie principal |

## 5. Criterios de aceptación

- [x] 11 páginas con `<meta http-equiv="Content-Security-Policy">` (S124)
- [x] Lista cerrada: `default-src 'none'`, `script-src`/`style-src` con hashes, `connect-src`/`media-src` = R2
- [x] `validate-csp.py` en `ci-global` (falsable)
- [x] Chrome headless (CDP) contra páginas servidas en local: 0 violaciones CSP
- [x] `SECURITY.md` §3.5 pasa de promesa a artefacto
- [x] `DEPLOYMENT.md` y `REPO-MAP.md` actualizados
""",
}

for name, content in files.items():
    path = os.path.join(adr_dir, name)
    if os.path.isfile(path):
        print(f"  skip: {name} ya existe")
        continue
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  creado: {name}")

# --- Añadir 3 filas al README ---
readme = os.path.join(adr_dir, "README.md")
src = open(readme, encoding="utf-8").read()
rows = [
    "| [0009](0009-r2-content-store.md) | Cloudflare R2 como content store | 2026-11-24 | Aceptado |",
    "| [0010](0010-github-pages-hosting.md) | GitHub Pages como hosting de la shell y los micros | 2026-11-22 | Aceptado |",
    "| [0011](0011-csp-lista-cerrada.md) | Content-Security-Policy de lista cerrada | 2026-12-21 | Aceptado |",
]

# Anclar: insertar las que falten después de la última fila existente (0008 si está, si no 0007)
lines = src.split("\n")
last_row_idx = -1
for i, line in enumerate(lines):
    if line.startswith("| [000") and "](00" in line:
        last_row_idx = i
if last_row_idx == -1:
    print("ERROR: no se encontró ninguna fila de ADR en README", file=sys.stderr)
    sys.exit(1)

# Filtrar las que ya estén
to_add = []
for r in rows:
    # extraer el número
    num = r.split("](00")[1][:2]
    if f"[00{num}]" not in src:
        to_add.append(r)

if to_add:
    lines[last_row_idx+1:last_row_idx+1] = to_add
    open(readme, "w", encoding="utf-8").write("\n".join(lines))
    print(f"  README: {len(to_add)} filas añadidas")
else:
    print("  README: todas las filas ya existen")
PY

echo "==> 2/2: Estado"
git status --short

if [[ $COMMIT -eq 1 ]]; then
  echo
  echo "==> Commit + push"
  git add "$ADR_DIR"
  if git diff --cached --quiet; then
    echo "    nada que commitear (idempotente)"
  else
    git commit -m "docs(adr-0009,0010,0011): add ADRs (R2, GitHub Pages, CSP)"
    git push origin main
    echo "    commit + push OK"
  fi
else
  echo
  echo "Para commitear: bash scripts/apply-add-adr0009-0011.sh --commit"
fi
