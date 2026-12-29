# ADR 0010 — GitHub Pages como hosting de la shell y los micros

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
