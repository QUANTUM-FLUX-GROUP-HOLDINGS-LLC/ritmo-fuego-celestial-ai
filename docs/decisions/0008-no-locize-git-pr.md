# ADR 0008 — No usar Locize: Git + PR como TMS

- **Estado:** Aceptado
- **Fecha:** 2026-12-28
- **Decisores:** Mantenedor + Ritmo Fuego Celestial AI LLC
- **Impacto:** flujo de traducción (`docs/TRANSLATION.md`), workflows de i18n
- **Relacionado:** ADR 0005 (multi-repo i18n), VISION §6.7, ROADMAP F4.1

---

## 1. Contexto

El flujo de traducción (`docs/TRANSLATION.md` §2) asume un TMS — originalmente
Locize (~$7/mes, plan inicial) — para detectar cambios en `es.json`, hacer
machine translation y servir CDN de traducciones. El volumen actual es pequeño
(~1,000 strings para 5 idiomas) y el flujo staging → maestro → público con PRs
y doble firma ya funciona en Git.

Se evaluó en F4.1 (TMS) la conveniencia de contratar Locize frente a mantener
el flujo actual en Git.

## 2. Decisión

**No usar Locize por ahora.** El TMS es **Git + PR**:

- `es.json` es la fuente canónica; los demás idiomas derivan de él.
- Cambios en `es.json` abren PR en `staging-{lang}` con los idiomas pendientes marcados.
- Traducción: asistida (IA o manual) + revisión humana (lingüística + doctrinal).
- El maestro staging es la fuente de verdad (ADR 0005); no hay archivo externo.
- Sin CDN de traducciones: los micros hacen `fetch` del JSON del repo.

## 3. Consecuencias

**Positivas:**
- Sin costo recurrente (~$7/mes evitado).
- Canonicidad en Git (ADR 0005); auditable, versionable, sin dependencia externa.
- El flujo ya existe y funciona con PRs y doble firma (sesiones F4.5/F4.6).
- Coherente con "Locize es herramienta, no archivo" (VISION §6.7).

**Negativas / costos aceptados:**
- Sin CDN de traducciones: actualización de UI requiere redeploy del micro.
- Sin machine translation automática: requiere flujo manual/asistido.
- Reevaluar si el volumen crece a 30 idiomas (~312,000 strings, F6).

## 4. Alternativas consideradas

| Opción | Por qué se descartó |
|---|---|
| Locize (~$7/mes) | Volumen pequeño; Git + PR ya funciona; canonicidad en Git; costo |
| Crowdin | Sin evaluar a fondo; TMS genérico, mismo problema de canonicidad |
| Weblate | Sin evaluar a fondo; self-hosted requiere infraestructura |
| Phrase | Sin evaluar a fondo; comercial, mismo problema |

**Reevaluar si:**
- El volumen crece a 30 idiomas × 52 géneros (~312,000 strings, F6).
- Se necesita CDN de traducciones sin redeploy.
- Se necesita flujo automatizado (asignación, notificaciones).

**Alternativas a evaluar cuando toque:** Crowdin, Weblate, Phrase.

## 5. Criterios de aceptación

- [x] Decisión documentada en `docs/TRANSLATION.md` (apéndice "TMS (Locize) — decisión")
- [x] `docs/TRANSLATION.md` §2 reescrito con `[TMS]` genérico + nota conceptual (`98e9198`)
- [x] `docs/TRANSLATION.md` §3.3 y §5 alineados (Locize → TMS genérico; TMS = Git + PR)
- [x] Sin referencias activas a Locize como TMS en `docs/TRANSLATION.md` §1–§5
- [x] Locize solo aparece en el apéndice de decisión y en la nota histórica de §2
