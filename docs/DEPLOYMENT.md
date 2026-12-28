# DEPLOYMENT.md — Cómo se Despliega el Proyecto
## Ritmo Fuego Celestial AI

**Versión:** 1.12.0
**Última actualización:** 2026-12-28

---

## 1. Qué se despliega (y qué no)

| Componente | Deploy | Cómo |
|---|---|---|
| Repo público (shell + micros) | GitHub Pages (o Cloudflare Pages) | Push a `main` → Pages serve la raíz |
| Content store | Cloudflare R2 | Upload del pipeline (`r2_upload.py`) |
| Pipeline | No se despliega — corre en GitHub Actions | Workflows `publish-*.yml` (repo privado) |
| Staging | No se despliega — repos git privados | Sync Actions |
| Monitor | UptimeRobot (Cloudflare Health Checks no está en plan Free) | Config externa (F1.6) |

## 2. Flujo de deploy del contenido (nuevo álbum)

```
workflow_dispatch en repo pipeline (album_id, version, genre, language)
  → generación → watermark fail-closed → hashes → metadata (ajv)
  → upload R2 → commit metadata.json al público → CI verde → fin
```

El deploy del *sitio* no cambia: los micros hacen fetch de manifests; contenido nuevo es solo R2 + metadata commiteada. **C2PA (F0.4):** el `master.mp3` lleva C2PA embebido (validator oficial lo reconoce; self-signed, `No reconocido` esperado).

## 3. Deploy del código (shell/micros)

1. PR a `main` con CI verde.
2. Merge → GitHub Pages re-despliega automáticamente.
3. Verificar: shell carga `index.json`, health pings OK, micros alcanzables, y la tarjeta social
   responde: `curl -I https://ritmofuegocelestialai.com/docs/brand-assets/og-image.png` → 200 `image/png` (S116).
   S120: `curl -I https://ritmofuegocelestialai.com/sitemap.xml` y `…/robots.txt` → 200, y el
   sitemap sirve las 10 URLs con sus `xhtml:link` alternates (`validate-sitemap.py` lo exige en CI).
4. Rollback: revert commit → Pages redeploy del commit anterior.

## 4. Primer despliegue (checklist F1)

- [x] Bucket R2 creado + CORS (origen del repo, GET/HEAD). — **S2026-12-29:** bucket `ritmo-fuego-content` (ENAM), custom domain `content.ritmofuegocelestialai.com`, CORS configurado.
- [x] GitHub Pages habilitado en el repo público (branch main, root). — S121: repo hecho público (el plan free no admite Pages en privado), Pages habilitado, `CNAME` = `ritmofuegocelestialai.com`, `https_enforced: true`; cert Let's Encrypt aprobado (apex + www, expira 2027-03-20). Sitio vivo en **`https://ritmofuegocelestialai.com/`** — 15/15 rutas 200 por HTTPS (`/`, `/en/`, 4 micros, 4 `index-en.html`, `sitemap.xml`, `robots.txt`, tarjetas `image/png`); `http://` → 301 `https://`, `https://www.` → 301 apex. La URL `quantum-flux-group-holdings-llc.github.io/ritmo-fuego-celestial-ai/` → 301 al dominio (efecto del CNAME).
- [x] DNS del dominio apuntando (ritmofuegocelestialai.com). — S121: mantenedor cambió en GoDaddy los 4 `A` del apex (185.199.108.153 / .109.153 / .110.153 / .111.153) y `www` CNAME `quantum-flux-group-holdings-llc.github.io`; MX/SPF/DKIM/DMARC de Proton intactos. Propagado y verificado en 8.8.8.8 / 1.1.1.1.
- [x] Monitor externo configurado sobre shell + 4 health_url. — **S2026-12-28:** UptimeRobot, 5 monitores (shell + 4 health_url), 5 min, email.
- [ ] Alta en Google Search Console / Bing (cuenta del mantenedor): propiedad `https://ritmofuegocelestialai.com/`, verificar y enviar `https://ritmofuegocelestialai.com/sitemap.xml`.
- [x] Secrets del repo pipeline: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, PUBLIC_REPO_TOKEN. — **S2026-12-28:** todos cargados (verificado en smoke test).
- [x] Branch protection en main (PR + CI) en los 4 repos. — **S121:** `ritmo-fuego-celestial-ai` con required_status_checks `validate` + PR. — S121: `ritmo-fuego-celestial-ai` con required_status_checks `validate` + PR (PUT 200 tras hacerse público el repo).

## 5. Dominio y DNS

- `ritmofuegocelestialai.com` — landing + site del shell.
- `content.ritmofuegocelestialai.com` → bucket R2 (CSP: SECURITY §3.5).
- HTTPS obligatorio (Pages lo trae; R2 con custom domain + cert).

### 5.1 Assets de marca en el dominio (S115)

Los 5 `index.html` declaran `og:image` con URL absoluta. Desde S116 cada espacio tiene su tarjeta (1200×630, ~42–52 KB):

| Página | `og:image` |
|---|---|
| `index.html` (shell) | `…/docs/brand-assets/og-image.png` |
| `micros/ritmo-worship/` | `…/docs/brand-assets/og-image-worship.png` |
| `micros/ritmo-preaching/` | `…/docs/brand-assets/og-image-preaching.png` |
| `micros/ritmo-meditation/` | `…/docs/brand-assets/og-image-meditation.png` |
| `micros/ritmo-study/` | `…/docs/brand-assets/og-image-study.png` |
| `en/index.html` | `…/docs/brand-assets/og-image-en.png` |
| `micros/ritmo-worship/index-en.html` | `…/docs/brand-assets/og-image-worship-en.png` |
| `micros/ritmo-preaching/index-en.html` | `…/docs/brand-assets/og-image-preaching-en.png` |
| `micros/ritmo-meditation/index-en.html` | `…/docs/brand-assets/og-image-meditation-en.png` |
| `micros/ritmo-study/index-en.html` | `…/docs/brand-assets/og-image-study-en.png` |

- Las 5 tarjetas viven en el repo en `docs/brand-assets/` y Pages sirve la raíz del repo tal cual → las URLs quedan vivas en cuanto el dominio apunte a Pages (checklist §4, línea del DNS). **Nada que subir a R2**: no es contenido de audio. Cada PNG está en la lista de excepción declarada de `.gitignore` (la regla `*.png` los ignoraría).
- `logo.svg`, `favicon.svg` y `badge-ai.svg` siguen la misma ruta (`/docs/brand-assets/…`) si se quieren enlazar desde la landing (F5.4). Los favicon de las 5 páginas van embebidos como `data:` URI en el HTML y no dependen de esta ruta.
- Comprobación tras el primer deploy: `curl -I` sobre las 5 URLs → 200 + `content-type: image/png`. Si Pages no sirve `/docs`, el fallback es mover los PNG a `brand-assets/` en la raíz y actualizar el `og:image` de los 5 HTML.
- **Versión en inglés (S117–S119):** `en/index.html` es la página estática en inglés del shell (S118) y la tarjeta `og-image-en.png` (S117) queda cableada a ella. Como `en/` está un nivel por debajo, la página lleva `<base href="/">`: `config.json`, `index.json`, `i18n/` y los enlaces a micros resuelven desde la raíz igual que en `index.html`, y `window.RFC_SHELL_FORCE_LANG = 'en'` fija el idioma de arranque (el toggle sigue funcionando). **S119:** cada micro tiene su página estática en inglés, `micros/ritmo-{worship,preaching,meditation,study}/index-en.html`, junto al `index.html` (sin `<base>`: los relativos `config.json`, `data/`, `engine.js` resuelven igual; la frontera del micro queda intacta) con `window.RFC_SHELL_FORCE_LANG = 'en'` para el arranque en inglés. La página `en/` del shell enlaza a ellas: `window.RFC_SHELL_EN_LINKS = true` (el engine construye el href como `micro.path + 'index-en.html'`; en la raíz, sin la bandera, el href sigue siendo `micro.path`). Las 4 tarjetas `-en` de los micros quedan cableadas a sus `index-en.html` (`og:locale` en_US, `og:locale:alternate` es_ES). `hreflang` recíproco en los 9 pares de página (`es` → español, `en` → inglés, `x-default` → español): shell (`/` ↔ `/en/`) y micros (`/micros/ritmo-*/` ↔ `/micros/ritmo-*/index-en.html`). La única excepción de la frontera `validate-micro.sh` es la URL absoluta del **propio** micro en `hreflang` (Google exige URL cualificada); otro micro o la raíz siguen prohibidos. Comprobación tras el deploy: `curl -I https://ritmofuegocelestialai.com/en/` y `…/micros/ritmo-worship/index-en.html` → 200.

### 5.2 SEO técnico: sitemap y robots (S120)

- **`sitemap.xml`** en la raíz del repo (Pages lo sirve tal cual): 10 `<url>` — las 5 páginas en español y sus 5 versiones en inglés —, cada una con `<loc>` y los tres `<xhtml:link rel="alternate">` (`es`, `en`, `x-default`) idénticos a los `<link rel="alternate" hreflang>` que declara la propia página. Es **derivado**: el sitemap no es autoridad, los HTML sí.
- **`robots.txt`** en la raíz: `User-agent: *` / `Allow: /` y `Sitemap: https://ritmofuegocelestialai.com/sitemap.xml`.
- **Juez:** `shared/tooling/scripts/validate-sitemap.py` en `ci-global` — comprueba XML válido, que cada `<loc>` tiene archivo en disco, que los alternates coinciden exactamente con los de la página y que ninguna página con `hreflang` queda fuera del sitemap. Si se añade una página con `hreflang`, el CI falla hasta que entre al sitemap.
- Comprobación tras el deploy: `curl -I https://ritmofuegocelestialai.com/sitemap.xml` → 200 `application/xml`; `curl -I …/robots.txt` → 200. Alta en Google Search Console / Bing cuando el dominio apunte (checklist §4).

**S122 — canonical autorreferente y `404.html`.**
- Cada una de las 10 páginas declara exactamente un `<link rel="canonical" href="…">` cuya URL es la canónica de la página (idéntica a su `<loc>` en el sitemap y a su `og:url`).
- `404.html` en la raíz (Pages lo sirve para cualquier ruta inexistente): `noindex`, sin `hreflang`, sin `canonical`, con enlaces a `/` y `/en/`. No entra al sitemap.
- El juez `validate-sitemap.py` crece con estas dos comprobaciones: canonical único e igual a la URL canónica y a `og:url`; `404.html` existe, es `noindex`, no declara hreflang y no está en el sitemap. Falsable: quitar el canonical de `index.html` → FAIL; quitar `noindex` de `404.html` → FAIL.

**S123 — JSON-LD (schema.org) en las 10 páginas, con juez propio en CI.**
- Cada una de las 10 páginas declara exactamente un `<script type="application/ld+json">`: `WebSite` en el shell (`/`, `/en/`) y `CollectionPage` en los 4 micros (es y en), con `url` = su `canonical`, `name` = `<title>`, `description` = `<meta description>`, `inLanguage` = `<html lang>`, `publisher` = `Organization` (Ritmo Fuego Celestial AI LLC), `license` CC BY-NC-ND 4.0, `isFamilyFriendly: true` y `creativeWorkStatus: "Published"`. Es el etiquetado machine-readable que `SECURITY.md` §4.3 y `COMPLIANCE.md` §1.2 prometían (EU AI Act, Art. 50).
- `404.html` no lleva JSON-LD (no se indexa; el juez lo exige).
- **Juez nuevo:** `shared/tooling/scripts/validate-jsonld.py` en `ci-global` (step tras `validate-sitemap`) — una única etiqueta JSON-LD por página, JSON válido con `@context` schema.org y `@type`, y `url`/`name`/`description`/`inLanguage`/`publisher`/`license`/`isFamilyFriendly`/`creativeWorkStatus` contra el HTML. Falsable: quitar el bloque de `index.html` → FAIL; cambiar `inLanguage` → FAIL.

**S124 — Content-Security-Policy en `<meta>`, con juez propio en CI.**

- Cada una de las 11 páginas (`/`, `/en/`, 4 `/micros/ritmo-*/`, 4 `index-en.html`, `404.html`) declara exactamente un
  `<meta http-equiv="Content-Security-Policy" content="…">` justo tras `viewport` — **antes** del primer `stylesheet` y del primer `<script>`,
  porque un `<meta>` solo gobierna lo que va después. GitHub Pages no permite cabeceras HTTP propias: el `<meta>` es el único artefacto posible.
- Política de lista cerrada: `default-src 'none'`; `script-src 'self'` + el sha256 del `<script>` inline de cada página (1 en las 5 páginas `-en`:
  `window.RFC_SHELL_FORCE_LANG = 'en'`); `style-src 'self'` + el sha256 del `<style>` de `404.html`; `img-src 'self' data:` (el favicon es un data-URI);
  `font-src 'self'` (pila de sistema, sin webfonts); `connect-src` y `media-src` = `'self'` + `https://content.ritmofuegocelestialai.com` (health, catálogos y audio);
  `base-uri 'self'`; `form-action 'none'`; `object-src 'none'`. Sin `'unsafe-inline'`, sin `'unsafe-eval'`, sin comodines.
  `frame-ancestors` **no** se declara: en `<meta>` se ignora y sería una promesa muerta (hace falta cabecera: R2 o un proxy delante si algún día se quiere).
- **Juez nuevo:** `shared/tooling/scripts/validate-csp.py` en `ci-global` (step tras `validate-jsonld`) — un único meta por página y dentro de `<head>`;
  las directivas fijas; `script-src`/`style-src` con **exactamente** los sha256 de los bloques inline de la página (ni uno de sobra, ni uno de falta —
  derivado del HTML, no tecleado); `connect-src`/`media-src` = `'self'` + `content_store_base` de `config.json`; y ningún origen fuera de la lista cerrada.
  Falsable en tres direcciones: quitar el meta de `index.html` → FAIL; manipular un hash en `en/index.html` → FAIL; añadir `'unsafe-inline'` en `404.html` → FAIL.
- **Verificado en Chrome headless (CDP) contra las páginas servidas en local:** 0 violaciones de CSP en `/`, `/en/`, `404.html`, `ritmo-worship` (es/en),
  `ritmo-study` (es/en); los 4 micros renderizan catálogo real bajo la política y las páginas `-en` arrancan en `lang="en"` (prueba de que el script inline se ejecuta con su hash).
- Cambios en cascada: si editas un `<script>` o `<style>` inline en una página, la CSP de esa página cambia con él y el CI lo exige — el step dice el hash que falta.

### 5.3 Dominio, Pages y DNS (S121)

- **Repo público y Pages:** el repo pasó a público y GitHub Pages quedó habilitado (branch `main`, path `/`); con el plan free, Pages no se puede habilitar en un repo privado (la API devolvía 422). `CNAME` en la raíz del repo = `ritmofuegocelestialai.com` (creado por GitHub al fijar el CNAME por API).
- **Sitio vivo:** `https://ritmofuegocelestialai.com/` — 15/15 rutas 200 por HTTPS: `/`, `/en/`, 4 micros, 4 `index-en.html`, `sitemap.xml` (`application/xml`), `robots.txt` (`text/plain`), tarjetas `og-image*.png` (`image/png`). HTML servido = el nuestro (`<html lang="es">`, title, meta description). `http://` → 301 `https://`; `https://www.` → 301 apex; `http://www.` → 301 `https://` en cadena.
- **DNS (GoDaddy, NS `ns73/ns74.domaincontrol.com`):** apex → A `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; `www` → CNAME `quantum-flux-group-holdings-llc.github.io`. Registros de correo de Proton (MX, SPF, DKIM, DMARC) intactos.
- **HTTPS:** cert Let's Encrypt (`CN=ritmofuegocelestialai.com`, SAN apex + `www`), `https_certificate.state: approved`, `https_enforced: true`. Renovación automática de GitHub Pages.
- **Alta en buscadores:** pendiente (cuenta del mantenedor) — Search Console / Bing con `https://ritmofuegocelestialai.com/sitemap.xml`.
- **Branch protection:** activa en `main` con required_status_checks `validate` + PR (era 403 en privado).

## 6. Entornos

- **Producción:** el repo público + R2. Sin staging de sitio (el staging es de texto, no de runtime).
- Los borradores nunca tocan producción: sync staging → público es la única frontera.

---

**Versión:** 1.11.0
