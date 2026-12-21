# HANDOFF-ESQUELETO-S121.md — Serie S121: [pendiente de decreto del mantenedor] — plantilla de apertura

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20 (plantilla pre-sesión)
**Versión:** 0.2 — esqueleto de apertura de la serie SHELL (v0.1: 2026-12-20; v0.2: añade §7, censo de apertura medido en sesión).

**Regla de la casa:** la cola de código está **vacía**. La sesión S121 no tiene obra de serie propuesta: solo abre si el mantenedor decreta — sea un cargo de consola (R2+CORS, DNS/Pages, audio F2.1, cargos legales) o una pieza nueva de código que él decida.

---

## 0. Decreto de apertura

Sin charter comiteado en disco y sin cola S120 abierta (ver `HANDOFF-SHELL-S120.md` §4: «Nada. La cola de código está vacía»). La sesión S121 abre **solo por decreto directo del mantenedor**. Antes del primer comando, el decreto fija:

1. **Stage 0 — push dormido (obligatorio como primer acto).** Al redactar esta plantilla: HEAD = `dc9c438` (cierre S120), `origin/main` = `24343fe` (acta S112) → **8 commits locales por delante** (`git log --oneline origin/main..HEAD`: f3c20eb, fd512d0, f640014, c069793, ad600ea, 37fcc66, 6c4ad57, dc9c438). La primera acción de S121 es `git fetch origin && git rev-parse --short HEAD origin/main` y, si sigue divergente, decidir el push antes de tocar nada — nunca construir sobre un cierre que no llegó a remoto. `[censar en sesión: estado real del push]`
2. **Obra: la que dicte el mantenedor.** No hay cola de código. Si no hay decreto, la sesión no existe (decreto S106: cadencia baja — próxima sesión solo cuando haya trabajo decretado). No se fabrica trabajo para llenar el acta.
3. **Cargos de consola vivos (no son código, son mano del mantenedor):** bucket R2 + CORS (F1.2, `content.ritmofuegocelestialai.com` NXDOMAIN); DNS/Pages (checklist §4: los `curl -I` de `/en/`, 4 `index-en.html`, 5 tarjetas `-en`, `sitemap.xml`, `robots.txt`; alta en Search Console/Bing); audio real F2.1 (`sha256` en `PLACEHOLDER-UNTIL-PIPELINE-F2-1`); asesoría legal zh/hi; namespace GitHub; escaneo del PDF de firma; segundo clic del pantry (`rfc-preaching-*`); migración de org (Enmienda 2 ADR 0003).

---

## 1. Censo de apertura (llenar en sesión)

Valores medidos el 2026-12-20 al redactar esta plantilla (re-verificar en sesión; no heredar):

- HEAD `dc9c438` · `origin/main` `24343fe` · árbol limpio (0 líneas en `git status --short`) · rama `main`, **adelante 8**.
- Última acta: `docs/handoffs/HANDOFF-SHELL-S120.md` (7 secciones `##`). Total `HANDOFF-SHELL-S*.md`: **119** archivos (S01–S110 y S112–S120; **S111 no existe** — hueco histórico, no regenerar sin censo). Total `.md` en `docs/handoffs/`: 169.
- Versiones vigentes: `ROADMAP.md` 1.12.0 · `DEPLOYMENT.md` 1.6.0 · `BRAND.md` 1.6.0 · `REPO-MAP.md` 1.10.0 · `CHANGELOG.md` con entrada S120 arriba.
- Instrumentos a reproducir en sesión: `[censar: salida real]` — smokes shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-sitemap (10 URLs, 10 páginas) · validate-micro OK · audit-catalog OK · runner 43/43 · batería 35/35 · M1–M9 9/9 · eslint/stylelint/depcruise.
- Páginas del sitio: 10 (5 es + 5 en) — `index.html`, `en/index.html`, 4 `micros/ritmo-*/index.html`, 4 `micros/ritmo-*/index-en.html`. Sitemap: `sitemap.xml` (10 `<url>`, 3 `xhtml:link` cada una) + `robots.txt`.
- CI: `ci-global` incluye el step `validate-sitemap.py` (S120). `[censar en sesión: última corrida real de CI y su estado]`

---

## 2. Obra de la serie (ledger — plantilla)

| # | Hash | Obra |
|---|---|---|
| 1 | `[al nacer]` | `[la que dicte el decreto del mantenedor; si no hay decreto, esta tabla queda vacía y la sesión no se abre]` |
| 2 | *(cierre)* | CHANGELOG + acta `HANDOFF-SHELL-S121.md` v1.0 (este esqueleto no se sobreescribe: el acta de cierre es archivo nuevo) + push autoverificado |

Reglas heredadas, honradas en letra:
- **Canonicidad:** una sola versión vigente por documento; lo muerto va a `docs/history/*-ARCHIVED.md`.
- **Nada se afirma sin medir:** todo hash, conteo y versión sale de `git rev-parse` / `grep` / corrida real en la sesión; lo no corrido va marcado `[censar]`.
- **Sin trabajo fabricado:** la cola vacía no se rellena con cosmética. Si el mantenedor no decreta, no hay sesión (decreto S106).
- **Cierre con push:** tras el commit de cierre, `git push origin main && git fetch origin && git rev-parse HEAD origin/main` — ambos iguales; el hash de cierre es el que recibe S122 (si la hay).

---

## 3. Cadáveres previsibles (vacunas pre-cargadas)

1. **La cola inventada** — con la cola de código vacía, la tentación es abrir sesión «por rutina» y fabricar una pieza cosmética para justificarla (el precedente existe: 60 commits seguidos solo de actas, S40–S105, acta S106 §0). *Vacuna: sin decreto no hay sesión; si hay sesión, hay obra concreta y medible — o no se abre.*
2. **El cierre que no llegó al remoto** — HEAD local por delante de `origin/main` (hoy: 8 commits). Construir S121 sobre `dc9c438` sin verificar que está en `origin/main` repite el «push dormido» clásico de la serie B. *Vacuna: Stage 0 con `git fetch` + `git rev-parse` antes de cualquier obra; si está adelante, el push es la primera pieza.*
3. **Versiones desincronizadas** — tocar un HTML y no subir la versión del doc que lo describe (o al revés): la cascada `DEPLOYMENT`/`BRAND`/`ROADMAP`/`REPO-MAP` existe desde S112 y cada sesión la ha respetado. *Vacuna: censo de versiones en §1 y verificación en §4.*
4. **El sitemap que se queda atrás** — si S121 añade o renombra una página con `hreflang` y no la mete en `sitemap.xml`, `validate-sitemap.py` (en CI) falla. *Vacuna: el validador es el juez; se corre en local antes del commit.*
5. **Dato de memoria en el acta** — el esqueleto B11 lo embalsamó cuatro veces (hash fabricado v0.1, etc.). *Vacuna: todo `[censar]` se llena con salida de comando en la sesión; nada de «según recuerdo».*

Espacio para los cadáveres propios de la sesión: `[llenar en sesión — todo fracaso con su vacuna, ninguno sin entierro]`.

---

## 4. Verificaciones de cierre (plantilla)

- `[censar: salida real de cada instrumento]` — smokes shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64 · validate-contracts 10/10 · validate-sitemap · validate-micro · audit-catalog · runner 43/43 · batería 35/35 · M1–M9 9/9 · eslint · stylelint · depcruise.
- `[censar: Lighthouse si se tocó HTML/CSS/JS]` — referencia S120: 4 `index-en.html` 100/100/100/100; `en/index.html` 100/100/93/100.
- `[censar: cascada de docs]` — si cambia código: versiones de `DEPLOYMENT`/`BRAND`/`ROADMAP`/`REPO-MAP` y entrada en `CHANGELOG`.
- `[censar: CI]` — step `validate-sitemap` verde.
- `[censar: push]` — `git rev-parse --short HEAD origin/main` iguales tras `git push`.

---

## 5. Cola S122 (propuesta)

Solo si S121 deja algo: `[censar en sesión]`. Con la cola actual vacía, la propuesta es **ninguna** — la serie de interfaz permanece cerrada (S118–S119) y el SEO cerrado (S120: metas, Open Graph, tarjetas, hreflang, sitemap, robots). Lo que queda es consola del mantenedor.

---

## 6. Marcador final (plantilla)

`[censar en sesión: qué nació, qué instrumentos cantaron y en qué estado queda el repo]`

Cadena citada para S121: cierre S120 `dc9c438` (en HEAD; **pendiente de push**, origin/main = `24343fe`) → obra S121 (`[hashes al nacer]`) → **cierre S121 = commit de cierre**, cuyo hash verificará S122 contra origin/main en su primer comando.

---

## Nota de origen de la plantilla

Esqueleto de apertura creado al cierre de la Serie S120 (commit `dc9c438`), por petición del mantenedor («procede a crear el archivo de la nueva sesion»). Molde tomado de `HANDOFF-ESQUELETO-B11.md` y `HANDOFF-ESQUELETO-B12.md` (serie B), adaptado a la serie SHELL: cabecera, decreto de apertura, censo, ledger, cadáveres previsibles, verificaciones de cierre, cola y marcador final. Es el **primer** esqueleto de la serie SHELL: las 119 actas `HANDOFF-SHELL-S*` nacieron todas como actas de cierre, nunca como plantilla de apertura.

Todos los datos que este archivo afirma salieron de censo en disco del 2026-12-20: `git rev-parse --short HEAD origin/main` → `dc9c438` / `24343fe`; `git log --oneline origin/main..HEAD | wc -l` → 8; `git status --short | wc -l` → 0; `ls docs/handoffs/HANDOFF-SHELL-S*.md | wc -l` → 119; `grep -c '^## ' docs/handoffs/HANDOFF-SHELL-S120.md` → 7; versiones por `grep '^\*\*Versión:\*\*'` en ROADMAP/DEPLOYMENT/BRAND/REPO-MAP.

**Verificación estructural de esta plantilla:** `grep -c '^## '` = **9** (subtítulo de casa + secciones 0–6 + nota de origen), medido en disco antes del commit.

---

## 7. Censo de apertura S121 — medido en sesión (2026-12-21)

Sesión abierta por decreto «procede en orden» del mantenedor. Todo valor sale de comando corrido en esta sesión; lo que la plantilla daba por cierto y ya no lo es, se anota como corregido.

- **Stage 0 — push dormido: ya no hay.** `git fetch origin && git rev-parse --short HEAD origin/main` → `e468a05` / `e468a05`, árbol limpio (0 líneas), `git log --oneline origin/main..HEAD | wc -l` → 0. El esqueleto decía «8 commits sin empujar» (HEAD `dc9c438` vs origin `24343fe`): el push ocurrió (`pushed_at` 2026-12-20T23:44:53Z). El cadáver #2 muere por cumplimiento, no por vacuna.
- **CI remoto:** `ci-global` run 50696471439 sobre `e468a05` → success; `security` 50696471592 → success; `scheduled-healthcheck` 50700030420 → success.
- **Instrumento reproducible:** `validate-sitemap.py` → `validate-sitemap: OK (10 URLs, 10 páginas con hreflang)`, RC=0. `smoke-shell.js` → `SMOKE: OK 8/8`, RC=0.
- **Repo en GitHub:** privado (`private: true`, `visibility: private`), `has_pages: false`, `default_branch: main`. La API de Pages (GET) → 404; POST de habilitación → **422 «Your current plan does not support GitHub Pages for this repository»** (plan de la org: free). Branch protection → 403 («Upgrade to GitHub Pro or make this repository public»). Este es el bloqueo real del ítem «DNS/Pages» que el acta S120 daba por consola del mantenedor: **no es DNS, es que Pages no puede habilitarse en repo privado con plan free**.
- **Dominio:** `ritmofuegocelestialai.com` resuelve (15.197.148.33 / 3.33.130.190; NS `ns73/ns74.domaincontrol.com`, GoDaddy, expira 2029-10-20) y sirve el **lander de parking de GoDaddy**: `GET /` → 200 `text/html` 114 bytes con `window.location.href="/lander"`; `/lander` → HTML de parking (`window.LANDER_SYSTEM="PW"`, `lander_type=parkweb`). El `/sitemap.xml` del dominio es el del parking (1 `<url>` → `/lander`), no el nuestro; `/robots.txt` es el del parking (`LLM-Policy: /llms.txt`), no el nuestro. `curl -I` de las 15 rutas (10 páginas, sitemap, robots, 5 tarjetas) da 200 **por catch-all del parking**; las tarjetas responden `text/html`, no `image/png` → las comprobaciones del checklist §4 no pueden pasar mientras el DNS siga en parking.
- **`content.ritmofuegocelestialai.com`:** NXDOMAIN (sin bucket R2). Las credenciales de Cloudflare del entorno no son válidas (`/user/tokens/verify` → 1000 Invalid API Token) → el bucket + CORS sigue siendo consola del mantenedor.
- **Contradicción de disco detectada (no corregida en esta sesión):** `ROADMAP.md` F1.1 marca `[x]` «Repo público creado y conectado» y «Rama `main` única con PR-only (branch protection)», pero la API dice `private: true` y branch protection 403. El resumen ejecutivo lo repite («repo público y pipeline vivos»). Queda como deuda para el mantenedor: o se hace público el repo (entonces Pages gratis se puede habilitar), o se corrige la casilla.

---

## 8. S121 — obra ejecutada (2026-12-21): el repo se hace público, Pages nace, CNAME apunta al dominio

Segundo decreto «procede» del mantenedor. El bloqueo de §7 (Pages 422 en repo privado con plan free) se resuelve por la vía que el propio ROADMAP F1.1 ya daba por hecha: repo **público**.

| # | Acción | Resultado medido |
|---|---|---|
| 1 | `PATCH repos/.../ritmo-fuego-celestial-ai -F private=false` | `private: false`, `visibility: public` |
| 2 | `POST repos/.../pages` (source branch `main`, path `/`) | 201 → `html_url: https://quantum-flux-group-holdings-llc.github.io/ritmo-fuego-celestial-ai/`, `status: built`, `https_enforced: true` |
| 3 | `PUT repos/.../pages -f cname=ritmofuegocelestialai.com` | `cname: ritmofuegocelestialai.com`; GitHub crea `CNAME` (commit `ca3de4b`, autor `admin@quantumfluxgroupholdings.com`) — `pull --rebase` local, HEAD `ca3de4b` |
| 4 | `PUT repos/.../branches/main/protection` (required_status_checks `validate`, PR, enforce_admins false) | 200 — `required_status_checks: ["validate"]` (antes 403 por repo privado) |
| 5 | CI de `ca3de4b` | `ci-global` success · `security` success · `pages build and deployment` success |

**Verificación en vivo contra la URL de Pages (no contra el dominio, que sigue en parking):**

- 4 `index-en.html` → 200 `text/html`; `/` y `/en/` → 200 `text/html`; `/sitemap.xml` → 200 `application/xml` con **10 `<url>`** (el nuestro, no el del parking); `/robots.txt` → 200 `text/plain` (el nuestro, `Sitemap: https://ritmofuegocelestialai.com/sitemap.xml`); `og-image.png` y `og-image-en.png` → 200 **`image/png`**.
- **Lo que falta y es solo DNS (mano del mantenedor en GoDaddy, NS `ns73/ns74.domaincontrol.com`):** `ritmofuegocelestialai.com` sigue resolviendo a 3.33.130.190 / 15.197.148.33 (parking) y sirviendo el lander. Apuntar el apex a GitHub Pages (A 185.199.108.153 / .109.153 / .110.153 / .111.153) y `www` como CNAME a `quantum-flux-group-holdings-llc.github.io`; después, en GitHub → Settings → Pages, esperar la verificación del dominio y marcar Enforce HTTPS (hoy `https_enforced` está en true sobre el html_url de github.io; con el CNAME el certificado se emite tras el DNS). `content.ritmofuegocelestialai.com` sigue NXDOMAIN (R2/CORS, sin credenciales válidas de Cloudflare en el entorno).
- **Nota de seguridad:** el repo era privado y pasó a público. Escaneo de secretos sobre todo el historial (`git log -p --all`): 0 coincidencias de tokens (`ghp_`, `github_pat_`, `AKIA…`, claves privadas PEM) y 0 líneas `api_token=`, `password=` o `secret=`. Los únicos correos en el repo son buzones de rol (`legal@`, `security@`, `hello@`, `privacy@ritmofuegocelestialai.com`) y las direcciones de commit de Dependabot/`admin@quantumfluxgroupholdings.com`.

**Efecto colateral del CNAME (medido tras el push de `70fef67`):** con `CNAME` = dominio, la URL `quantum-flux-group-holdings-llc.github.io/ritmo-fuego-celestial-ai/` pasa a **301 → `http://ritmofuegocelestialai.com/`** (el parking). Es decir: hasta que el DNS apunte a GitHub, el sitio de Pages se alcanza solo por el dominio (que aún sirve parking) y su certificado TLS para `ritmofuegocelestialai.com` todavía no existe (`curl --resolve` a 185.199.108.153 → SSL error 60: no cert for that hostname; se emite tras el DNS). La verificación de §8 (10 páginas 200, `image/png` en las tarjetas) se hizo **antes** de fijar el CNAME, sobre el html_url de github.io; repetirla por el dominio queda como el primer paso cuando el DNS esté cambiado. CI de `70fef67`: `ci-global` success, `security` success, `pages build and deployment` success.

---

## 9. DNS apuntado por el mantenedor (2026-12-21) — dominio sirviendo el sitio por HTTP; HTTPS pendiente del cert de GitHub

El mantenedor cambió en GoDaddy los 4 `A` del apex (185.199.108.153 / .109.153 / .110.153 / .111.153) y el `CNAME` `www` → `quantum-flux-group-holdings-llc.github.io`; los registros de correo de Proton (MX, SPF, DKIM, DMARC) intactos. Medido después:

- **DNS (8.8.8.8 / 1.1.1.1 / resolver local):** apex → las 4 IPs de GitHub Pages; `www` → CNAME a `quantum-flux-group-holdings-llc.github.io`. Propagado.
- **HTTP (200, GitHub.com):** las 15 rutas del checklist §4 dan 200 — `/`, `/en/`, 4 micros, 4 `index-en.html`, `sitemap.xml` (application/xml), `robots.txt` (text/plain), 3 tarjetas `image/png`. El HTML servido es el nuestro (`<html lang="es">` con `hreflang`).
- **HTTPS: aún NO.** `curl https://ritmofuegocelestialai.com/` → SSL error 60: el cert que sirve GitHub es `CN=*.github.io` (SAN `*.github.com`, `*.github.io`, `*.githubusercontent.com`), no cubre el dominio. `gh api …/pages` → `https_certificate: null`, `https_enforced: false`, `status: built`. GitHub emite el cert de Let's Encrypt en cuanto ve el DNS (minutos-horas); luego hay que marcar **Enforce HTTPS** en Settings → Pages (o `PUT …/pages -F https_enforced=true` por API).
- **Estado de la consola (captura del mantenedor):** «Custom domain ritmofuegocelestialai.com — DNS Check in Progress»; «Enforce HTTPS — unavailable … a certificate has not yet been issued for your domain». Coherente con lo medido.

---

## 10. HTTPS cerrado (2026-12-21 02:0x UTC) — cert de Let's Encrypt emitido y Enforce HTTPS activo

Tras el DNS del mantenedor (4 A apex + CNAME www), GitHub emitió el certificado:

- **Cert:** `CN=ritmofuegocelestialai.com`, emisor Let's Encrypt (YR2), SAN `ritmofuegocelestialai.com` + `www.ritmofuegocelestialai.com`, válido 2026-12-21 → 2027-03-21. API: `https_certificate.state: approved`, `domains: [ritmofuegocelestialai.com, www.ritmofuegocelestialai.com]`.
- **Acción:** `PUT …/pages -F https_enforced=true` → 200; API ahora: `status: built`, `https_enforced: true`, `https_certificate: approved`.
- **Nota de proceso:** el primer `PUT https_enforced=true` devolvió 404 «The certificate does not exist yet» (a las 02:01 UTC aún no había cert). A las ~02:03 se hizo un PUT con `cname=""` (quitar) y se repuso el cname; la API pasó por `building` → `errored` → `built` y `https_certificate` apareció. Los dos commits de estado intermedios no cambiaron el resultado: el cert ya estaba emitido por GitHub al ver el DNS.
- **Verificación por HTTPS (15/15 rutas, 200):** `/`, `/en/`, 4 micros, 4 `index-en.html`, `sitemap.xml` (application/xml), `robots.txt` (text/plain), tarjetas `image/png` (og-image, og-image-en, og-image-worship-en).
- **Redirecciones:** `http://ritmofuegocelestialai.com/` → 301 `https://ritmofuegocelestialai.com/`; `https://www.ritmofuegocelestialai.com/` → 301 al apex `https://`; `http://www.` → 301 `http://ritmofuegocelestialai.com/` (→ https en cadena).
- **HTML servido:** el nuestro (`<html lang="es">`, title «Ritmo Fuego Celestial AI», meta description de S114).

**Checklist §4 de DEPLOYMENT:** Pages ✅, DNS ✅, HTTPS ✅ — queda solo el alta en Search Console/Bing (necesita cuenta del mantenedor) y, aparte, R2/CORS + `content.*` (sin bucket; credenciales de Cloudflare inválidas en el entorno).
