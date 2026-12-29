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
