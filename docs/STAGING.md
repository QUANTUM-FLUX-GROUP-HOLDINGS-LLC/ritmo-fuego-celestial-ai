# STAGING.md — Arquitectura de Staging Privado (4 Repos)
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Fuente:** VISION §6.7-§6.9, §7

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

**Regla de canonicidad (VISION §6.7):** el TMS (Locize) es herramienta desechable. Todo texto aprobado se exporta al maestro; ningún `contract_ref` apunta solo al TMS.

## 3. Permisos granulares (VISION §6.8)

| Rol | Maestro | Su idioma | Otros idiomas |
|---|---|---|---|
| Mantenedor | Admin | Admin | Admin |
| Revisor N1/N2 | Sin acceso | Write (vía PR) | Sin acceso |
| Resto | Sin acceso | Sin acceso | Sin acceso |

## 4. Flujo completo

```
Revisor firma en {lang}.json vía PR a staging-{lang}
        ↓ (merge del revisor con doble firma registrada)
Sync hijo → maestro (Action)
        ↓
Maestro consolida copias reales (NO submódulos) — i18n-staging/
        ↓
Mantenedor aprueba → sync maestro → público
        ↓
public: shared/i18n-global/{lang}.json (status: published)
        ↓
Los 3 micros hacen fetch del JSON actualizado
```

## 5. Estados de un texto

| status | Dónde | Significado |
|---|---|---|
| `draft` | Repo hijo | En revisión; invisible al público |
| `approved` | Maestro (i18n-staging) | Doble firma registrada; pendiente de sync |
| `published` | Público (i18n-global) | Vivo; los micros lo sirven |

Jamás existe texto `draft` en el repo público. La sync es unidireccional (staging → público); editar directamente en el público está prohibido.

## 6. Estado actual

- Repos pipeline/maestro/hijos: 👻 por crear (F1.3-F1.5).
- El repo público ya tiene la estructura de destino (`shared/i18n-global/es.json` fuente).
- 10 repos hijos: 5 N1 (F4) + 5 N2 (F6).

---

**Versión:** 1.0.0
