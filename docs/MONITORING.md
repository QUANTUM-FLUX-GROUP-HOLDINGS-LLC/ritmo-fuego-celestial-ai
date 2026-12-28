# MONITORING.md — Monitoreo: la Triple Capa de Salud
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Fuente:** VISION §5, SECURITY §6.1, docs/runbook.md

---

## 1. Triple capa

| Capa | Quién | Qué vigila | Muerto si |
|---|---|---|---|
| **1 — Interna** | `maintenance.js` de cada micro | SU propio health.json en R2 | — |
| **2 — Shell** | `engine.js` global (raíz) | Los 3 health_url en paralelo (timeout 5s) | Si el shell cae, los micros siguen (extraíbles) |
| **3 — Externa** | Monitor de terceros (UptimeRobot / Cloudflare Health Checks) | Al propio shell + los 3 health_url | Nada — por eso existe |

**Regla de oro:** el health check en cliente NO puede avisar de la caída de su propio contenedor. El monitor externo es la única capa que vigila al vigilante.

## 2. Comportamiento

- Micro cae → shell lo oculta (degradación elegante); los demás siguen visibles.
- Los 3 caen → mensaje global de mantenimiento (traducido, i18n del shell).
- Micro se recupera → reaparece en el próximo ciclo (30-60s) — **detección** de recuperación, no "recuperación automática": restaurar depende del deploy o del mantenedor (SECURITY §6.1, honesto a propósito).
- Health check programado en GitHub: `scheduled-healthcheck.yml` (cron 45 min) — separado del CI porque CI que falla por red es CI inútil.

## 3. Qué se monitorea exactamente

1. `health.json` de cada micro en el content store (estático, actualizado en deploy) — confirma el deploy.
2. El estado dinámico en cliente (engine interno calcula en cada check) — la señal de verdad.
3. El shell (index.html reachable) — capa 3.

## 4. Requisito previo: CORS

Los pings `fetch()` cruzan orígenes (repo ↔ R2). El CORS del bucket es tarea obligatoria F1.2: origen del repo, métodos GET/HEAD, sin credenciales. Sin CORS, todo falla **silenciosamente**.

## 5. Notificaciones

- Monitor externo → email/Telegram al mantenedor (F1.6).
- Workflow fallido → GitHub notifica.
- Auditoría de watermark → trimestral, manual (runbook §8), no monitoring.

## 6. Métricas de producto

Analítica privacy-first (Plausible self-hosted / PostHog): sin cookies de tracking, sin perfiles. KPI del ROADMAP: usuarios activos (1,000 MVP → 50,000+ escala). Instrumentar en F5.2.

---

**Versión:** 1.0.0

---

## Monitor externo (F1.6)

**Proveedor:** UptimeRobot (plan Free)
**Fecha de configuración:** 2026-12-28

### Monitores activos

| Monitor | URL | Intervalo |
|---|---|---|
| Shell | https://ritmofuegocelestialai.com/ | 5 min |
| Worship health | https://content.ritmofuegocelestialai.com/ritmo-worship/health.json | 5 min |
| Preaching health | https://content.ritmofuegocelestialai.com/ritmo-preaching/health.json | 5 min |
| Meditation health | https://content.ritmofuegocelestialai.com/ritmo-meditation/health.json | 5 min |
| Study health | https://content.ritmofuegocelestialai.com/ritmo-study/health.json | 5 min |

### Alertas
- Email al mantenedor (configurado en UptimeRobot)
