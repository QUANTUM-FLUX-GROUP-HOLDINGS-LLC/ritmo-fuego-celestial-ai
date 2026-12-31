# COMPLIANCE.md — Cumplimiento Legal y Regulatorio
## Ritmo Fuego Celestial AI

**Versión:** 1.2.0
**Última actualización:** 2026-12-28
**Titular:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)

---

## 1. EU AI Act (Artículo 50)

### 1.1 Requisito
El Artículo 50 del EU AI Act exige que el contenido sintético (audio, video, imagen, texto) esté:
- **Marcado de forma legible por máquina** (machine-readable).
- **Etiquetado de forma perceptible** para el usuario.

### 1.2 Cumplimiento

| Requisito | Implementación |
|-----------|----------------|
| **Marcado machine-readable** | AudioSeal (watermark inaudible, ADR 0002) + C2PA Content Credentials (ADR 0003, **validado con validator oficial 2026-12-28**) + metadatos JSON con `synthetic_voice: true`, `ai_disclosure: "100% AI-generated"` |
| **Etiquetado perceptible** | Badge "AI" visible en la UI + `README.txt` en cada descarga (`docs/README-DOWNLOAD-template.txt`) + nombre del repo con "AI" |
| **Documentación de proveedor** | ToS del proveedor TTS **a documentar en `legal/vendor-tos/`** al seleccionar proveedor final (ROADMAP §Riesgos: Google Cloud TTS recomendada vs Deepgram Aura-2-es) |

---

## 2. Derechos de Personalidad y Voz

### 2.1 Requisito
En varias jurisdicciones (EE. UU. con el ELVIS Act de Tennessee, la UE, LatAm), clonar la voz y distribuirla requiere:
- **Consentimiento documentado** del titular de la voz.
- **Divulgación** de que es voz sintética.
- **Protección** contra deepfakes.

### 2.2 Cumplimiento

| Requisito | Implementación |
|-----------|----------------|
| **Consentimiento documentado** | `legal/contracts/VOICE-CESSION-CONTRACT.md` — cesión del titular a **Ritmo Fuego Celestial AI LLC**. ✅ **Contrato firmado 2026-12-06** (no bloqueante) |
| **Divulgación** | Badge "AI" + metadatos + README por descarga |
| **Protección contra deepfakes** | AudioSeal + C2PA + monitoreo + acción legal (SECURITY §2.4) |

---

## 3. Transparencia AI

### 3.1 Requisito
El usuario debe saber que el contenido es AI antes de consumirlo.

### 3.2 Cumplimiento

| Requisito | Implementación |
|-----------|----------------|
| **Nombre del repo con "AI"** | "Ritmo Fuego Celestial AI" |
| **Badge "AI" en la UI** | Visible en los 4 micros, no ocultable |
| **Metadatos** | `synthetic_voice`, `ai_disclosure`, `source_voice_owner`, `watermark_id` |
| **README por descarga** | Declara origen AI + licencia + qué puede/no puede hacer con el archivo |
| **Manifiesto público** | `MANIFESTO.md` — "La AI trabajando para el Reino de Dios" |

---

## 4. Licencias

### 4.1 Código
- **MIT** (`LICENSE`) — © Ritmo Fuego Celestial AI LLC.
- Permite uso, copia, modificación, distribución; requiere conservar el aviso de copyright.

### 4.2 Contenido
- **CC BY-NC-ND 4.0** (`LICENSE-CONTENT.md`) — Atribución, No Comercial, Sin Derivadas.
- Addendum anti-extracción de voz + prohibición de remover watermark/C2PA.

---

## 5. Protección de Datos (GDPR)

### 5.1 Requisito
Si se recogen datos de usuarios (ej. email para donaciones), se debe cumplir con GDPR.

### 5.2 Cumplimiento

| Requisito | Implementación |
|-----------|----------------|
| **Consentimiento** | Checkbox explícito en formularios |
| **Minimización** | Solo datos necesarios (email) |
| **Derecho al olvido** | Email para solicitar eliminación |
| **Política de privacidad** | https://ritmofuegocelestialai.com/privacy — **pendiente de crear** (F5.x, requiere redacción legal) |
| **Analítica** | Privacy-first (Plausible self-hosted o PostHog): sin cookies de tracking, sin perfiles personales |

---

## 6. Donaciones

### 6.1 Requisito
Las donaciones son liberalidades, no pagos por servicio. Deben ser claras para evitar confusión con venta.

### 6.2 Cumplimiento

| Requisito | Implementación |
|-----------|----------------|
| **No condicionar descarga** | Descarga libre, sin registro |
| **No beneficios exclusivos** | Donantes no reciben contenido exclusivo |
| **Comunicación clara** | "Gratuito. Las donaciones son voluntarias y no otorgan derechos adicionales." |
| **Plataforma** | Ko-fi o Buy Me a Coffee (no facturación de servicio) |
| **Fiscalidad** | Consultar a contador en la jurisdicción de la LLC (Delaware) |

---

## 7. Propiedad Intelectual

### 7.1 Contenido Generado por IA
- No se puede registrar copyright sobre contenido puramente generado por IA (US Copyright Office).
- La voz original (humana, cedida) **sí** tiene protección; el watermark la blindan.

### 7.2 Contratos con Revisores
- Los revisores ceden derechos sobre sus revisiones fusionadas (`legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md`, acuerdo N2 §6).

### 7.3 Doble Firma Doctrinal
- Cada idioma N1/N2 requiere **dos aprobaciones registradas**: revisión lingüística + checkpoint doctrinal (`legal/checklists/`).
- Nivel 3 (IA only): **muestreo doctrinal ≥ 5% de tracks por idioma/semestre** (criterio numérico, no decorativo).
- Registro en `_meta.linguistic_review` + `_meta.doctrinal_review` (reviewer, fecha, alcance, `checklist_ref`).
- Justificación (VISION §9.5): errores de matiz teológico introducidos por traducción IA son invisibles para un lingüista y letales para la comunidad objetivo. El badge "AI" es transparencia, no escudo doctrinal.

---

## 8. Contacto

- **Legal:** legal@ritmofuegocelestialai.com
- **Privacidad:** privacy@ritmofuegocelestialai.com
- **Seguridad:** security@ritmofuegocelestialai.com
- **Web:** https://ritmofuegocelestialai.com

---

**Versión:** 1.2.0
**Última actualización:** 2026-12-28
**Titular:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)
**Dominio oficial:** https://ritmofuegocelestialai.com
