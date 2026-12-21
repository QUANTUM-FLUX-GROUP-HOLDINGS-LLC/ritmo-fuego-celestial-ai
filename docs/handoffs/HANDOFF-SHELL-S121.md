# HANDOFF-SHELL-S121.md — Serie S121: el sitio sale a internet — repo público, GitHub Pages, DNS del mantenedor y HTTPS cerrado (cert Let's Encrypt + Enforce HTTPS)

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-21
**Versión:** 1.0 — decreto «procede en orden» tras S120 (6c4ad57 → push dc9c438). La cola de código estaba vacía; el decreto abrió la consola que bloqueaba el deploy: Pages (repo privado con plan free → 422), CNAME, DNS y HTTPS. Acta de cierre; el esqueleto de apertura (`HANDOFF-ESQUELETO-S121.md`, §§7–10) queda como registro de proceso y no se sobreescribe.

## 0. Stage 0

- `git fetch origin && git rev-parse --short HEAD origin/main` → **`e468a05` / `e468a05`**, árbol limpio, 0 commits por delante. El «push dormido» de 8 commits que anotaba el esqueleto (HEAD `dc9c438` vs origin `24343fe`) ya se había empujado (pushed_at 2026-12-20T23:44:53Z): cadáver muerto por cumplimiento.
- CI remoto de `e468a05`: `ci-global` success · `security` success · `scheduled-healthcheck` success.
- Decretos S106 vigentes: sin farol, sin reprise, cadencia baja. Sin trabajo fabricado: la obra de S121 es la consola que el mantenedor decretó.

## 1. Decisiones (lo que el contrato impuso)

- **El bloqueo no era DNS, era Pages.** La API de Pages en repo privado con plan free devuelve 422 («Your current plan does not support GitHub Pages for this repository») y branch protection 403. El ROADMAP F1.1 ya daba el repo por público: se hizo público de verdad (`private: false`) y Pages nació. Cadena: público → Pages → CNAME → DNS → cert → Enforce HTTPS.
- **El CNAME manda sobre la URL de github.io.** Con `CNAME` = dominio, `quantum-flux-group-holdings-llc.github.io/ritmo-fuego-celestial-ai/` pasa a 301 → `https://ritmofuegocelestialai.com/` (antes apuntaba al parking). El sitio se alcanza solo por el dominio propio.
- **DNS es mano del mantenedor.** Apex → 4 `A` de GitHub Pages (185.199.108-111.153), `www` → CNAME `quantum-flux-group-holdings-llc.github.io`; los registros de correo de Proton (MX, SPF, DKIM, DMARC) intactos. Verificado en 8.8.8.8 / 1.1.1.1.
- **El cert lo emite GitHub Pages tras el DNS.** Primer `PUT https_enforced=true` → 404 «The certificate does not exist yet» (02:01 UTC); a las ~02:03, tras un PUT con `cname=""` y su reposición, la API pasó por `building` → `errored` → `built` y apareció `https_certificate.state: approved`. Cert Let's Encrypt `CN=ritmofuegocelestialai.com`, SAN apex + `www`, expira 2027-03-20.

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | Repo a público | `PATCH repos/.../ritmo-fuego-celestial-ai -F private=false` → `visibility: public`. Escaneo de secretos sobre todo el historial (`git log -p --all`): 0 tokens (`ghp_`, `github_pat_`, `AKIA…`, claves PEM) y 0 `api_token=`/`password=`/`secret=`; correos = buzones de rol. |
| 2 | GitHub Pages habilitado | `POST …/pages` (branch `main`, path `/`) → 201, `status: built`. |
| 3 | `CNAME` = `ritmofuegocelestialai.com` | `PUT …/pages -f cname=…` → GitHub crea `CNAME` (commit `ca3de4b`; después `Delete CNAME` `83ded9c` + `Create CNAME` `0219adf` al reponerlo desde la API — resuelto con `pull --rebase`). |
| 4 | Branch protection en `main` | `PUT …/branches/main/protection` → 200: `required_status_checks: ["validate"]` + PR, `enforce_admins: false`. |
| 5 | DNS (mantenedor, GoDaddy) | Apex → A `185.199.108.153` / `.109.153` / `.110.153` / `.111.153`; `www` → CNAME `quantum-flux-group-holdings-llc.github.io`. Correo de Proton intacto. |
| 6 | HTTPS cerrado | Cert Let's Encrypt `state: approved` (apex + www, expira 2027-03-20); `PUT …/pages -f https_enforced=true` → 200. |
| 7 | `docs/DEPLOYMENT.md` 1.8.0 | §5.3 dominio/Pages/DNS/HTTPS reescrito contra lo medido; checklist §4: Pages [x], DNS [x], alta en Search Console/Bing añadida como pendiente del mantenedor. |
| 8 | `ROADMAP.md` 1.14.0 | Cambios vs 1.13.0 (cierre S121): DNS, cert, `https_enforced`, 15/15 rutas 200 por HTTPS. |
| 9 | `CHANGELOG.md` | Entrada S121 completada: salida a producción, DNS + HTTPS, cascada; encabezado reescrito («repo público, Pages vivo, DNS apuntado y HTTPS cerrado»). |
| 10 | `HANDOFF-SHELL-S121.md` (este acta) | v1.0, cierre de la serie. |

## 3. Verificaciones (medidas en esta sesión)

- **HTTPS, 15/15 rutas 200** en `https://ritmofuegocelestialai.com`: `/`, `/en/`, 4 micros, 4 `index-en.html` → `text/html; charset=utf-8`; `sitemap.xml` → `application/xml`; `robots.txt` → `text/plain; charset=utf-8`; `og-image.png`, `og-image-en.png`, `og-image-worship-en.png` → `image/png`.
- **Redirecciones:** `http://ritmofuegocelestialai.com/` → 301 `https://ritmofuegocelestialai.com/`; `https://www.ritmofuegocelestialai.com/` → 301 apex; `http://www.` → 301 `https://ritmofuegocelestialai.com/`.
- **API Pages:** `status: built`, `cname: ritmofuegocelestialai.com`, `https_certificate.state: approved`, `domains: [ritmofuegocelestialai.com, www.ritmofuegocelestialai.com]`, `https_enforced: true`.
- **Instrumentos, todos RC=0 en esta sesión:** validate-sitemap (10 URLs, 10 páginas con hreflang) · audit-catalog OK · validate-contracts (10 archivos) · validate-micro · runner RC=0 · batería RC=0 · smoke-shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64.
- **Sin cambios en HTML/CSS/JS** → Lighthouse idéntico a S120 (4 `index-en.html` 100/100/100/100; `en/index.html` 100/100/93/100).
- **CI (gh run list):** `ci-global` y `security` success en todos los commits de la serie (`e468a05`, `3241afb`, `70fef67`, `6156d2f`, `ca3de4b`, `5b69c8d`, `0219adf`, `bb72316`); `pages build and deployment` success en todos salvo `83ded9c` (commit intermedio de GitHub «Delete CNAME» → cancelled, sustituido por `0219adf`). Última corrida de `bb72316`: ci-global 50712263877, security 50712263933, pages 50712261787.
- **Push:** `git rev-parse --short HEAD origin/main` iguales tras el push del cierre.

## 4. Lo que sigue gated (no es código, es consola del mantenedor)

1. **Alta en Google Search Console / Bing** (cuenta del mantenedor): propiedad `https://ritmofuegocelestialai.com/`, verificar y enviar `https://ritmofuegocelestialai.com/sitemap.xml`. Es lo único que queda del checklist §4 de deploy junto con R2.
2. **Bucket R2 + CORS** (F1.2): `content.ritmofuegocelestialai.com` sigue NXDOMAIN; sin credenciales válidas de Cloudflare en el entorno. Es lo que desbloquea el ping de `health.json` de los 4 micros (hoy el shell muestra «mantenimiento»).
3. **Audio real** (F2.1): `sha256` siguen `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
4. **Monitor externo** (F1.6), **secrets del repo pipeline** (`PUBLIC_REPO_TOKEN`), **asesoría legal zh/hi**, **namespace GitHub**, **escaneo del PDF de firma**, **segundo clic del pantry** (`rfc-preaching-*`), **migración de org** (Enmienda 2 ADR 0003).

## 5. Cola S122 (propuesta)

Nada de código: la cola está vacía desde S120 y S121 no la ha tocado. El sitio ya está en producción por HTTPS; lo que falta es consola (Search Console/Bing, R2+CORS) o un decreto nuevo del mantenedor. Si el mantenedor mueve la consola, la próxima sesión puede ser de verificación (`curl` de las rutas tras el alta) o de código nuevo que él decida.

## 6. Marcador final

**La ciento vigésima primera sesión abre la puerta que faltaba: la de la calle.** El repo pasa a público (Pages no se puede en plan free privado: 422), GitHub Pages nace con `CNAME` al dominio, el mantenedor mueve el DNS, GitHub emite el cert Let's Encrypt y se marca Enforce HTTPS. Quince rutas por HTTPS, todas 200; `http://` y `www` redirigen al apex. Sin tocar HTML/CSS/JS; Lighthouse intacto; todo instrumento en verde; CI verde; push cuadrado. Queda la última casilla que nadie más puede marcar: el alta en Search Console/Bing, y detrás el bucket R2 que despertará a los micros.

Cadena citada para S121: cierre S120 `dc9c438` → apertura `e468a05` → obra `70fef67` → `ca3de4b`/`83ded9c`/`0219adf` (CNAME de GitHub) → §9 `5b69c8d` → §10 `bb72316` → **cierre S121 = este commit**, cuyo hash verificará S122 contra origin/main en su primer comando.

---

*Nota de origen: la sesión ciento veintiuna ejecutó el decreto «procede en orden» sobre la consola: repo público + GitHub Pages + CNAME + DNS + HTTPS; acta de cierre v1.0 tras `HANDOFF-ESQUELETO-S121.md` §§7–10.*
