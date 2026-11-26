# README-pipeline.md — Código del pipeline (staging: vive aquí hasta F2-commit en el repo pipeline)

> **Nota de staging (2026-11-24):** estos archivos se desarrollan en el repo público bajo
> `pipeline/` como área de revisión del mantenedor. Al aprobarse, se mueven al repo privado
> `ritmo-fuego-celestial-ai-pipeline` (estructura `pipeline/` ahí + `.github/workflows/`).
> NADA de esto se ejecuta desde el repo público: los workflows solo validan (REPO-MAP §122).

## Qué hay aquí

| Archivo | Rol |
|---|---|
| `audio/derive.py` | Paso de derivados desde el master YA marcado (ADR 0002 punto 3): `preview` (recorte+fade) e `instrumental` (supresión de centro). Stdlib pura, fail-closed. El orquestador debe verificar cada derivado con watermark.py verify antes de publicar. |
| `audio/c2pa.py` | Paso C2PA Content Credentials (ADR 0003) — **FAIL-OPEN**: exit 0 con `c2pa_status: "failed"` es resultado legítimo (transparencia, NO gate); el orquestador dispara la alerta y registra `c2pa_status` en metadata. Solo exit 2 (request inválido) aborta. Sin lib/claves corre en dry-run determinista (fail-open probado en cada CI). |
| `shared/track-state.js` | Estado por track en SQLite (`better-sqlite3`): resumibilidad e idempotencia — un workflow interrumpido reintenta SOLO los tracks no-`done` (ROADMAP §2.0). WAL + synchronous FULL. |
| `tests/test-track-state.js` | 7 tests node:test de track-state: idempotencia de `ensureAlbum` (`INSERT OR IGNORE`), reintentos selectivos, álbumes independientes, validaciones. |
| `config/watermark.json` | Umbral ≥ 0.90 + modelos + sample rate. NO hardcodeado en el script (ADR 0002 punto 6). |
| `config/derive.json` | `preview_seconds` 30 · `fade_seconds` 2.0 · `instrumental_suppression` 1.0 (override con `DERIVE_CONFIG`). |
| `config/c2pa.json` | `signer_entity`, rutas de clave/cert de firma (vacías por defecto — claves NUNCA en el repo), `es256`, divulgación AI-generated. Override con `C2PA_CONFIG`. |
| `tests/test_watermark.py` | 20 tests del contrato con fakes (sin torch): validación de request, exit codes, fail-closed, determinismo del payload. |
| `tests/test_derive.py` | 18 tests del contrato de derive.py (sin dependencias): recorte/fade, triple criterio de cancelación, exit codes, fail-closed. |
| `tests/test_c2pa.py` | 17 tests del contrato de c2pa.py (sin lib, sin claves): request inválido (exit 2 ×8 variantes), fail-open en todas sus formas (exit 0 + alerta), camino `embedded` simulado con stub del binding. |
| `tests/audio/test_audioseal_real.py` | Tests §5 con AudioSeal REAL: embed→verify round-trip ≥ 0.90; audio sin marcar ⇒ exit ≠ 0. Auto-skip sin torch. |
| `tests/audio/test_derive_audioseal_real.py` | Retención de marca en derivados: preview e instrumental del master marcado siguen verificándose ≥ 0.90 (extensión §5). Auto-skip sin torch. |
| `tests/audio/test_benchmark_40min.py` | Benchmark de peor caso F2 (bloqueante): embed+verify de un WAV de 40 min con torch cold-start; FAIL si consume > 2700 s (margen ≥ 2× del timeout de 90 min). Auto-skip sin torch. |
| `workflows/publish-watermark-test.yml` | Borrador de workflow Actions para el repo pipeline: setup-python, cache pip (torch), test positivo/negativo con AudioSeal REAL, benchmark 40-min, retención de marca en derivados y c2pa fail-open smoke (todos activos). |
| `requirements-audio.txt` | Dependencias pesadas (torch/torchaudio/audioseal) — solo publish + CI nocturno. |

## Contrato (resumen)

- **embed:** WAV PCM crudo → WAV marcado (antes de comprimir a MP3). `preview-30s` e `instrumental` se derivan del master YA marcado.
- **derive:** `preview` (recorte+fade) e `instrumental` (supresión de centro) — entrada SIEMPRE el master ya marcado; cada derivado se verifica con `watermark.py verify` ≥ 0.90 antes de publicar.
- **verify:** `detect_confidence ≥ 0.90` (del config) + mensaje de 16 bits coincidente con `watermark_id`.
- **Exit codes:** 0 ok · 1 bajo umbral · 2 request inválido · 3 archivo ausente · 4 sin torch/audioseal · 5 fallo de embed · 6 mismatch de mensaje · 70 inesperado.
- **Payload de 16 bits:** SHA-256 determinista de `{micro}:{album_id}:{track_id}:{language}:{version}`.
- **c2pa (fail-open, ADR 0003):** `action: embed` sobre MP3/MP4/WAV a publicar. Exit 0 con `c2pa_status` `embedded` (incluye `c2pa_manifest_id`) o `failed` (incluye `reason` + payload `alert`). `failed` NO bloquea la publicación — el gate sigue siendo watermark verify; el orquestador dispara la alerta y escribe `c2pa_status` en metadata. Exit 2 solo para request inválido (bug del orquestador).

## Ejemplo de uso (orquestador Node)

```js
const child = spawnSync("python3", ["pipeline/audio/watermark.py"], {
  input: JSON.stringify({
    action: "embed", input_wav: "track.wav",
    output_wav: "master.wav", watermark_id: "worship:album-001:track-01:es:v1",
  }),
});
if (child.status !== 0) throw new Error(`watermark fail-closed: ${child.stdout}`);
// verificar ANTES de publicar: action "verify" exige detect_confidence >= 0.90
```

## Test real con AudioSeal (solo repo pipeline / CI nocturno)

```bash
pip install -r pipeline/requirements-audio.txt
python -m pytest pipeline/tests/ -q                       # contrato (sin torch)
pytest pipeline/tests/audio/test_audioseal_real.py -q     # AudioSeal real: ADR 0002 §5
```

Pendiente de ROADMAP §2.0 tras esto: migración al repo pipeline (benchmark 40-min real,
retención de marca real con torch, tests §5 reales) — esqueletos ya activos en el workflow.
Paso C2PA (ADR 0003) ✅ contrato completo — validación checklist §4 (F0.4) con claves reales
pendiente del mantenedor (par de prueba EC P-256 self-signed ya generado, fuera del repo).
