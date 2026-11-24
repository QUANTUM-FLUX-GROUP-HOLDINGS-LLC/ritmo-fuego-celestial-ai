# BACKUP.md — Estrategia de Backup
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Fuente:** VISION §4.4

---

## 1. Los 3 niveles

| Nivel | Almacén | Qué guarda | Restauración |
|---|---|---|---|
| **Primario** | Cloudflare R2 (egress gratis) | Todo el contenido: audio, video, imagen, manifests | Inmediata — es lo que sirven los micros |
| **Frío** | Backblaze B2 (o Archive.org) | Copia íntegra del content store | Horas-días; supervivencia ante pérdida del primario |
| **Local** | Disco externo cifrado | Catálogo + repos git + claves C2PA | Manual, offline, ransomware-proof |

## 2. Qué NO requiere backup redundante

- El repo público: GitHub YA ES la copia distribuida (git = backup por diseño). Un clone local semanal basta.
- El repo pipeline: ídem + secrets documentados fuera de GitHub.
- Los repos staging: ídem.

El único activo con backup costoso real es el **content store R2** (~150 GB a escala).

## 3. Ciclo propuesto (F1.2 / F6)

| Frecuencia | Acción |
|---|---|
| Continuo | R2 es el serving: sin "backup del serving", se restaura y sirve |
| Diario | Sync incremental R2 → B2 (rclone / aws cli con endpoint B2) |
| Semanal | Verificación de integridad: comparar manifiestos (conteo de objetos + hashes muestra) |
| Mensual | Dump cifrado del catálogo + repos → disco local |
| Trimestral | Simulacro de restauración: restaurar 1 álbum de B2 y verificar hashes + watermark |

## 4. Claves y secretos

- Claves R2/B2: en secrets de GitHub; copia física cifrada del recovery kit en disco local.
- Clave privada C2PA de la LLC: **la pieza más sensible del proyecto** — respaldada cifrada, nunca en ningún repo (runbook §procedimiento de claves).
- El kit de recuperación completo cabe en un USB cifrado (documentado, no en este repo).

## 5. Reglas

1. **Fail-safe del fail-closed:** el watermark + metadata.json viven con el contenido en R2; el backup B2 los preserva idénticos (copiando árbol completo por track_id).
2. Archive.org como opción pública de longevidad: por diseño cada carpeta de track es autónoma (VISION §3.2) — se puede subir tal cual.
3. Verificar el backup probando la restauración, no solo haciendo backups (simulacro trimestral).

---

**Versión:** 1.0.0
