# DEPLOYMENT.md — Cómo se Despliega el Proyecto
## Ritmo Fuego Celestial AI

**Versión:** 1.4.0
**Última actualización:** 2026-12-20

---

## 1. Qué se despliega (y qué no)

| Componente | Deploy | Cómo |
|---|---|---|
| Repo público (shell + micros) | GitHub Pages (o Cloudflare Pages) | Push a `main` → Pages serve la raíz |
| Content store | Cloudflare R2 | Upload del pipeline (`upload-r2.js`) |
| Pipeline | No se despliega — corre en GitHub Actions | Workflows `publish-*.yml` (repo privado) |
| Staging | No se despliega — repos git privados | Sync Actions |
| Monitor | UptimeRobot / Cloudflare Health Checks | Config externa (F1.6) |

## 2. Flujo de deploy del contenido (nuevo álbum)

```
workflow_dispatch en repo pipeline (album_id, version, genre, language)
  → generación → watermark fail-closed → hashes → metadata (ajv)
  → upload R2 → commit metadata.json al público → CI verde → fin
```

El deploy del *sitio* no cambia: los micros hacen fetch de manifests; contenido nuevo es solo R2 + metadata commiteada.

## 3. Deploy del código (shell/micros)

1. PR a `main` con CI verde.
2. Merge → GitHub Pages re-despliega automáticamente.
3. Verificar: shell carga `index.json`, health pings OK, micros alcanzables, y la tarjeta social
   responde: `curl -I https://ritmofuegocelestialai.com/docs/brand-assets/og-image.png` → 200 `image/png` (S116).
4. Rollback: revert commit → Pages redeploy del commit anterior.

## 4. Primer despliegue (checklist F1)

- [ ] Bucket R2 creado + CORS (origen del repo, GET/HEAD).
- [ ] GitHub Pages habilitado en el repo público (branch main, root).
- [ ] DNS del dominio apuntando (ritmofuegocelestialai.com).
- [ ] Monitor externo configurado sobre shell + 4 health_url.
- [ ] Secrets del repo pipeline: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, PUBLIC_REPO_TOKEN.
- [ ] Branch protection en main (PR + CI) en los 4 repos.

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

- Las 5 tarjetas viven en el repo en `docs/brand-assets/` y Pages sirve la raíz del repo tal cual → las URLs quedan vivas en cuanto el dominio apunte a Pages (checklist §4, línea del DNS). **Nada que subir a R2**: no es contenido de audio. Cada PNG está en la lista de excepción declarada de `.gitignore` (la regla `*.png` los ignoraría).
- `logo.svg`, `favicon.svg` y `badge-ai.svg` siguen la misma ruta (`/docs/brand-assets/…`) si se quieren enlazar desde la landing (F5.4). Los favicon de las 5 páginas van embebidos como `data:` URI en el HTML y no dependen de esta ruta.
- Comprobación tras el primer deploy: `curl -I` sobre las 5 URLs → 200 + `content-type: image/png`. Si Pages no sirve `/docs`, el fallback es mover los PNG a `brand-assets/` en la raíz y actualizar el `og:image` de los 5 HTML.
- **Versión en inglés (S117–S118):** `en/index.html` es la página estática en inglés del shell (S118) y la tarjeta `og-image-en.png` (S117) queda cableada a ella. Como `en/` está un nivel por debajo, la página lleva `<base href="/">`: `config.json`, `index.json`, `i18n/` y los enlaces a micros resuelven desde la raíz igual que en `index.html`, y `window.RFC_SHELL_FORCE_LANG = 'en'` fija el idioma de arranque (el toggle sigue funcionando). Las dos páginas declaran `hreflang` recíproco (`es`, `en`, `x-default` → raíz). Las tarjetas `-en` de los 4 micros siguen sin cablear: los micros son páginas únicas en es (su i18n es por toggle en JS). Comprobación tras el deploy: `curl -I https://ritmofuegocelestialai.com/en/` → 200.

## 6. Entornos

- **Producción:** el repo público + R2. Sin staging de sitio (el staging es de texto, no de runtime).
- Los borradores nunca tocan producción: sync staging → público es la única frontera.

---

**Versión:** 1.4.0
