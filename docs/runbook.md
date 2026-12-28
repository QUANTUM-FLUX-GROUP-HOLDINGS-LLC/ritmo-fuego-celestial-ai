# runbook.md — Manual de Operaciones
## Ritmo Fuego Celestial AI

**Versión:** 1.1.0 · **Última actualización:** 2026-12-28
**Para:** Mantenedor (Ritmo Fuego Celestial AI LLC)

---

## 1. Cae el content store (R2)

**Síntomas:** los 4 micros aparecen caídos en el shell; monitor externo (UptimeRobot (Cloudflare Health Checks no está en plan Free)) alerta; health.json no responde o responde lento.

1. Confirmar alcance: ¿bucket entero o un objeto? — `curl -I https://content.ritmofuegocelestialai.com/ritmo-worship/health.json`
2. Si es Cloudflare-wide: revisar status.cloudflare.com antes de tocar nada.
3. Si es configuración propia: Dashboard R2 → bucket → Settings; verificar CORS (origen: dominio del site, métodos GET/HEAD, sin credenciales).
4. El shell degrada elegantemente (oculta micros); **no hay que hacer hotfix de UI**.
5. Restaurado el bucket → los micros reaparecen solos en el próximo ciclo (30-60 s cliente; próxima pasada del cron `scheduled-healthcheck.yml`).
6. Post-mortem breve en `docs/history/incidents/`.

> Regla: el health check en cliente NO puede avisar de su propia muerte. Si el SITE (no solo R2) está caído, el alerta llega por el monitor externo — verifica que UptimeRobot siga activo.

## 2. Cae un micro (uno solo)

1. Identificar cuál: el shell lo oculta automáticamente — el usuario nunca ve error.
2. Ver su health.json específico y su última publicación (¿deploy a medias?): R2 → carpeta del micro → timestamp del último deploy.
3. Si el deploy quedó a medias: re-ejecutar el workflow de publish correspondiente — es **resumible por track** (D1/SQLite track_state); no repite lo completado.
4. Si es corrupción de manifiesto: restaurar del repo público (git) — los manifests viven en git, el audio en R2.

## 3. Leak de secrets

1. **Rotar el secret inmediatamente** (R2 keys, PUBLIC_REPO_TOKEN) en el proveedor.
2. Auditar logs de uso (GitHub → Settings → Secrets → audit log; Cloudflare → R2 → Access Keys).
3. Revisar permisos de los últimos PRs/workflows sospechosos.
4. Confirmar que push protection estaba activo; si el secret llegó al historial: `git filter-repo` + force-push + rotación igualmente obligatoria.
5. Notificar a los afectados; documentar en `SECURITY.md` §6.4 el proceso seguido.

## 4. Filtración de borradores (staging)

1. Identificar origen: logs de acceso del repo hijo (GitHub → Insights → Access).
2. Revocar acceso del revisor implicado (Settings → Collaborators).
3. Notificar a los afectados; evaluar daño doctrinal/reputacional.
4. Acción legal si corresponde (cláusula de confidencialidad: contrato marco cláusula 6 / acuerdo voluntario §5).

## 5. Verificar el watermark de un audio publicado (ADR 0002)

```bash
# En el repo de pipeline (privado), con torch instalado:
python3 pipeline/audio/watermark.py <<'EOF'
{"action":"verify","input_wav":"downloaded-master.mp3","watermark_id":"worship:album-001:track-01:es:v1"}
EOF
# salida esperada: {"ok": true, "detect_confidence": 0.9x, "threshold": 0.9}
# sin marca o confianza < 0.90 → exit != 0 (FAIL)
```

- **Auditoría pre-lanzamiento (ROADMAP F5.2):** 10 audios aleatorios del catálogo → 10/10 deben pasar.
- **Auditoría trimestral (F6.4):** muestra aleatoria del catálogo completo, confianza ≥ 0.90.
- **C2PA (F0.4):** el MP3 lleva C2PA embebido (Content Credentials, ADR 0003). Se valida con `verify.contentauthenticity.org` o `c2pa-python`. El watermark es el gate; el C2PA es transparencia (fail-open).

## 6. Uso no autorizado de la voz (deepfake)

1. Documentar evidencia: URL, capturas, fecha.
2. Descargar el audio y correr la detección del §5 — el watermark es la prueba forense de origen.
3. Cease & desist vía `legal@ritmofuegocelestialai.com`; retiro de plataforma (YouTube/TikTok/Spotify tienen formularios de IP).
4. Si persiste: acción legal — titular: Ritmo Fuego Celestial AI LLC (ver VOICE-CESSION-CONTRACT §6bis).

## 7. Workflow colgado / timeout

- `publish-preaching.yml` (90 min) reventando con predicaciones de 40 min → revisar cold-start de torch (cache pip), el paso watermark corre en Python dedicado.
- Nunca "publicar igual" saltándose el watermark: es **fail-closed** (ADR 0002); sin marca no hay ruta de publicación.
- Reintento: el workflow retoma desde el último track completado (track_state).

## 8. Restaurar backups

- **B2 (frío):** descargar carpeta del micro/álbum afectado → re-subir a R2 → verificar hashes (metadata.json) → auditoría de watermark sobre lo restaurado.
- **Local (disco cifrado):** mismo flujo; verificar integridad con `sha256sum` contra los manifests.

---

**Contactos de emergencia:** security@ritmofuegocelestialai.com · legal@ritmofuegocelestialai.com
