# README-pipeline.md — Código del pipeline (staging: vive aquí hasta F2-commit en el repo pipeline)

> **Nota de staging (2026-11-24):** estos archivos se desarrollan en el repo público bajo
> `pipeline/` como área de revisión del mantenedor. Al aprobarse, se mueven al repo privado
> `ritmo-fuego-celestial-ai-pipeline` (estructura `pipeline/` ahí + `.github/workflows/`).
> NADA de esto se ejecuta desde el repo público: los workflows solo validan (REPO-MAP §122).

## Qué hay aquí

| Archivo | Rol |
|---|---|
| `audio/watermark.py` | Paso de watermarking AudioSeal. Contrato stdin/stdout ADR 0002 §2.1. Fail-closed: TODO error ⇒ exit ≠ 0, jamás publica audio sin marca. |
| `shared/track-state.js` | Estado por track en SQLite (`better-sqlite3`): resumibilidad e idempotencia — un workflow interrumpido reintenta SOLO los tracks no-`done` (ROADMAP §2.0). WAL + synchronous FULL. |
| `tests/test-track-state.js` | 7 tests node:test de track-state: idempotencia de `ensureAlbum` (`INSERT OR IGNORE`), reintentos selectivos, álbumes independientes, validaciones. |
| `config/watermark.json` | Umbral ≥ 0.90 + modelos + sample rate. NO hardcodeado en el script (ADR 0002 punto 6). |
| `tests/test_watermark.py` | 20 tests del contrato con fakes (sin torch): validación de request, exit codes, fail-closed, determinismo del payload. |
| `workflows/publish-watermark-test.yml` | Borrador de workflow Actions para el repo pipeline: setup-python, cache pip (torch), test positivo/negativo con AudioSeal REAL. |
| `requirements-audio.txt` | Dependencias pesadas (torch/torchaudio/audioseal) — solo publish + CI nocturno. |

## Contrato (resumen)

- **embed:** WAV PCM crudo → WAV marcado (antes de comprimir a MP3). `preview-30s` e `instrumental` se derivan del master YA marcado.
- **verify:** `detect_confidence ≥ 0.90` (del config) + mensaje de 16 bits coincidente con `watermark_id`.
- **Exit codes:** 0 ok · 1 bajo umbral · 2 request inválido · 3 archivo ausente · 4 sin torch/audioseal · 5 fallo de embed · 6 mismatch de mensaje · 70 inesperado.
- **Payload de 16 bits:** SHA-256 determinista de `{micro}:{album_id}:{track_id}:{language}:{version}`.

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

Pendiente de ROADMAP §2.0 tras esto: derivados del master marcado, track_state SQLite,
benchmark 40-min (bloqueante de F2) y paso C2PA (ADR 0003, fail-open con alerta).
