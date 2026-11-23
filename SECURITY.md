# SECURITY.md — Política de Seguridad
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-11-23
**Titular:** Quantum Flux Group Holdings LLC (Delaware, EE. UU.)

---

## 1. Reporte de Vulnerabilidades

Si encuentras una vulnerabilidad de seguridad en Ritmo Fuego Celestial AI, repórtala de forma **privada**:

- **Email:** security@ritmofuegocelestialai.com
- **Asunto:** [SECURITY] Descripción breve
- **Plazo de respuesta:** 72 horas hábiles.

**NO publiques vulnerabilidades en issues públicos, redes sociales o foros.** Queremos proteger a los usuarios mientras solucionamos el problema.

---

## 2. Protección de Voz

### 2.1 Watermarking Forense
- Cada archivo de audio lleva **AudioSeal** (MIT, Meta AI), aplicado sobre WAV PCM crudo **antes** de la compresión MP3 (ADR 0002, fail-closed).
- El watermark es imperceptible y resistente a re-encoding, compresión y resampling.
- El `watermark_id` se registra en `metadata.json` y está validado por JSON Schema + CI.
- Si alguien extrae la voz y la usa fuera, el watermark prueba el origen.

### 2.2 Licencia Anti-Extracción
- La voz es propiedad de **Quantum Flux Group Holdings LLC** (cesión documentada en `legal/contracts/VOICE-CESSION-CONTRACT.md` — 🔴 sin firma no se genera audio).
- Prohibida su extracción, clonación o uso para entrenamiento de IA sin autorización expresa.
- Ver `LICENSE-CONTENT.md` para detalles.

### 2.3 Content Credentials (C2PA)
- Manifiesto criptográfico C2PA embebido cuando aplique (ADR 0003, fail-open con alerta).
- Verificable por terceros con validators oficiales; complementa (no reemplaza) al watermark.

### 2.4 Detección de Deepfakes
- Monitoreo periódico de plataformas (YouTube, TikTok, Spotify).
- Si detectamos uso no autorizado de la voz, actuamos legalmente: cease & desist con el watermark/C2PA como prueba forense.

---

## 3. Seguridad del Repositorio

### 3.1 Branch Protection
- `main` protegida en **todos** los repos: no se puede pushear directamente.
- Requiere PR + CI passing (revisión: mantenedor; en repos de staging, firma del revisor vía PR).
- PR-only aplica también a staging: el revisor firma mediante PR a su repo hijo, nunca con push directo (trazabilidad de la doble firma).

### 3.2 Secret Scanning
- GitHub secret scanning + push protection activos.
- Si una API key se filtra: rotación inmediata + auditoría de logs (ver `docs/runbook.md`).

### 3.3 Dependabot
- Alertas de vulnerabilidades + actualizaciones automáticas de seguridad.
- Revisión semanal de CVEs.

### 3.4 Least Privilege
- `GITHUB_TOKEN` con permisos mínimos por workflow.
- Secrets separados por repo (pipeline, maestro, hijos).
- Tokens de sync con permisos solo de escritura al repo destino.
- CODEOWNERS para zonas sensibles (`legal/`, `shared/contracts/`, licencias).

### 3.5 CSP (lista cerrada de orígenes)
- `repo.ritmofuegocelestialai.com` (GitHub Pages del repo público)
- `content.ritmofuegocelestialai.com` (content store R2)
- CDN de i18n (Locize)
- Cualquier otro origen queda bloqueado por defecto.

---

## 4. Seguridad del Contenido

### 4.1 Metadatos de Transparencia
Cada track/predicación/meditación lleva:
- `synthetic_voice: true`
- `ai_disclosure: "100% AI-generated"`
- `source_voice_owner: "Quantum Flux Group Holdings LLC"`
- `watermark_id: [ID determinista]`

### 4.2 Badge "AI"
- Visible en la UI de los 3 micros.
- Tooltip explicativo; no ocultable por el usuario.

### 4.3 Cumplimiento AI Act
- Artículo 50: etiquetado de contenido sintético, machine-readable (JSON-LD) y perceptible (badge + `README.txt` por descarga).

---

## 5. Seguridad del Staging

### 5.1 Repo Privado
- Borradores en repos privados separados (maestro + hijos por idioma).
- Sincronización unidireccional: hijo → maestro → público.
- El repo público jamás contiene borradores (`i18n-staging/` NO existe aquí).

### 5.2 Permisos Granulares
- Mantenedor: admin del maestro y de los hijos.
- Revisor: write solo en su repo de idioma (vía PR).
- Resto del equipo: sin acceso.

### 5.3 Confidencialidad
- Cláusula de confidencialidad en contrato N1 + acuerdo simplificado N2.
- Prohibición de filtrar borradores antes de publicación.

---

## 6. Respuesta a Incidentes

### 6.1 Micro Caído
- Detección: health check en 3 capas (interna + shell + monitor externo).
- Degradación elegante: se oculta el micro caído; los demás siguen visibles.
- El health check del cliente detecta **la caída y la recuperación en el próximo ciclo** (30-60 s) — no promete recuperación automática: la restauración real depende del deploy de R2 o de la intervención del mantenedor (ver `docs/runbook.md`).

### 6.2 Workflow Colgado
- Un workflow de publish que excede su timeout queda marcado como fallido en `track_state`.
- Reintento: continúa desde el último track completado (resumibilidad); no repite el álbum entero.
- Ver `docs/runbook.md` §7.

### 6.3 Filtración de Borradores
- Identificar el origen (audit log de GitHub).
- Revocar acceso al revisor.
- Notificar a los afectados; acción legal si corresponde (cláusula de confidencialidad).

### 6.4 Uso No Autorizado de Voz
- Detectar con watermark (comando de auditoría en `docs/runbook.md`).
- Cease & desist; acción legal si persiste.

### 6.5 Filtración de Secrets
- Rotar el secret inmediatamente.
- Auditar logs de uso.
- Revisar permisos y push protection.

---

## 7. Contacto

- **Seguridad:** security@ritmofuegocelestialai.com
- **Legal:** legal@ritmofuegocelestialai.com
- **General:** hello@ritmofuegocelestialai.com
- **Web:** https://ritmofuegocelestialai.com

---

**Versión:** 1.1.1
**Última actualización:** 2026-11-23
**Titular:** Quantum Flux Group Holdings LLC (Delaware, EE. UU.)
**Dominio oficial:** https://ritmofuegocelestialai.com
