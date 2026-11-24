# DEPLOYMENT.md — Cómo se Despliega el Proyecto
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23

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
3. Verificar: shell carga `index.json`, health pings OK, micros alcanzables.
4. Rollback: revert commit → Pages redeploy del commit anterior.

## 4. Primer despliegue (checklist F1)

- [ ] Bucket R2 creado + CORS (origen del repo, GET/HEAD).
- [ ] GitHub Pages habilitado en el repo público (branch main, root).
- [ ] DNS del dominio apuntando (ritmofuegocelestialai.com).
- [ ] Monitor externo configurado sobre shell + 3 health_url.
- [ ] Secrets del repo pipeline: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, PUBLIC_REPO_TOKEN.
- [ ] Branch protection en main (PR + CI) en los 4 repos.

## 5. Dominio y DNS

- `ritmofuegocelestialai.com` — landing + site del shell.
- `content.ritmofuegocelestialai.com` → bucket R2 (CSP: SECURITY §3.5).
- HTTPS obligatorio (Pages lo trae; R2 con custom domain + cert).

## 6. Entornos

- **Producción:** el repo público + R2. Sin staging de sitio (el staging es de texto, no de runtime).
- Los borradores nunca tocan producción: sync staging → público es la única frontera.

---

**Versión:** 1.0.0
