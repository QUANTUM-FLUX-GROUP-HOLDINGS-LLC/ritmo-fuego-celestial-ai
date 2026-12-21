# HANDOFF-ESQUELETO-S122.md — Serie S122: [pendiente de decreto del mantenedor] — plantilla de apertura

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-21 (plantilla pre-sesión)
**Versión:** 0.1 — esqueleto de apertura de la serie SHELL al cierre de S121. Stage 0 ya corrido en la sesión de redacción (HEAD = origin/main = `45e5ad3`, árbol limpio, 0 por delante). Todo dato pendiente va marcado `[censar]`; ningún dato de memoria entra a esta acta.

**Regla de la casa:** la cola de código está **vacía** desde S120. S122 no tiene obra propuesta: solo abre si el mantenedor decreta — un cargo de consola (Search Console/Bing, R2+CORS, audio F2.1, cargos legales) o una pieza nueva de código que él decida.

---

## 0. Decreto de apertura

Sin charter comiteado en disco y sin cola S121 abierta (`HANDOFF-SHELL-S121.md` §5: «Nada de código: la cola está vacía desde S120»). La sesión S122 abre **solo por decreto directo del mantenedor**. Antes del primer comando, el decreto fija:

1. **Stage 0 — push verificado en la apertura (obligatorio como primer acto).** `git fetch origin` corrido al redactar esta plantilla: `HEAD` = `45e5ad3` (cierre S121) y `origin/main` = `45e5ad3`, árbol limpio, 0 commits por delante (`git log --oneline origin/main..HEAD | wc -l` → 0). No hay push dormido: el cadáver #2 de S121 muere otra vez por cumplimiento. La primera acción de S122 es repetir el `git fetch` + `git rev-parse --short HEAD origin/main` y confirmar que sigue igual antes de tocar nada.
2. **Obra: la que dicte el mantenedor.** No hay cola de código. Si no hay decreto, la sesión no existe (decreto S106: cadencia baja).
3. **Lo único que queda del deploy es consola del mantenedor:** alta en Search Console/Bing (propiedad `https://ritmofuegocelestialai.com/`, verificar y enviar `https://ritmofuegocelestialai.com/sitemap.xml`). El resto del checklist §4 de DEPLOYMENT está marcado: Pages [x], DNS [x], HTTPS [x].
4. **Cargos de consola vivos (no son código):** bucket R2 + CORS (F1.2, `content.ritmofuegocelestialai.com` sigue NXDOMAIN); audio real F2.1 (`sha256` en `PLACEHOLDER-UNTIL-PIPELINE-F2-1`); monitor externo F1.6; secrets del repo pipeline (`PUBLIC_REPO_TOKEN`); asesoría legal zh/hi; namespace GitHub; escaneo del PDF de firma; segundo clic del pantry (`rfc-preaching-*`); migración de org (Enmienda 2 ADR 0003).

---

## 1. Censo de apertura (medido al redactar, 2026-12-21 — re-verificar en sesión)

- **Stage 0:** `git fetch origin` → `rev-parse --short HEAD` = `45e5ad3`, `rev-parse --short origin/main` = `45e5ad3`, `git log --oneline origin/main..HEAD | wc -l` → 0, `git status --short | wc -l` → 0.
- **CI de `45e5ad3` (gh run list):** `ci-global` 50715693216 success · `security` 50715693276 success · `pages build and deployment` 50715691510 success (2026-12-21T02:38Z).
- **Handoffs:** `HANDOFF-SHELL-S*.md` → **120** (S01–S110, S112–S121; S111 no existe — hueco histórico, no regenerar). `.md` totales en `docs/handoffs/` → 171. Acta de cierre `HANDOFF-SHELL-S121.md` → 8 secciones `##`. Esqueletos de la casa → 3 antes de este (B11, B12, S121).
- **Versiones vigentes:** `ROADMAP.md` 1.14.0 · `DEPLOYMENT.md` 1.8.0 · `BRAND.md` 1.6.0 · `REPO-MAP.md` 1.11.0 · `CHANGELOG.md` con la entrada «Serie S121» arriba (2026-12-21).
- **Instrumentos, corridos en esta sesión de redacción (todos RC=0):** validate-sitemap (`OK (10 URLs, 10 páginas con hreflang)`) · smoke-shell 8/8 · worship 11/11 · preaching 12/12 · meditation 14/14 · study 14/14 · export 64/64 · validate-micro (`OK`) · audit-catalog (`OK`) · validate-contracts (`OK (10 archivos)`) · runner de timelines (`OK — 43/43`) · batería de tests (`OK`) · lint (`eslint` + `stylelint` + `depcruise`: `no dependency violations found (30 modules, 10 dependencies cruised)`).
- **Sitio en producción (medido por HTTPS en esta sesión):** 15/15 rutas 200 — `/`, `/en/`, 4 `/micros/ritmo-*/`, 4 `/micros/ritmo-*/index-en.html` → `text/html; charset=utf-8`; `/sitemap.xml` → `application/xml`; `/robots.txt` → `text/plain; charset=utf-8`; `/docs/brand-assets/og-image.png`, `og-image-en.png`, `og-image-worship-en.png` → `image/png`. `http://ritmofuegocelestialai.com/` → 301 `https://ritmofuegocelestialai.com/`; `https://www.ritmofuegocelestialai.com/` → 301 apex. API de Pages: `status: built`, `cname: ritmofuegocelestialai.com`, `https_certificate.state: approved`, `expires_at: 2027-03-20`, `https_enforced: true`. `content.ritmofuegocelestialai.com` → NXDOMAIN.
- **Nota de ruta:** las tarjetas sociales no viven en la raíz del dominio sino en `/docs/brand-assets/` (así las cablea el `og:image` de las páginas): `https://ritmofuegocelestialai.com/og-image.png` → 404; la ruta correcta da 200 `image/png`.

---

## 2. Obra de la serie (ledger — plantilla)

| # | Hash | Obra |
|---|---|---|
| 1 | `[al nacer]` | `[la que dicte el decreto del mantenedor; si no hay decreto, esta tabla queda vacía y la sesión no se abre]` |
| 2 | *(cierre)* | CHANGELOG + acta `HANDOFF-SHELL-S122.md` v1.0 (este esqueleto no se sobreescribe: el acta de cierre es archivo nuevo) + push autoverificado |

Reglas heredadas, honradas en letra:
- **Canonicidad:** una sola versión vigente por documento; lo muerto va a `docs/history/*-ARCHIVED.md`.
- **Nada se afirma sin medir:** todo hash, conteo y versión sale de `git rev-parse` / `grep` / corrida real en la sesión; lo no corrido va marcado `[censar]`.
- **Sin trabajo fabricado:** la cola vacía no se rellena con cosmética. Si el mantenedor no decreta, no hay sesión (decreto S106).
- **Cierre con push:** tras el commit de cierre, `git push origin main && git fetch origin && git rev-parse --short HEAD origin/main` — ambos iguales; el hash de cierre es el que recibe S123 (si la hay).

---

## 3. Cadáveres previsibles (vacunas pre-cargadas)

1. **La cola inventada** — con la cola de código vacía, la tentación es abrir sesión «por rutina» y fabricar una pieza cosmética para justificarla. *Vacuna: sin decreto no hay sesión; si hay sesión, hay obra concreta y medible — o no se abre.*
2. **El cierre que no llegó al remoto** — S121 cerró con push verificado (`45e5ad3` = origin/main), pero el push dormido ha reincidido en la serie. *Vacuna: Stage 0 con `git fetch` + `git rev-parse` antes de cualquier obra.*
3. **Versiones desincronizadas** — tocar un HTML y no subir la versión del doc que lo describe (o al revés): la cascada `DEPLOYMENT`/`BRAND`/`ROADMAP`/`REPO-MAP` existe desde S112. *Vacuna: censo de versiones en §1 y verificación en §4.*
4. **La verificación contra el dominio sin ruta correcta** — las tarjetas `og:image` cuelgan de `/docs/brand-assets/`, no de la raíz; un `curl` a la raíz da 404 y parece caída. *Vacuna: la ruta sale del `og:image` de la propia página, no de la memoria.*
5. **El sitemap que se queda atrás** — si S122 añade o renombra una página con `hreflang` y no la mete en `sitemap.xml`, `validate-sitemap.py` (en CI) falla. *Vacuna: el validador es el juez; se corre en local antes del commit.*
6. **Dato de memoria en el acta** — todo `[censar]` se llena con salida de comando en la sesión; nada de «según recuerdo».

Espacio para los cadáveres propios de la sesión: `[llenar en sesión — todo fracaso con su vacuna, ninguno sin entierro]`

---

## 4. Verificaciones de cierre (plantilla)

- `[censar: salida real de cada instrumento]` — validate-sitemap · smoke-shell · worship · preaching · meditation · study · export · validate-contracts · validate-micro · audit-catalog · runner · batería · lint.
- `[censar: Lighthouse si se tocó HTML/CSS/JS]` — referencia S120/S121: 4 `index-en.html` 100/100/100/100; `en/index.html` 100/100/93/100.
- `[censar: cascada de docs]` — si cambia código: versiones de `DEPLOYMENT`/`BRAND`/`ROADMAP`/`REPO-MAP` y entrada en `CHANGELOG`.
- `[censar: CI]` — `ci-global`, `security` y `pages build and deployment` verdes en el cierre.
- `[censar: push]` — `git rev-parse --short HEAD origin/main` iguales tras `git push`.

---

## 5. Cola S122 (propuesta)

Ninguna. La cola de código está vacía desde S120; S121 solo tocó consola (repo público, Pages, CNAME, DNS, HTTPS). Lo que queda es consola del mantenedor: alta en Search Console/Bing, bucket R2 + CORS. Si el mantenedor mueve la consola, S122 puede ser de verificación (los `curl` de las rutas tras el alta) o de código nuevo que él decida.

---

## 6. Marcador final (plantilla)

`[censar en sesión: qué nació, qué instrumentos cantaron y en qué estado queda el repo]`

Cadena citada para S122: cierre S121 `45e5ad3` (en HEAD y origin/main, CI verde) → obra S122 (`[hashes al nacer]`) → **cierre S122 = commit de cierre**, cuyo hash verificará S123 contra origin/main en su primer comando.

---

## Nota de origen de la plantilla

Esqueleto de apertura creado al cierre de la Serie S121 (commit de cierre `45e5ad3`), por decreto «procede» del mantenedor. Molde tomado de `HANDOFF-ESQUELETO-S121.md` (serie SHELL) y `HANDOFF-ESQUELETO-B12.md` (serie B). Es el **segundo** esqueleto de la serie SHELL: el primero fue S121.

Todos los datos que este archivo afirma salieron de censo en disco y en vivo del 2026-12-21: `git rev-parse --short HEAD` y `origin/main` → `45e5ad3` / `45e5ad3`; `git log --oneline origin/main..HEAD | wc -l` → 0; `git status --short | wc -l` → 0; `ls docs/handoffs/HANDOFF-SHELL-S*.md | wc -l` → 120; `ls docs/handoffs/*.md | wc -l` → 171; `grep -c '^## ' docs/handoffs/HANDOFF-SHELL-S121.md` → 8; versiones por `grep '^\*\*Versión:\*\*'` en ROADMAP/DEPLOYMENT/BRAND/REPO-MAP; `gh run list --limit 6` → corridas 50715693216 / 50715693276 / 50715691510 sobre `45e5ad3`; `curl -sS -o /dev/null -w '%{http_code} %{content_type}'` sobre las 15 rutas del dominio → 200; `gh api …/pages` → `status: built`, `https_certificate.state: approved`, `https_enforced: true`.

**Verificación estructural de esta plantilla:** `grep -c '^## '` = **9** (subtítulo de casa + secciones 0–6 + nota de origen).
