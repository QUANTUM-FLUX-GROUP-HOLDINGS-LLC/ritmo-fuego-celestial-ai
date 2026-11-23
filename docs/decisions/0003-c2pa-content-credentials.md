# ADR 0003 — C2PA Content Credentials como capa de transparencia operativa

- **Estado:** Propuesta (validación en Fase 0.4)
- **Fecha:** 2026-11-23
- **Decisores:** Mantenedor + Quantum Flux Group Holdings LLC
- **Relación con ADR 0002:** C2PA complementa, no reemplaza, al watermark AudioSeal.

---

## 1. Contexto

El watermark AudioSeal (ADR 0002) es la evidencia forense — invisible, robusta, apta para litigio. Pero el usuario promedio no puede verificarla. El Artículo 50 del EU AI Act pide marcado machine-readable y perceptible, y el ecosistema (Adobe, OpenAI, Google) converge en C2PA Content Credentials: manifiestos criptográficos firmados embebidos en el archivo, verificables con herramientas públicas.

## 2. Decisión

1. **Capa visible:** incrustar manifiesto C2PA firmado por Quantum Flux Group Holdings LLC en cada MP3/MP4 publicado.
   - Entidad firmante: Quantum Flux Group Holdings LLC.
   - Procedencia declarada: AI-generated, coherente con el campo de divulgación de metadata.json.
2. **Fail-open con alerta (distinto del fail-closed de AudioSeal):** si la incrustación C2PA falla, el track se publica igual (el watermark ADR 0002 sigue siendo el gate) pero se dispara una alerta al mantenedor y queda registrado `c2pa_status: "failed"` en metadata.
   - Razón: C2PA es transparencia; AudioSeal es protección. No bloquear el negocio por la capa opcional.
3. **Registro en metadata:** `c2pa_manifest_id` cuando aplique; `c2pa_status` siempre.
4. **README por descarga:** el template de descarga menciona Content Credentials y cómo verificarlas.

## 3. Consecuencias

**Positivas:** verificación por terceros sin herramientas forenses; alineación con el estándar emergente; distinción honesta entre protección (fail-closed) y divulgación (fail-open).

**Negativas:** complejidad de firma (gestión de claves privadas de la LLC — procedimiento en runbook); peso incremental por archivo insignificante (KBs).

## 4. Validación requerida antes de aceptar (checklist F0.4)

- [ ] Incrustar C2PA en un MP3 de prueba con las herramientas oficiales.
- [ ] Verificar con un validator público (ej. contentcredentials.org/verify).
- [ ] Confirmar que la marca viaja con el archivo transferido.
- [ ] Documentar el procedimiento de gestión de claves de firma.
- [ ] Decidir la cadena de confianza (self-signed vs. CA de la C2PA).

## 5. Alternativas consideradas

| Opción | Por qué no basta |
|---|---|
| Solo badge UI + metadata.json | Removible; no viaja con el archivo |
| Solo AudioSeal | Invisible para el usuario; no es perceptible-verificable |
| C2PA fail-closed | Bloquearía publicación por una capa de divulgación; mezcla de niveles |

## 6. Criterios de aceptación

- [ ] Checklist §4 completo con evidencia (capturas + archivos de prueba).
- [ ] Paso C2PA en el pipeline con fail-open + alerta.
- [ ] `c2pa_status` en el schema de metadata (extensión compatible).
