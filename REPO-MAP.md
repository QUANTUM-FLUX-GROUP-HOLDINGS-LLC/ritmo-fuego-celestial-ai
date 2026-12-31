# REPO-MAP.md — Árbol del Repositorio Público Comentado
## Ritmo Fuego Celestial AI

**Versión:** 1.17.0
**Última actualización:** 2026-12-31
**Titular:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)

> Este archivo es el mapa del repo público. La regla de canonicidad es VISION.md v1.2.1 (§6.11): una sola versión vigente por documento; las versiones muertas van a `docs/history/` con sufijo `-ARCHIVED`.

```
ritmo-fuego-celestial-ai/
│
├── README.md                        ← Puerta de entrada: misión, reglas de oro, licencias
├── VISION.md                        ← v1.3.0 FUENTE DE VERDAD: 4 piezas, 31 criterios
├── ROADMAP.md                       ← v1.19.0: 6 fases, hitos, presupuesto, progreso real
├── ARCHITECTURE.md                  ← v1.1.0: deriva de VISION, jamás la contradice
├── REPO-MAP.md                      ← Este árbol comentado
├── LICENSE                          ← MIT © Ritmo Fuego Celestial AI LLC (SOLO código)
├── LICENSE-CONTENT.md               ← CC BY-NC-ND 4.0 + addendum anti-voz + C2PA (ADR 0003)
├── SECURITY.md                      ← Reporte privado + voz marcada + CSP + incidentes
├── COMPLIANCE.md                    ← EU AI Act Art. 50, ELVIS Act, GDPR, doble firma
├── MANIFESTO.md                     ← Cara pública: transparencia radical
├── CONTRIBUTING.md                  ← Reglas para contribuidores (aislamiento primero)
├── CODE_OF_CONDUCT.md               ← Normas de convivencia
├── GOVERNANCE.md                    ← Roles, decisiones, doble firma doctrinal
├── CHANGELOG.md                     ← Historial de versiones del repo
├── EXAMPLES-INDEX.md                ← Índice de ejemplos aprobados (43 enlaces, generado por docs/scripts/rebuild-examples-index.sh)
├── EXAMPLES-CHANGELOG.md            ← Changelog narrativo de ejemplos (v1.1.28 preservado, S2026-12-21)
├── REVIEW-CHECKLIST.md              ← Inventario de 4 repos, deduplicado
├── .gitignore                       ← Bloquea binarios (audio/video/imagen), secrets, firmas
├── .editorconfig                    ← utf-8, lf, indentación por tipo de archivo
├── package.json                     ← SOLO devDeps de lint/aislamiento para CI (S109); sin build
├── package-lock.json                ← lockfile commiteado (npm ci en ci-global)
│
│ ══ ESPACIO SHELL (VISION §2.6) — lista cerrada de responsabilidades ══
│    Carga index.json, enruta, pingea health_url, oculta micros caídos.
│    No es producto. Jamás importa código de micros/ (frontera: solo fetch JSON).
│
├── config.json                      ← Shell: SOLO repo_base + content_store_base [V§2.6.3]
├── index.json                       ← Registro global: 4 slots en active (worship/preaching/meditation: built S06-S08; study: built S107; F1.2 2026-12-29)
├── index.html                       ← Shell mínimo: enruta, no renderiza producto
├── en/index.html                    ← Shell en inglés (S118): <base href="/"> + FORCE_LANG='en', og:image → og-image-en.png; S119: RFC_SHELL_EN_LINKS → index-en.html de los micros
├── sitemap.xml                       ← S120: 10 URLs; S2026-12-27 (PR #90): 25 URLs (5 idiomas × 5 páginas) con xhtml:link alternates; derivado de los hreflang
├── robots.txt                        ← S120: Allow / + Sitemap apuntando al sitemap.xml
├── CNAME                             ← S121: ritmofuegocelestialai.com — dominio de GitHub Pages (creado por la API al fijar el cname)
├── 404.html                         ← S122: página no encontrada propia (noindex, sin hreflang, enlaces a / y /en/)
├── styles.css                       ← Estilos SOLO del shell (neutral)
├── script.js                        ← Routing + render de lista de micros
├── engine.js                        ← Capa de salud GLOBAL: pings paralelos, timeout 5 s
├── maintenance.js                   ← Health check periódico 30-60 s + msg. mantenimiento
├── i18n/                            ← SOLO shell (los micros traen la suya)
│   ├── es.json                      ← título, error global, msg de mantenimiento
│   └── en.json
│
├── micros/                          ← Fase 3 VIVA: 4 de 4 slots construidos (S06–S08, S107).
│   ├── README.md                    ← Estado de los 4 slots + contrato §2.6.2 + criterios §2.6.4
│   ├── ritmo-worship/               ← S06: 6 tracks, i18n es/en/pt/zh/hi (PR #90), chips de género, favoritos; S119: index-{en,pt,zh,hi}.html; health.json (F1.2)
│   ├── ritmo-preaching/             ← S07: 5 sermones, transcript-engine.js (delta); S119: index-{en,pt,zh,hi}.html; health.json (F1.2)
│   ├── ritmo-meditation/            ← S08: 9 meditaciones (es×4,ar,en,hi,zh,pt), loop/fade (delta); S119: index-{en,pt,zh,hi}.html; health.json (F1.2)
│   └── ritmo-study/                 ← S107 (ADR 0004, F6.5): 4º micro vivo; S119: index-{en,pt,zh,hi}.html; health.json (F1.2)
│
├── legal/                           ← Contratos y firmas [V§6.5, R-F0.1]
│   ├── contracts/
│   │   ├── LEVEL-1-REVIEWER-CONTRACT.md   ← Marco N1: doble firma (ling.+doctrinal), PR-only
│   │   ├── VOICE-CESSION-CONTRACT.md      ← 🔴 BLOQUEANTE: cesión de voz del titular
│   │   │                                     (sin firma no se genera audio)
│   │   ├── annexes/                        ← 5 anexos Nivel 1 (es,en,pt,zh,hi)
│   │   │   ├── SPANISH-APPENDIX.md         ← v1.1.1 con sección 5bis (doctrinal)
│   │   │   ├── ENGLISH-APPENDIX.md         ← plantilla 1.1.0 (v1.1.1 en P10-A..D, 2026-12-30)
│   │   │   ├── PORTUGUESE-APPENDIX.md      ← ⚠️ asesoría legal por jurisdicción
│   │   │   ├── CHINESE-APPENDIX.md         ← ⚠️ asesoría legal local OBLIGATORIA
│   │   │   └── HINDI-APPENDIX.md           ← ⚠️ asesoría legal local OBLIGATORIA
│   │   └── signatures/                     ← vacío por diseño: .gitkeep + README.md (firmas fuera del repo, por hash — S2026-12-21)
│   ├── volunteer-agreements/
│   │   └── LEVEL-2-VOLUNTEER-AGREEMENT.md  ← N2: ar,fr,ru,ja,de; maintainer_approval
│   └── checklists/                         ← Citados por TODOS los _meta.doctrinal_review
│       ├── preaching-v1.md                 ← Fidelidad bíblica, ortodoxia, humildad
│       ├── meditation-v1.md               ← + guardas: sin promesas de curación
│       ├── worship-v1.md                   ← + red flags de letras (LYRICS-GUIDELINES)
│       └── study-v1.md                     ← ADR 0004: suelo niceno, disputas etiquetadas, copyright bíblico PD (regla dura)
│
├── shared/                          ← Contratos + tooling. NADA aquí corre en el
│                                      navegador del usuario [V§2.7]
│   ├── contracts/                   ← JSON Schema NO ejecutable (ajv en CI)
│   │   ├── metadata.schema.json     ← album, hashes, watermark_id, changelog ≤ 10
│   │   ├── manifest.schema.json     ← tracks por álbum (watermark_id 100%)
│   │   ├── index.schema.json
│   │   ├── health.schema.json
│   │   ├── config.schema.json
│   │   ├── timeline.schema.json     ← meditación: silencio ≥ 50%
│   │   └── preaching-timeline.schema.json
│   ├── i18n-global/                 ← Textos legales PUBLICADOS (lo aprobado viaja
│   │   │                               del maestro staging vía sync; NUNCA al revés)
│   │   ├── es.json                  ← FUENTE canónica (español)
│   │   ├── en.json                  ← Inglés (PR #90, S2026-12-27)
│   │   ├── pt.json                  ← Portugués (PR #90, S2026-12-27)
│   │   ├── zh.json                  ← Mandarín (PR #90, S2026-12-27)
│   │   └── hi.json                  ← Hindi (PR #90, S2026-12-27)
│   └── tooling/                     ← Herramientas build/lint/CI
│       ├── eslint.config.mjs        ← no-restricted-imports BIDIRECCIONAL (en CI, S109)
│       ├── .stylelintrc.json        ← sin @import externo; vars CSS con prefijo por espacio (en CI, S109)
│       ├── dependency-cruiser.cjs   ← aislamiento entre espacios (en CI, S109)
│       ├── validate-micro.sh
│       ├── validate-manifest.sh
│       ├── validate-timeline-ci.sh
│       ├── scripts/
│       │   ├── audit-catalog.py    ← Bijection disco↔catalogo por micro (juez S09)
│       │   ├── validate-i18n-parity.py ← parity de claves entre idiomas (S2026-12-30)
│       │   ├── validate-contracts.py ← JSON vivos vs schemas (S108)
│       │   └── validate-sitemap.py ← sitemap.xml ↔ hreflang de las páginas (S120); canonical y 404.html (S122)
│       │   └── validate-jsonld.py  ← JSON-LD de las 10 páginas ↔ HTML (S123)
│       │   └── validate-csp.py     ← CSP en <meta> de las 11 páginas ↔ HTML, hashes derivados (S124)
│       └── tests/                   ← Smokes de exit real (CI steps)
│           ├── smoke-shell.js       ← 8/8: degradación, toggle, idempotencia, built≠vida (S110), en-links (S119)
│           ├── smoke-micro-worship.js       ← 11/11: boot aislado, i18n, chips, favoritos, vacío (S113)
│           ├── smoke-micro-preaching.js      ← 12/12: + delta transcript fail-graceful, vacío (S113)
│           ├── smoke-micro-meditation.js     ← 13/13: + delta loop/fade con reloj, vacío (S113)
│           ├── smoke-micro-study.js          ← 14/14: + delta progreso por parte (S107), vacío (S113)
│           └── smoke-micro-export.js         ← 64/64: canal de export de los 4 micros (S27/S107)
│
├── docs/
│   ├── repo-map.md → MOVIDO a la raíz como REPO-MAP.md (canonicidad)
│   ├── BACKUP.md · DEPLOYMENT.md · DONATIONS.md · MONITORING.md · FAQ.md
│   ├── PIPELINE-OPS.md · STAGING.md · TRANSLATION.md
│   ├── GENRES.md · LANGUAGES.md · BRAND.md · PROMO.md
│   ├── brand-assets/               ← logo.svg · favicon.svg · badge-ai.svg + 10 tarjetas og-image*.png 1200×630 (S114/S116/S117; únicas excepciones binarias, en .gitignore)
│   ├── THEOLOGICAL-REVIEW.md       ← 5 filtros + doble firma (VISION §9.5)
│   ├── runbook.md                  ← 8 procedimientos: caída R2, health, leak de
│   │                                 secret, workflow colgado + auditoría watermark
│   ├── README-DOWNLOAD-template.txt ← Art. 50: etiquetado perceptible por descarga
│   ├── scripts/                    ← Validadores de timelines + generador del índice
│   │   ├── validate_timeline.py · test_validate_timeline.py
│   │   ├── rebuild-examples-index.sh ← regenera EXAMPLES-INDEX.md (idempotente, S2026-12-21)
│   │   └── VALIDATOR-V1.{1,2,3}-*-EVIDENCE.md
│   ├── decisions/                  ← ADRs
│   │   ├── 0000-template.md             ← Plantilla de ADR
│   │   ├── 0001-micros-por-vertical.md   ← 3 verticales + shell (§2.6)
│   │   ├── 0002-audioseal-python.md     ← Watermark fail-closed, paso Python
│   │   ├── 0003-c2pa-content-credentials.md ← C2PA fail-open + checklist F0.4
│   │   ├── 0004-study-vertical.md       ← Suelo niceno, disputas etiquetadas, PD
│   │   ├── 0005-multi-repo-i18n-governance.md ← Gobernanza multi-repo de i18n
│   │   ├── 0006-pipeline-mixto-js-python.md ← Pipeline mixto JS+Python (ADR 0006, S2026-12-21)
│   │   ├── 0007-analitica-privacy-first.md ← Analítica privacy-first (Plausible default, PostHog escape, S2026-12-21)
│   │   ├── 0008-no-locize-git-pr.md      ← No Locize: Git + PR (S2026-12-28)
│   │   ├── 0009-r2-content-store.md      ← R2 como Content Store (S2026-12-29)
│   │   ├── 0010-github-pages-hosting.md  ← GitHub Pages hosting (S2026-12-29)
│   │   ├── 0011-csp-lista-cerrada.md     ← CSP lista cerrada (S2026-12-30)
│   │   └── README.md                     ← Índice de ADRs
│   ├── history/                    ← Versiones muertas, sufijo -ARCHIVED (V§6.11)
│   │   └── README.md               ← Creado 1dd47cf (S2026-12-30-13)
│   ├── handoffs/                   ← Actas de sesión: INDEX.md + CONTINUITY.md + SESSION-TEMPLATE.md + README.md + activos (ADDENDUM-S39-FIX, C2PA-F04-CENSO-B12, SOURCES-ZH-HI-B11-CENSO, i18n-signature-example.json) + sesiones activas (SESSION-2026-12-31-01, -30-18, -30-17) + archive/{shell,original,esqueleto,sessions} (sessions hasta 2026-12-30-16)
│   ├── runbooks/                   ← Runbooks operativos
│   │   ├── F1.2-F2.1-r2-deploy-health.md ← Cierre F1.2 (R2 + custom domain + CORS + health)
│   │   └── F2.1-smoke-test-camino-feliz.md ← Smoke test del camino feliz (bloqueado por es.json draft)
│   ├── prompts/                    ← Prompts maestros del pipeline
│   │   ├── LYRICS-GUIDELINES.md    ← 5 filtros + géneros; ejemplos CUMPLEN sus reglas
│   │   ├── PROMPT-LYRICS-MASTER.md
│   │   ├── PROMPT-PREACHING-MASTER.md    ← convención PREACHING
│   │   ├── PROMPT-MEDITATION-MASTER.md
│   │   └── PROMPT-STUDY-MASTER.md        ← ADR 0004: estudio expositivo
│   └── examples/                   ← Ejemplos aprobados (43 + README, referencia del pipeline)
│       ├── README.md               ← Índice de ejemplos (P12-A/B)
│       ├── EXAMPLE-WORSHIP-APPROVED.md · -ENGLISH-POP · -ENGLISH-ROCK · -PORTUGUESE-GOSPEL · -PORTUGUESE-REVERENTE · -SPANISH-BALADA (6)
│       ├── EXAMPLE-PREACHING-APPROVED.md · -ARABIC · -CHILDREN-ENGLISH · -JOB-40MIN · -PORTUGUESE (5)
│       ├── EXAMPLE-MEDITATION-APPROVED.md · -ARABIC · -CHILDREN · -ENGLISH · -HINDI · -MANDARIN · -MORNING · -PORTUGUESE · -TEEN (9)
│       └── EXAMPLE-STUDY-ROMANOS-01..08 (es) + -ROMANS-01..08 (en/pt/hi/zh) (23)
│
├── i18n/                            ← (ver espacio shell arriba)
│
└── .github/
    ├── workflows/                   ← SOLO VALIDACIÓN/MONITOREO del repo público.
    │   │                               Los publish-*.yml viven en el repo PIPELINE.
    │   ├── ci-global.yml           ← push/PR: lint (eslint/stylelint/depcruise), JSON, schemas, aislamiento
    │   ├── validate-timeline.yml   ← Batería + runner de timelines (43 ejemplares)
    │   ├── scheduled-healthcheck.yml ← CRON 45 min: health_url de micros + shell
    │   ├── validate-manifests.yml  ← Manifiestos modificados en el PR
    │   ├── validate-legal-i18n.yml ← _meta completo: doble firma + contract_ref
    │   ├── validate-index.yml      ← index.json ↔ health_url (S2026-12-29)
    │   ├── validate-examples-index.yml ← idempotencia EXAMPLES-INDEX.md ↔ docs/examples/ (S2026-12-21)
    │   ├── sync-to-public.yml      ← sync maestro staging → público (endurecido, exit 1; regla 6; smoke feliz pendiente)
    │   └── security.yml            ← Secret scanning, Dependabot, Scorecard
    ├── dependabot.yml              ← SCA semanal
    └── CODEOWNERS                  ← @maximumflashpower: LICENSE*, SECURITY.md,
                                        COMPLIANCE.md, legal/, shared/contracts/
```

## Reglas del mapa

1. **Canonicidad:** una sola versión vigente por documento; lo muerto va a `docs/history/*-ARCHIVED.md`.
2. **Naming:** nombres de archivo en inglés; vertical de predicación = PREACHING en todos los nombres nuevos (VISION §6.11).
3. **Espacios:** shell (raíz) / micros / shared — cada uno con régimen propio; frontera = fetch JSON, nunca imports.
4. **Binarios:** cero audio/video/imagen en este repo (VISION §4.3); `.gitignore` lo impone.
5. **Este mapa se actualiza en cada fase** — si un archivo existe en disco pero no aquí (o viceversa), el REPO-MAP miente y hay que corregirlo en el mismo commit.

---

**Versión:** 1.17.0
**Última actualización:** 2026-12-31
**Cambios vs 1.16.0 (S2026-12-31):** actualización a estado real 2026-12-31: ADRs 0000/0008–0011 + README; docs/history/README.md (1dd47cf); docs/runbooks/ (F1.2-F2.1, F2.1-smoke-test); docs/examples/ 43+README; shared/i18n-global/ 5 idiomas (PR #90); micros i18n 5 idiomas + health.json + index-{en,pt,zh,hi}.html; workflows sync-to-public/validate-index/validate-examples-index; scripts validate-i18n-parity/csp/jsonld; index.json 4 micros active; sitemap 25 URLs; docs/handoffs/ sesiones actuales + CONTINUITY + i18n-signature-example.json; annexes v1.1.1. Cabecera unificada a 1.17.0.
**Cambios vs 1.15.0 (S2026-12-21):** + ADRs 0006 (pipeline mixto JS+Python) y 0007 (analítica privacy-first) en `docs/decisions/`.
**Cambios vs 1.14.0 (S2026-12-21):** + validate-examples-index.yml en workflows; + EXAMPLES-CHANGELOG.md en raíz; + docs/scripts/rebuild-examples-index.sh; signatures/ vacío por diseño (.gitkeep + README.md); docs/handoffs/ con INDEX.md + activos + archive/ (167 históricos) + SESSION-2026-12-21.md; versiones en árbol: VISION.md v1.3.0, ROADMAP.md v1.19.0.
**Licencia del código:** MIT
**Licencia del contenido:** CC BY-NC-ND 4.0 + addendum anti-voz
