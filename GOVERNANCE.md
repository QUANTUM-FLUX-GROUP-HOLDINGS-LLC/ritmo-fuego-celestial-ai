# GOVERNANCE.md — Roles, Decisiones y Responsabilidad
## Ritmo Fuego Celestial AI

**Versión:** 1.1.0
**Última actualización:** 2026-12-31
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
| Doctrinal (contenido, traducción) | Doble firma por idioma (VISION §9.5 + `legal/checklists/`) |
| Legal (contratos, licencias, marca) | Titular legal + asesora externa; registro en `legal/` |
| Estratégica (fases, scope) | ROADMAP como plan; cambios por PR del mantenedor con justificación |

## 3. Principios de gobernanza

1. **Fuente canónica única:** VISION.md manda; todo documento deriva de él y no lo contradice (§6.11).
2. **Trazabilidad:** toda decisión importante tiene ADR o firma registrada; "porque lo dije yo" no es un registro.
3. **Separación de poderes:** quien genera contenido NO lo aprueba doctrinalmente (la IA no firma); quien revisa un idioma no toca otros.
4. **Transparencia radical:** el MANIFESTO es la cara pública; si un cambio afecta los compromisos públicos (gratuito, transparente, revisado), se anuncia antes de aplicarse.
5. **Sustentabilidad del voluntariado:** N2 no tiene dependencia laboral; la salida de un voluntario no bloquea un idioma (fallback: baja de nivel o reclutamiento).

### 3.6 Idioma único del código y los artefactos

**Regla:** todos los nombres de artefactos del repositorio van en **inglés**, sin excepción, para evitar la mezcla de dos idiomas en el mismo espacio de nombres.

| Artefacto | Idioma | Ejemplo correcto | Ejemplo prohibido |
|---|---|---|---|
| Archivos | inglés | `validate-micro.sh`, `EXAMPLE-PREACHING-APPROVED.md` | `validar-micro.sh`, `EJEMPLO-PREDICACION.md` |
| Carpetas | inglés | `docs/examples/`, `micros/ritmo-worship/` | `docs/ejemplos/`, `micros/ritmo-adoracion/` |
| Scripts | inglés | `rebuild-examples-index.sh`, `validate-csp.py` | `reconstruir-indice.sh`, `validar-csp.py` |
| Funciones | inglés | `Engine.pingAll()`, `detectLang()` | `Engine.pingTodos()`, `detectarIdioma()` |
| Variables | inglés | `aliveCount`, `timeoutMs` | `contadorVivos`, `tiempoMs` |
| Ramas git | inglés | `docs/architecture-1.2.1`, `fix/engine-guard-micros` | `docs/arquitectura-1.2.1`, `arreglo/engine-guard-micros` |
| Commits | inglés (conventional commits) | `docs(compliance): unify version/date` | `docs(cumplimiento): unificar versión/fecha` |
| ADRs | slug inglés | `0008-no-locize-git-pr.md` | — |
| Directorios de micros | inglés | `ritmo-worship`, `ritmo-preaching`, `ritmo-meditation`, `ritmo-study` | `ritmo-adoracion`, `ritmo-predicacion` |
| Nombres de vertical | inglés | PREACHING (prohibido "SERMON") | SERMON, PREDICACION |

**Excepciones documentadas (allowed):**

- **Contenido** en español/portugués/otros idiomas (textos legales, ejemplos bíblicos, traducciones): el contenido SÍ va en su idioma. La regla aplica a **nombres de artefactos**, no al contenido.
- **Slugs de ADRs:** el nombre del archivo es en inglés; el contenido puede ser en español (p.ej. `0008-no-locize-git-pr.md`).
- **Valores de i18n:** las claves JSON en inglés (`shell.tagline`, `maintenance.all_down`), los valores en el idioma destino.
- **Prefijo `ritmo-`** en nombres de micros: es marca del proyecto (deriva de "Ritmo Fuego Celestial AI"), no se traduce. Los nombres de vertical sí van en inglés (`worship`, `preaching`, `meditation`, `study`).
- **Nombres de revisores** (`rfc-ai-linguist-*`, `rfc-ai-doctrinal-*`): convención de usuario, no de artefacto.
- **Identificadores de datos:** `Ritmo Fuego Celestial AI` (nombre propio de la LLC), dominio `ritmofuegocelestialai.com`, no se traducen.
- **Términos teológicos consagrados** en citas bíblicas o contenido doctrinal: van en su idioma original (hebreo, griego, latín) según la tradición; no se traducen al inglés.

**Razón:** mezclar dos idiomas en el mismo espacio de nombres (p.ej. `validar-micro.sh` junto a `validate-csp.py`) degrada la consistencia, dificulta la búsqueda y confunde a contribuidores. Un solo idioma para nombres de artefactos = un solo idioma para leer el repo.

**Referencia:** VISION §6.11 (canonicidad documental), CONTRIBUTING §1.4 (reglas de oro), EXAMPLES-CHANGELOG §3.1.

## 4. Sucesión y riesgo

- Si el mantenedor deja el proyecto: la LLC conserva los repos y designa sucesor; los contratos y la fuente canónica (maestro staging) sobreviven.
- Si la LLC cambia: cesión de activos documentada (voz, marca, contenido); los usuarios deben ser notificados si cambia el titular de la voz (SECURITY §2.2).
- Seguridad: reportes de vulnerabilidad siguen SECURITY.md — nunca issues públicos.

---

**Versión:** 1.1.0
