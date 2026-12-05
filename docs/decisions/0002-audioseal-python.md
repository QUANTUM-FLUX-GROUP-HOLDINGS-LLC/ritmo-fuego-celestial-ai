# ADR 0002 — Watermarking Forense con AudioSeal en Paso Python Dedicado

- **Estado:** Aceptado
- **Fecha:** 2026-11-22 (revisada 2026-11-23)
- **Decisores:** Mantenedor + Quantum Flux Group Holdings LLC
- **Impacto:** Pipeline de publicación completo, arquitectura de workflows

---

## 1. Contexto

El proyecto publica contenido con una **voz humana cedida** (contrato `VOICE-CESSION-CONTRACT.md`) clonada por IA en 30 idiomas. Riesgo principal: extracción no autorizada de la voz o deepfakes. Necesitamos prueba forense de origen en cada archivo de audio, y transparencia machine-readable (EU AI Act Art. 50).

Alternativas consideradas:

| Opción | Problema |
|---|---|
| Solo metadatos JSON | Trivialmente removibles |
| Watermark en contenedor/etiquetas ID3 | Se pierde con re-encoding |
| AudioSeal en pipeline Node | AudioSeal es **runtime Python/torch** — no existe port Node estable |
| C2PA solo | No sobrevive a re-encoding agresivo; complemento, no base |

## 2. Decisión

1. **Motor:** AudioSeal (Meta AI, MIT) — watermark imperceptible, resistente a re-encoding, compresión y resampling.
2. **Runtime:** paso **Python dedicado** dentro del workflow (action `setup-python` + entorno torch), invocado desde el orquestador Node como **subproceso con contrato stdin/stdout**.
3. **Punto de aplicación:** sobre **WAV PCM crudo, ANTES de la compresión MP3** — maximiza supervivencia de la marca. `preview-30s` e `instrumental` se derivan del master YA marcado.
4. **Fail-closed:** si el paso de watermark falla o la verificación da confianza < 0.90, el workflow termina con error y **el track no se publica**. No existe ruta de publicación con audio sin marcar.
5. **`watermark_id` determinista:** `{micro}:{album_id}:{track_id}:{language}:{version}` — registrado en `metadata.json`, validado por `shared/contracts/metadata.schema.json` y CI.
6. **Umbral de detección:** ≥ 0.90, configurado en `config/watermark.json` del repo pipeline (no hardcodeado).

### 2.1 Contrato stdin/stdout de `watermark.py`

```
STDIN (JSON):
{
  "action": "embed" | "verify",
  "input_wav": "ruta o '-' para stdin binario",
  "output_wav": "ruta (solo embed)",
  "watermark_id": "{micro}:{album_id}:{track_id}:{language}:{version}"
}

STDOUT (JSON, exit 0):
{
  "ok": true,
  "action": "embed" | "verify",
  "detect_confidence": 0.97,
  "threshold": 0.90
}

FAIL: exit ≠ 0 + JSON {"ok": false, "error": "..."} en stdout o stderr.
El orquestador trata cualquier exit ≠ 0 como aborto del track (fail-closed).
```

## 3. Consecuencias

**Positivas:**
- Prueba forense robusta para cease & desist contra extracción de voz.
- Cumplimiento Art. 50 (marcado machine-readable no removible).
- Contrato stdin/stdout aísla Python del pipeline Node; testeable con mocks en CI Node y real en CI nocturno.

**Negativas / costos:**
- Dependencia torch (~2 GB) en el runner → cache pip obligatorio; riesgo de timeout en predicaciones largas → benchmark de peor caso (ROADMAP F2.0) es bloqueante.
- Paso extra por track (~segundos); aceptable.

**Punto 7 (revisión a escala):** si la cuota de Actions se agota, evaluar GPU/procesamiento por lotes para watermarking. El contrato stdin/stdout NO cambia.

## 4. Comando de auditoría (runbook)

```bash
python pipeline/audio/watermark.py <<EOF
{"action":"verify","input_wav":"audio/publicado/master.wav","watermark_id":"..."}
EOF
# ok:true + detect_confidence ≥ 0.90 → marca verificada
```

Auditorías: 10 audios aleatorios pre-lanzamiento (F5.2) + trimestral en escala (F6.4).

## 5. Criterios de aceptación

- [ ] Test positivo: audio corto marcado → `detect_confidence` ≥ 0.90.
- [ ] Test negativo: audio sin marcar → exit ≠ 0.
- [ ] Workflow interrumpido a mitad de álbum no publica nada sin marca (fail-closed).
- [ ] `watermark_id` presente en 100% de metadata.json (validado en CI).
- [ ] Auditoría pre-lanzamiento 10/10.

---

> **Enmienda (2026-12-05):** las menciones de Quantum Flux Group Holdings LLC como decisor/titular en este ADR se conservan como registro histórico. La titularidad y contraparte vigente es **Ritmo Fuego Celestial AI LLC** (Delaware) — ver ADR 0003, Enmienda 2, y CHANGELOG [2026-12-05].
