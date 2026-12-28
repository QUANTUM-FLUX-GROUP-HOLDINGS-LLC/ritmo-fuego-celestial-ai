# STAGING.md — Arquitectura de Staging Privado (4 Repos)
## Ritmo Fuego Celestial AI

**Versión:** 1.2.0
**Última actualización:** 2026-12-28
**Fuente:** VISION §6.7-§6.9, §7 · ADR 0005 (gobernanza multi-repo, dictámenes externos)

---

## 1. Por qué staging privado

Los borradores de traducciones y textos legales no pueden ser públicos: un texto legal a medio revisar, o una traducción con error doctrinal, si se filtra daña al proyecto ante su comunidad (riesgo "Filtración de borradores", ROADMAP). El staging está en repos privados con permisos granulares; lo público solo recibe lo aprobado.

## 2. Los 4 repos

| Repo | Visibilidad | Contenido | Flujo |
|---|---|---|---|
| `ritmo-fuego-celestial-ai` | PÚBLICO | Publicado + código micros/shell | Destino final |
| `...-pipeline` | PRIVADO | Generación, watermark, upload, metadata | → commit metadata al público |
| `...-staging` (maestro) | PRIVADO | Consolidado de aprobados — **fuente canónica legal** | → sync al público |
| `...-staging-{lang}` ×10 | PRIVADOS | Borrador del revisor de ese idioma | → PR al maestro |

**Regla de canonicidad (VISION §6.7):** el TMS (Locize) es herramienta desechable. **Decisión 2026-12-28:** **no usar Locize** (Git + PR; ver `docs/TRANSLATION.md`). Todo texto aprobado se exporta al maestro; ningún `contract_ref` apunta solo al TMS.

## 3. Permisos granulares (VISION §6.8)

| Rol | Maestro | Su idioma | Otros idiomas |
|---|---|---|---|
| Mantenedor | Admin | Admin | Admin |
| Revisor N1/N2 (×2 por idioma: lingüístico + doctrinal) | Sin acceso | Write (vía PR) | Sin acceso |
| Resto | Sin acceso | Sin acceso | Sin acceso |

**Doble firma técnica (ADR 0005):** cada repo hijo tiene DOS colaboradores con identidades distintas. La rama `approved` de cada hijo exige branch protection con "requerir 2 aprobaciones" + "descartar aprobaciones obsoletas ante nuevos commits" — la firma vive en la configuración, no en la buena voluntad.

## 4. Flujo completo

```
Pipeline genera lote desde el canónico es (lleva source_hash del SHA del texto es)
        ↓
Revisor lingüístico + revisor doctrinal firman en {lang}.json vía PR a staging-{lang}
        ↓ (merge a rama approved: 2 aprobaciones exigidas por branch protection)
Check anti-drift (Action en el hijo): source_hash del lote == SHA vigente del canónico es;
        si el español cambió, el lote se bloquea y se re-envía a revisión (no se consolida)
        ↓
Sync hijo → maestro (Action; registra SHA de origen)
        ↓
Maestro consolida copias reales (NO submódulos) — i18n-staging/
        ↓
Mantenedor aprueba → sync maestro → público (GitHub App: token de instalación efímero)
        ↓
public: shared/i18n-global/{lang}.json (status: published)
        ↓
Los 4 micros hacen fetch del JSON actualizado
```

## 5. Estados de un texto

| status | Dónde | Significado |
|---|---|---|
| `draft` | Repo hijo | En revisión; invisible al público |
| `approved` | Maestro (i18n-staging) | Doble firma registrada; pendiente de sync |
| `published` | Público (i18n-global) | Vivo; los micros lo sirven |

Jamás existe texto `draft` en el repo público. La sync es unidireccional (staging → público); editar directamente en el público está prohibido.

## 6. Estado actual

- Repos pipeline/maestro/hijos: ✅ creados en GitHub (F1.3-F1.5 ejecutados 2026-11-24; 12 repos privados verificados). **F2.1 smoke test real cerrado (2026-12-28):** pipeline funciona de punta a punta (Deepgram → watermark → derive → R2 → C2PA). **F0.4 C2PA validado (2026-12-28).** Staging: `i18n-staging/` con 5 idiomas `draft`; workflows de sync creados (`sync-to-master.yml`, `sync-to-public.yml`).
- El repo público ya tiene la estructura de destino (`shared/i18n-global/es.json` fuente).
- 10 repos hijos: 5 N1 (F4) + 5 N2 (F6). Los 20 N3 no tienen hijo (auditoría por muestreo, LANGUAGES.md §4); hijo solo por excepción (promoción a revisión humana).

---

**Versión:** 1.1.0 — flujo actualizado con ADR 0005: doble firma técnica (2 revisores + branch protection), source_hash anti-drift, GitHub App para publicación; §6 refleja repos creados. Anterior: 1.0.0.
