# REVIEW-CHECKLIST.md — Inventario Maestro de Archivos (4 Repos)
## Ritmo Fuego Celestial AI

**Versión:** 2.0.0
**Última actualización:** 2026-11-23
**Titular:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)

> Inventario deduplicado y repartido en los **4 repos reales** (VISION §7). Este checklist es la referencia de estado; el REPO-MAP.md es el árbol del repo público vigente.

---

## 0. Reglas del inventario

1. **Reparto por repo:** los `publish-*.yml`, `pipeline/`, `package.json` y `i18n-staging/` viven en repos **privados** — NUNCA en el repo público (VISION §7.1, §6.7).
2. **Un archivo, una ubicación:** `compute-hashes.js` y `validate-text.js` viven en `pipeline/shared/` — sin copia en `shared/tooling/` (el repo público no ejecuta hash).
3. **Canonicidad:** un solo contrato marco (`LEVEL-1-REVIEWER-CONTRACT.md`), un solo anexo por idioma (`{IDIOMA}-APPENDIX.md`), `signatures/` unificada.
4. **Fantasmas marcados:** lo inexistente va a la sección pendientes con 👻, nunca listo como hecho.
5. **Naming:** nombres de archivo en inglés; la vertical de predicación es PREACHING en todos los nombres nuevos; el término antiguo está abolido del proyecto (VISION §6.11).

**Leyenda:** ⏳ por crear · ✅ contenido en repo · 🔴 crítico · 👻 fantasma (no existe, está pendiente de crear) · 📁 carpeta

---

## REPO 1 — `ritmo-fuego-celestial-ai` (PÚBLICO)

### 1.1 Raíz
| # | Archivo | Estado | Notas |
|---|---------|--------|-------|
| 1 | `LICENSE` | ✅ | MIT © Ritmo Fuego Celestial AI LLC |
| 2 | `LICENSE-CONTENT.md` | ✅ | v1.1.0 — CC BY-NC-ND + anti-voz + C2PA |
| 3 | `SECURITY.md` | ✅ | v1.1.1 |
| 4 | `COMPLIANCE.md` | ✅ | v1.1.0 — Art. 50 + doble firma |
| 5 | `MANIFESTO.md` | ✅ | v1.1.0 — cara pública |
| 6 | `CONTRIBUTING.md` | ⏳ | aislar primero (§2.3/§2.6) |
| 7 | `CODE_OF_CONDUCT.md` | ⏳ | — |
| 8 | `GOVERNANCE.md` | ⏳ | roles + doble firma |
| 9 | `CHANGELOG.md` | ⏳ | — |
| 10 | `VISION.md` | ✅ | v1.2.1 — fuente de verdad |
| 11 | `ROADMAP.md` | ✅ | v1.2.1 — progreso real |
| 12 | `ARCHITECTURE.md` | ✅ | v1.1.0 — deriva de VISION |
| 13 | `REPO-MAP.md` | ✅ | v1.1.0 — árbol comentado |
| 14 | `EXAMPLES-INDEX.md` | ✅ | v1.1.1 — cobertura real |
| 15 | `REVIEW-CHECKLIST.md` | ✅ | este archivo |
| 16 | `.gitignore` | ✅ | bloquea binarios/secrets/firmas |
| 17 | `.editorconfig` | ✅ | — |

### 1.2 Espacio Shell (raíz)
| # | Archivo | Estado | Notas |
|---|---------|--------|-------|
| 18 | `config.json` | ✅ | repo_base + content_store_base |
| 19 | `index.json` | ✅ | 3 micros, status: pending hasta F3 |
| 20 | `index.html` | ⏳ | enruta, no renderiza producto |
| 21 | `styles.css` | ⏳ | neutro |
| 22 | `script.js` | ⏳ | routing + lista |
| 23 | `engine.js` | ⏳ | pings paralelos, timeout 5s |
| 24 | `maintenance.js` | ⏳ | ciclo 30-60s |
| 25 | `i18n/es.json` + `en.json` | ✅ | mínimo del shell |
| 26 | `micros/README.md` | ✅ | placeholder 3 slots + contrato §2.6.2 |

### 1.3 Legal
| # | Archivo | Estado | Notas |
|---|---------|--------|-------|
| 27 | `legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md` | ⏳ (texto v1.1.0 aprobado) | doble firma 5bis, PR-only |
| 28 | `legal/contracts/VOICE-CESSION-CONTRACT.md` | ✅ texto v1.0.0 | 🔴 **firma pendiente = bloqueante** |
| 29 | `legal/contracts/annexes/SPANISH-APPENDIX.md` | ⏳ (texto v1.1.1 aprobado) | con sección 5bis |
| 30-33 | `annexes/{ENGLISH,PORTUGUESE,CHINESE,HINDI}-APPENDIX.md` | ⏳ (plantillas 1.1.0 aprobadas) | zh/hi 🔴 asesoría local |
| 34 | `legal/volunteer-agreements/LEVEL-2-VOLUNTEER-AGREEMENT.md` | ✅ | v1.1.0 — ar,fr,ru,ja,de |
| 35 | `legal/checklists/preaching-v1.md` | ✅ | doctrinal |
| 36 | `legal/checklists/meditation-v1.md` | ✅ | + guardas médicas |
| 37 | `legal/checklists/worship-v1.md` | ✅ | + red flags letras |
| 38 | 📁 `legal/contracts/signatures/` | 📁 | PDFs firmados, sin branches |

### 1.4 Shared
| # | Archivo | Estado | Notas |
|---|---------|--------|-------|
| 39 | `shared/contracts/metadata.schema.json` | ✅ | watermark_id determinista |
| 40 | `shared/contracts/manifest.schema.json` | ✅ | watermark_id en 100% tracks |
| 41 | `shared/contracts/index.schema.json` | ✅ | — |
| 42 | `shared/contracts/health.schema.json` | ✅ | — |
| 43 | `shared/contracts/config.schema.json` | ✅ | — |
| 44 | `shared/contracts/timeline.schema.json` | ✅ | silencio ≥ 50% |
| 45 | `shared/contracts/preaching-timeline.schema.json` | ✅ | capítulos |
| 46 | `shared/i18n-global/es.json` | ✅ | fuente canónica + _meta |
| 47 | `shared/i18n-global/{29 idiomas}.json` | ⏳ | F4/F6, solo idiomas aprobados |
| 48 | `shared/tooling/eslint.config.mjs` | ✅ | bidireccional |
| 49 | `shared/tooling/.stylelintrc.json` | ✅ | — |
| 50 | `shared/tooling/dependency-cruiser.cjs` | ✅ | 4 reglas |
| 51 | `shared/tooling/validate-micro.sh` | ✅ | ejecutable |
| 52 | `shared/tooling/validate-manifest.sh` | ✅ | ajv |

### 1.5 Docs
| # | Archivo | Estado | Notas |
|---|---------|--------|-------|
| 53 | `docs/GENRES.md` | ⏳ | 52 géneros |
| 54 | `docs/LANGUAGES.md` | ⏳ | 30 idiomas + niveles |
| 55 | `docs/STAGING.md` | ⏳ | 4 repos |
| 56 | `docs/TRANSLATION.md` | ⏳ | flujo TMS |
| 57 | `docs/THEOLOGICAL-REVIEW.md` | ⏳ | 5 filtros + doble firma |
| 58 | `docs/DEPLOYMENT.md` | ⏳ | — |
| 59 | `docs/MONITORING.md` | ⏳ | 3 capas |
| 60 | `docs/BACKUP.md` | ⏳ | R2+B2+local |
| 61 | `docs/DONATIONS.md` | ⏳ | fiscalidad LLC |
| 62 | `docs/FAQ.md` | ⏳ | — |
| 63 | `docs/BRAND.md` | ⏳ | — |
| 64 | `docs/PROMO.md` | ⏳ | — |
| 65 | `docs/runbook.md` | ✅ | 8 procedimientos + auditoría watermark |
| 66 | `docs/README-DOWNLOAD-template.txt` | ✅ | Art. 50 |
| 67 | `docs/decisions/0001-micros-por-vertical.md` | ✅ | — |
| 68 | `docs/decisions/0002-audioseal-python.md` | ⏳ (texto aprobado) | — |
| 69 | `docs/decisions/0003-c2pa-content-credentials.md` | ⏳ (texto aprobado) | checklist F0.4 |
| 70 | 📁 `docs/history/` | 📁 | versiones muertas |
| 71 | `docs/prompts/LYRICS-GUIDELINES.md` | ⏳ (texto v1.3.0 aprobado) | — |
| 72 | `docs/prompts/PROMPT-LYRICS-MASTER.md` | ⏳ (texto v1.1.0 aprobado) | — |
| 73 | `docs/prompts/PROMPT-PREACHING-MASTER.md` | ⏳ (texto v1.1.0 aprobado) | benchmark §4bis |
| 74 | `docs/prompts/PROMPT-MEDITATION-MASTER.md` | ⏳ (texto v1.1.0 aprobado) | — |
| 75 | `docs/prompts/PROMPT-STUDY-MASTER.md` | ⏳ (texto v1.1.0 aprobado) | benchmark Salmo 119 + asesoría legal hi |
| 76-118 | `docs/examples/EXAMPLE-*.md` (43) | ⏳ (textos v1.1.x aprobados) | ver EXAMPLES-INDEX |

### 1.6 .github (repo público = solo validación)
| # | Archivo | Estado | Notas |
|---|---------|--------|-------|
| 87 | `.github/workflows/ci-global.yml` | ✅ | en vivo en GitHub |
| 88 | `.github/workflows/scheduled-healthcheck.yml` | ✅ | cron 45 min |
| 89 | `.github/workflows/validate-manifests.yml` | ✅ | — |
| 90 | `.github/workflows/validate-legal-i18n.yml` | ✅ | doble firma |
| 91 | `.github/workflows/security.yml` | ✅ | — |
| 92 | `.github/dependabot.yml` | ✅ | activo (PR #1 merged) |
| 93 | `.github/CODEOWNERS` | ✅ | @maximumflashpower |

**Subtotal repo público: ~93 archivos · ✅ 55 · ⏳ ~35 (26 con texto aprobado en corpus)**

---

## REPO 2 — `ritmo-fuego-celestial-ai-pipeline` (PRIVADO) ✅ repo creado en GitHub (F1.3, ejecutado 2026-11-24; estructura interna ⏳ F2+)

| # | Archivo | Estado |
|---|---------|--------|
| 94 | `pipeline/README.md` | ⏳ |
| 95 | `pipeline/config/genres.json` (52) | ⏳ |
| 96 | `pipeline/config/languages.json` (30 + niveles) | ⏳ |
| 97 | `pipeline/config/watermark.json` | ⏳ 🔴 F0.2 (umbral ≥ 0.90) |
| 98 | `pipeline/shared/compute-hashes.js` | ⏳ |
| 99 | `pipeline/shared/upload-r2.js` | ⏳ |
| 100 | `pipeline/shared/generate-metadata.js` | ⏳ |
| 101 | `pipeline/shared/validate-text.js` | ⏳ |
| 102 | `pipeline/shared/trim-changelog.js` | ⏳ |
| 103 | `pipeline/shared/track-state.js` (D1/SQLite) | ⏳ |
| 104 | `pipeline/audio/watermark.py` | ⏳ 🔴 **CORAZÓN ADR 0002** |
| 105 | `pipeline/worship/generate.js` | ⏳ |
| 106 | `pipeline/worship/generate-audio.js` | ⏳ |
| 107 | `pipeline/worship/generate-video.js` | ⏳ |
| 108 | `pipeline/worship/generate-image.js` | ⏳ |
| 109 | `pipeline/worship/generate-lyrics.js` | ⏳ |
| 110 | `pipeline/preaching/generate.js` | ⏳ |
| 111 | `pipeline/preaching/generate-audio.js` | ⏳ |
| 112 | `pipeline/preaching/generate-transcript.js` | ⏳ |
| 113 | `pipeline/preaching/generate-image.js` | ⏳ |
| 114 | `pipeline/meditation/generate.js` | ⏳ |
| 115 | `pipeline/meditation/generate-audio.js` | ⏳ |
| 116 | `pipeline/meditation/generate-timeline.js` | ⏳ |
| 117 | `pipeline/meditation/generate-image.js` | ⏳ |
| 118 | `.github/workflows/publish-worship.yml` (60 min) | ⏳ |
| 119 | `.github/workflows/publish-preaching.yml` (90 min) | ⏳ |
| 120 | `.github/workflows/publish-meditation.yml` (30 min) | ⏳ |
| 121 | `.github/workflows/validate-pipeline.yml` | ⏳ |
| 122 | `package.json` (coverage 80%) | ⏳ |
| 123 | `pipeline/docs/HASHES.md` · `TTS.md` · `VIDEO.md` · `WATERMARK.md` | ⏳ |

---

## REPO 3 — `ritmo-fuego-celestial-ai-staging` (MAESTRO, PRIVADO) ✅ repo creado en GitHub (F1.4, ejecutado 2026-11-24; contenido ⏳ F4)

| # | Archivo | Estado |
|---|---------|--------|
| 124 | `shared/i18n-staging/{30 idiomas}.json` | ⏳ F4 (solo borradores) |
| 125 | `docs/CANONICALITY.md` | ⏳ export obligatorio TMS→maestro |

---

## REPO 4 — `ritmo-fuego-celestial-ai-staging-{lang}` (HIJOS ×10) ✅ 10 repos creados en GitHub (F1.5, ejecutado 2026-11-24; contenido ⏳ F4/F5)

| # | Archivo | Estado |
|---|---------|--------|
| 126 | `{lang}.json` por repo hijo (10) | ⏳ borradores de revisores |
| 127 | `README.md` por repo hijo (10) | ⏳ |

---

## RESUMEN GLOBAL

| Repositorio | Archivos | Con contenido | Pendientes |
|---|---|---|---|
| Público | ~93 | 55 | ~38 |
| Pipeline | ~30 | 0 | ~30 (estructura; **repo ya creado** F1.3) |
| Staging maestro | ~32 | 0 | ~32 (contenido; **repo ya creado** F1.4) |
| Staging hijos | ~20 | 0 | ~20 (contenido; **10 repos ya creados** F1.5) |
| **Total** | **~175** | **55** | **~120** |

---

## 🔴 CRÍTICOS ABIERTOS (orden de ejecución)

**Pendiente 1 — Firmar VOICE-CESSION-CONTRACT**
- Qué: reunir al titular de la voz y a Ritmo Fuego Celestial AI LLC, firmar `legal/contracts/VOICE-CESSION-CONTRACT.md` v1.0.0, escanear a `legal/contracts/signatures/`.
- Bloquea: TODA generación de audio del proyecto (ningún TTS puede correr antes).
- Owner: mantenedor + titular de la voz. Sin terceros.

**Pendiente 2 — Asesoría legal por jurisdicción (zh, hi) + registro de marca**
- Qué: abogado local para validar CHINESE-APPENDIX e HINDI-APPENDIX (confidencialidad + cesión de PI adaptadas); registrar la marca "Ritmo Fuego Celestial AI" (clases 9, 41, 42); **verificar traducciones bíblicas de dominio público por idioma para `ritmo-study` (ADR 0004 §4) — hindi sin traducción PD identificada, bloqueante para esa vertical en ese idioma.**
- Bloquea: firma de anexos zh/hi → revisores N1 de esos idiomas → publicación en mandarín e hindi.
- Presupuesto: $500-1,500 reservado (ROADMAP §Presupuesto).

**Pendiente 3 — Validar ADR 0003 (C2PA) con sample real**
- Qué: ejecutar el checklist §4 del ADR (incrustar C2PA en MP3 de prueba, verificar con validator público, documentar gestión de claves).
- Bloquea: aceptación formal del ADR 0003 y el paso C2PA del pipeline.
- Checklist completo en: `docs/decisions/0003-c2pa-content-credentials.md` §4.

> Mientras los 3 sellos no existan, Fase 0 no cierra. Nada de esto depende del código — son acciones del mantenedor en el mundo físico/legal.
4. Benchmark de peor caso 40-min (F2.0) y primer ejemplo worship — creación nueva.

---

**Versión:** 2.0.0
**Última actualización:** 2026-11-23
