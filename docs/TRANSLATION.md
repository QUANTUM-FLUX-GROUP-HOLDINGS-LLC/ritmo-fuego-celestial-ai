# TRANSLATION.md — Flujo de Traducción (TMS + Doble Firma)
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Fuentes:** VISION §6, LANGUAGES.md, docs/STAGING.md

---

## 1. Dos tipos de texto, dos rutas

| Tipo | Vive en | Traducción | Firma |
|---|---|---|---|
| **UI del micro** | `micros/{micro}/i18n/` | TMS + revisión | Lingüística (sin doctrinal si es solo botones/labels) |
| **Legal global** | `shared/i18n-global/` | TMS + revisión | Lingüística **+ doctrinal** (contenido espiritual) |

## 2. El flujo (visión general)

> **Nota (2026-12-28):** este flujo describe el diseño conceptual (TMS + revisión humana + doble firma). El TMS concreto **no es Locize**; la decisión vigente es **Git + PR** (ver apéndice "TMS (Locize) — decisión"). Los pasos que mencionan "Locize" deben leerse como "[TMS]".

```
1. Mantenedor edita SOLO es.json (fuente canónica, español)
2. [TMS] detecta el cambio → marca los otros idiomas como pendientes
3. [TMS] traduce con IA o revisión manual
4. Borrador cae al repo hijo staging-{lang} (privado)
5. Revisión humana en DOS checkpoints:
     5a. Lingüística: fidelidad al es.json + naturalidad del idioma
     5b. Doctrinal: checklist por vertical (legal/checklists/*)
6. Revisor firma vía PR → _meta.linguistic_review + _meta.doctrinal_review
7. Mantenedor merge (= maintainer_approval en N2)
8. Export obligatorio al maestro staging (canónico)
9. Sync maestro → público (status: published)
10. Los micros fetch del JSON actualizado (CDN opcional como cache; hoy: JSON del repo)
```

## 3. Reglas innegociables

1. **El español es la única puerta de entrada:** nadie edita {lang}.json directamente en el público; toda mejora pasa por es.json → flujo.
2. **Doble firma = condición de publicación** para contenido doctrinal (VISION §9.5). UI pura (botones, títulos) requiere solo lingüística.
3. **El TMS no es archivo:** si el TMS desaparece, el maestro staging contiene todo lo aprobado con firmas (§6.7).
4. **Términos bíblicos estándar** del idioma destino (tablas en EXAMPLES-*): traducir "Dios" a los términos cristianos históricos de cada lengua, no literales del español.
5. **Nivel 3 = muestreo ≥ 5%:** auditado semestralmente; error grave → el idioma baja a revisión humana.

## 4. Claves legales que SIEMPRE van con doble firma

`legal.ai_disclaimer` · `legal.synthetic_voice_notice` · `legal.license_summary` · `legal.voice_protection` · `legal.donation_policy` · `legal.theological_disclaimer`

## 5. Herramientas

- **TMS:** Git + PR (decisión 2026-12-28; ver apéndice). Alternativas evaluadas si el volumen crece a 30 idiomas: Crowdin, Weblate, Phrase.
- **CDN de traducciones:** no activo hoy; el fallback es el JSON del repo.
- **Validación:** `validate-legal-i18n.yml` comprueba que cada {lang}.json publicado tenga `_meta` completo (contract_ref + firmas).

---

**Versión:** 1.0.0

## TMS (Locize) — decisión

**Decisión (2026-12-28):** **no usar Locize por ahora** (Git + PR).

**Razones:**
- Volumen de textos pequeño (~1,000 strings para 5 idiomas).
- El flujo actual (staging → maestro → público, con PRs y doble firma) ya funciona.
- Presupuesto ajustado (~$7/mes suma).
- Canonicidad ya en Git (maestro staging es la fuente de verdad, ADR 0005).
- Locize es "herramienta, no archivo" (VISION §6.7).

**Reevaluar si:**
- El volumen crece a 30 idiomas × 52 géneros (~312,000 strings, F6).
- Se necesita CDN de traducciones sin redeploy.
- Se necesita flujo de traducción automatizado (asignación, notificaciones).

**Alternativas:** Crowdin, Weblate, Phrase (si se necesita TMS en el futuro).

**Referencias:** ROADMAP F4.1, VISION §6.7, ADR 0005.

## Estado de la excepción i18n parity (hi/pt/zh)

**Deuda activa:** los micros `ritmo-meditation`, `ritmo-preaching` y
`ritmo-study` tienen desbalance de claves i18n entre es/en y hi/pt/zh:

- `es/en` tienen las claves específicas de cada vertical (p.ej. `ui.meditations_unit_*`,
  `header.audience_nav` en meditation).
- `hi/pt/zh` tienen las claves del molde worship (`ui.albums`, `ui.genre_label`,
  `ui.tracks_unit_*`, `header.genre_nav`), que son incorrectas para esos micros.

**Causa raíz:** PR #90 (commit `356e43e`, 2026-12-27) añadió hi/pt/zh a los 4 micros
traduciendo contra la plantilla de worship en lugar de la plantilla específica de cada
vertical. en/es se habían actualizado el 2026-12-20 (S119) con las claves correctas.

**Excepción CI activa:** `.github/workflows/validate-legal-i18n.yml:43` llama al
validador con `--allow-missing hi,pt,zh`. Es una excepción temporal.

**Cómo se cierra:** re-traducir hi/pt/zh de meditation, preaching y study contra
`es.json` de cada micro. Requiere traductor Nivel 1 (ver docs/TRANSLATION.md §3).

**Deadline:** pendiente de asignación (bloqueado por contratación de traductor).

**Referencias:** `docs/handoffs/archive/sessions/SESSION-2026-12-28-i18n-parity.md`
(archivada).

## Canonicidad i18n — 3 ubicaciones

Hay 3 ubicaciones de i18n, cada una con un propósito distinto. **No hay
conflicto de canonicidad** — son cosas separadas:

| Ubicación | Qué es | Idiomas | Notas |
|---|---|---|---|
| `i18n/` (raíz) | Shell (título, error global, msg. mantenimiento) | es, en | MVP shell solo es/en (VISION §150) |
| `shared/i18n-global/` | Legal global (disclaimers, license, etc.) | es, en, pt, zh, hi | 5 idiomas |
| `micros/*/i18n/` | UI específica de cada micro | es, en, pt, zh, hi | 5 idiomas; con bug de parity en meditation/preaching/study (ver §"Estado de la excepción i18n parity") |

**Regla:** un texto legal global va en `shared/i18n-global/`; un texto de shell
(título, error, mantenimiento) va en `i18n/` raíz; un texto de UI de micro va en
`micros/*/i18n/`.

**No confundir con `i18n-staging/`** (en el repo staging `ritmo-fuego-celestial-ai-staging`),
que es el archivo de borradores pendientes de firma.
