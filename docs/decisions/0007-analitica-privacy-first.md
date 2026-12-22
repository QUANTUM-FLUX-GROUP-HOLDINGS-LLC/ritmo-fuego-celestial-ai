# ADR 0007 — Analítica privacy-first: Plausible (default) con escape a PostHog

- **Estado:** Aceptado
- **Fecha:** 2026-12-21
- **Decisores:** Mantenedor + Quantum Flux Group Holdings LLC
- **Impacto:** F5.2 (analítica del MVP), F6.4 (monitoreo), presupuesto
- **Relacionado:** ROADMAP F5.2, VISION §10 (modelo gratis + donación)

---

## 1. Contexto

El ROADMAP F5.2 exige **analítica privacy-first instrumentada desde el día 1**
para medir la métrica "1,000 usuarios" del MVP. El presupuesto MVP asigna
$0 a analítica (self-hosted o free tier).

Dos candidatos:

| Criterio | Plausible | PostHog |
|---|---|---|
| Licencia | AGPL (CE) / SaaS EU | MIT (open source) |
| Free tier | Self-hosted ilimitado; cloud desde $9/mes | 1M eventos/mes, 5K session replays |
| Cookies | Cookieless por defecto | Cookies por defecto (configurable cookieless) |
| GDPR | EU-hosted, sin datos personales | EU hosting, GDPR-ready, SOC 2 |
| Complejidad | Baja (dashboard simple) | Alta (product analytics, replay, flags) |
| Bundle | ~2.5 KB | ~50+ KB |
| Mejor para | Sitios de contenido, métricas agregadas | Product teams, per-user depth |

El repo es **JAMstack sin build** (VISION §2.1), servido por GitHub Pages,
con modelo **gratis + donación** (VISION §10). La métrica del MVP es
agregada (usuarios, páginas vistas), no per-user.

## 2. Decisión

1. **Default: Plausible** (self-hosted Community Edition o cloud EU).
   - Cookieless por defecto, sin datos personales, sin banner de
     consentimiento en regiones GDPR para uso agregado.
   - Bundle ~2.5 KB, coherente con "sin build, sin framework".
   - Coste $0 self-hosted; cloud desde ~$9/mes si se opta por SaaS.
2. **Escape: PostHog** solo si una pregunta de producto **per-user**
   (funnels, cohortes, session replay, feature flags) lo justifica.
   - Requiere **opt-in explícito** del usuario (consentimiento separado
     de la categoría "analítica").
   - Lazy-load (50+ KB no se carga sin consentimiento).
   - Identificación por hash estable (no user ID crudo).
3. **Consent-gate:** todo lo que no sea estrictamente necesario se
   gatea por consentimiento. Incluso Plausible (cookieless) procesa IP
   y User-Agent en el edge; en regiones GDPR se recomienda análisis
   legal por DPA.
4. **Instrumentación:** desde F5.2 (día 1 del MVP), con eventos de
   página vista y goals (descarga, donación). Sin session replay ni
   tracking cross-session en el default.

## 3. Consecuencias

- **Positivas:** $0 en MVP (self-hosted); GDPR-friendly sin banner;
  bundle mínimo; decisión reversible (PostHog es escape, no lock-in).
- **Negativas:** Plausible no da funnels/cohortes/replay; si el
  producto necesita depth per-user, habrá que instrumentar PostHog
  con consentimiento (trabajo extra).
- **Revisión:** si el MVP supera 1M pageviews/mes o se necesita
  product analytics per-user de forma sostenida, evaluar PostHog cloud
  o self-hosted (coste/ops).

## 4. Alternativas consideradas

| Opción | Problema |
|---|---|
| Google Analytics 4 | No privacy-first; banner GDPR; bundle grande |
| Matomo | Más pesado; orientado a agencias multi-sitio |
| Umami | Válido (100K eventos/mes free cloud), pero ecosistema menor que Plausible |
| PostHog como default | Complejidad y bundle desproporcionados para métrica agregada del MVP |

---

**Referencias:** ROADMAP F5.2, VISION §10, presupuesto MVP (analítica $0).
