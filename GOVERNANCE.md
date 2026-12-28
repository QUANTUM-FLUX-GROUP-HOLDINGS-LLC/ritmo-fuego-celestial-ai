# GOVERNANCE.md — Roles, Decisiones y Responsabilidad
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Titular legal:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)

---

## 1. Estructura

| Rol | Quién | Autoridad |
|---|---|---|
| **Titular legal** | Ritmo Fuego Celestial AI LLC | Dueño de marca, voz, contenido y contratos |
| **Mantenedor** | @maximumflashpower | Merge de PRs, releases, decidir arquitectura, admin de los 4 repos |
| **CODEOWNERS** | El mantenedor (hoy) | Guarda de zonas sensibles: LICENSE*, SECURITY.md, COMPLIANCE.md, legal/, shared/contracts/ |
| **Revisores N1** | 5 (es,en,pt,zh,hi) — **pendientes de contratación** | Firma lingüística + doctrinal de SU idioma vía PR |
| **Revisores N2** | Voluntarios (ar,fr,ru,ja,de) | Idem + `maintainer_approval` del mantenedor |
| **Contribuidores** | Comunidad | PRs según CONTRIBUTING.md |

## 2. Proceso de decisión

| Tipo de decisión | Proceso |
|---|---|
| Técnica menor (bug, doc) | PR directo del mantenedor |
| Técnica estructural (arquitectura, aislamiento) | ADR nuevo en `docs/decisions/` con contexto/alternativas/consecuencias; aceptado = merge |
| Doctrinal (contenido, traducción) | Doble firma por idioma (THEOLOGICAL-REVIEW.md §2) |
| Legal (contratos, licencias, marca) | Titular legal + asesora externa; registro en `legal/` |
| Estratégica (fases, scope) | ROADMAP como plan; cambios por PR del mantenedor con justificación |

## 3. Principios de gobernanza

1. **Fuente canónica única:** VISION.md manda; todo documento deriva de él y no lo contradice (§6.11).
2. **Trazabilidad:** toda decisión importante tiene ADR o firma registrada; "porque lo dije yo" no es un registro.
3. **Separación de poderes:** quien genera contenido NO lo aprueba doctrinalmente (la IA no firma); quien revisa un idioma no toca otros.
4. **Transparencia radical:** el MANIFESTO es la cara pública; si un cambio afecta los compromisos públicos (gratuito, transparente, revisado), se anuncia antes de aplicarse.
5. **Sustentabilidad del voluntariado:** N2 no tiene dependencia laboral; la salida de un voluntario no bloquea un idioma (fallback: baja de nivel o reclutamiento).

## 4. Sucesión y riesgo

- Si el mantenedor deja el proyecto: la LLC conserva los repos y designa sucesor; los contratos y la fuente canónica (maestro staging) sobreviven.
- Si la LLC cambia: cesión de activos documentada (voz, marca, contenido); los usuarios deben ser notificados si cambia el titular de la voz (SECURITY §2.2).
- Seguridad: reportes de vulnerabilidad siguen SECURITY.md — nunca issues públicos.

---

**Versión:** 1.0.0
