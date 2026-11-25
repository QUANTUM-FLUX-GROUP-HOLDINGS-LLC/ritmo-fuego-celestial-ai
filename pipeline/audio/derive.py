#!/usr/bin/env python3
# derive.py — Paso de derivados desde el master YA marcado (ADR 0002 punto 3)
# Contrato stdin/stdout, espejo de watermark.py: TODO error ⇒ exit ≠ 0 + {"ok": false}.
# El orquestador Node trata cualquier exit ≠ 0 como aborto del track (fail-closed).
#
# Acciones:
#   preview      → primeros `preview_seconds` del master (fade lineal final de `fade_seconds`)
#   instrumental → supresión de canal central (la voz TTS vive en el centro de la mezcla)
#
# IMPORTANTE (ADR 0002 punto 3): input_wav debe ser el MASTER YA MARCADO. Este paso
# NO incrusta marcas: la marca de AudioSeal sobrevive recortes y mezclas, y el
# orquestador DEBE llamar watermark.py verify sobre cada derivado antes de publicar
# (mismo criterio ADR 0002 §5). Derivar del WAV limpio es un bug del orquestador.
#
# STDIN (un único objeto JSON):
#   {
#     "action": "preview" | "instrumental",
#     "input_wav": "ruta del master marcado (WAV PCM 16-bit)",
#     "output_wav": "ruta destino (no puede ser '-' ni igual a input_wav)"
#   }
# STDOUT (exit 0):
#   {"ok": true, "action": "preview", "seconds": 30.0, "sample_rate": 44100}
#
# Códigos de salida:
#    0 ok
#    2 stdin/JSON inválido o campos faltantes
#    3 archivo de entrada no encontrado o ilegible
#    5 fallo durante derive
#    6 formato incompatible (WAV no PCM 16-bit; mono para instrumental)
#   70 error inesperado
#
# Config: config/derive.json (ruta por defecto ../config/derive.json respecto a
# este script), override con la variable de entorno DERIVE_CONFIG.
#   preview_seconds (30) · fade_seconds (2.0) · instrumental_suppression (1.0)
# instrumental_suppression ∈ [0.0, 1.0]: 1.0 = cancelación total del centro
# (clásico karaoke); < 1.0 conserva parte del centro.

from __future__ import annotations

import array
import json
import os
import wave
from pathlib import Path

EXIT_OK = 0
EXIT_BAD_REQUEST = 2
EXIT_FILE_NOT_FOUND = 3
EXIT_DERIVE_FAILED = 5
EXIT_FORMAT_INCOMPATIBLE = 6
EXIT_UNEXPECTED = 70

VALID_ACTIONS = ("preview", "instrumental")
MAX_S16 = 32767
MIN_S16 = -32768

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_CONFIG = SCRIPT_DIR.parent / "config" / "derive.json"


class DeriveError(Exception):
    """Error esperado del contrato: se serializa como {"ok": false} y sale con su código."""

    def __init__(self, exit_code: int, message: str):
        super().__init__(message)
        self.exit_code = exit_code


# ---------------------------------------------------------------------------
# Configuración y contrato stdin/stdout
# ---------------------------------------------------------------------------

def load_config() -> dict:
    path = Path(os.environ.get("DERIVE_CONFIG", str(DEFAULT_CONFIG)))
    cfg: dict = {}
    if path.is_file():
        try:
            cfg = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise DeriveError(EXIT_UNEXPECTED, f"config {path} no es JSON valido: {exc}") from exc
    preview_seconds = float(cfg.get("preview_seconds", 30))
    fade_seconds = float(cfg.get("fade_seconds", 2.0))
    suppression = float(cfg.get("instrumental_suppression", 1.0))
    if preview_seconds <= 0:
        raise DeriveError(EXIT_UNEXPECTED, "preview_seconds debe ser > 0 en config")
    if fade_seconds < 0:
        raise DeriveError(EXIT_UNEXPECTED, "fade_seconds debe ser >= 0 en config")
    if not 0.0 <= suppression <= 1.0:
        raise DeriveError(EXIT_UNEXPECTED, "instrumental_suppression debe estar en [0.0, 1.0]")
    return {
        "preview_seconds": preview_seconds,
        "fade_seconds": fade_seconds,
        "instrumental_suppression": suppression,
    }


def read_request(stream) -> dict:
    raw = stream.read()
    try:
        req = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise DeriveError(EXIT_BAD_REQUEST, f"stdin no contiene JSON valido: {exc}") from exc
    if not isinstance(req, dict):
        raise DeriveError(EXIT_BAD_REQUEST, "stdin debe ser un objeto JSON")

    action = req.get("action")
    if action not in VALID_ACTIONS:
        raise DeriveError(EXIT_BAD_REQUEST, f"action debe ser {' o '.join(VALID_ACTIONS)}, got: {action!r}")

    input_wav = req.get("input_wav")
    if not isinstance(input_wav, str) or not input_wav:
        raise DeriveError(EXIT_BAD_REQUEST, "input_wav es obligatorio")
    if input_wav == "-":
        raise DeriveError(EXIT_BAD_REQUEST, "input_wav '-' no soportado: derive necesita el master marcado en disco")

    output_wav = req.get("output_wav")
    if not isinstance(output_wav, str) or not output_wav:
        raise DeriveError(EXIT_BAD_REQUEST, "output_wav es obligatorio")
    if output_wav == "-":
        raise DeriveError(EXIT_BAD_REQUEST, "output_wav no puede ser '-'")
    if output_wav == input_wav:
        raise DeriveError(EXIT_BAD_REQUEST, "output_wav no puede coincidir con input_wav")

    return req


# ---------------------------------------------------------------------------
# I/O de WAV PCM 16-bit (stdlib únicamente: sin torch, sin numpy)
# ---------------------------------------------------------------------------

def decode_wav(path: str):
    """Devuelve (channels: list[array('h')], sample_rate, n_channels). Solo WAV PCM 16-bit."""
    p = Path(path)
    if not p.is_file():
        raise DeriveError(EXIT_FILE_NOT_FOUND, f"archivo no encontrado: {path}")
    try:
        with wave.open(str(p), "rb") as w:
            if w.getcomptype() != "NONE":
                raise DeriveError(EXIT_FORMAT_INCOMPATIBLE, f"WAV comprimido ({w.getcomptype()}): se requiere PCM 16-bit sin compresion")
            if w.getsampwidth() != 2:
                raise DeriveError(EXIT_FORMAT_INCOMPATIBLE, f"sample width {w.getsampwidth()*8}-bit no soportado: se requiere PCM 16-bit")
            n_channels = w.getnchannels()
            n_frames = w.getnframes()
            sample_rate = w.getframerate()
            raw = w.readframes(n_frames)
    except DeriveError:
        raise
    except (wave.Error, EOFError, OSError) as exc:
        raise DeriveError(EXIT_FILE_NOT_FOUND, f"no se pudo leer {path}: {exc}") from exc

    interleaved = array.array("h")
    interleaved.frombytes(raw[: len(raw) // 2 * 2])  # descarta byte impar si lo hay
    channels = [interleaved[i::n_channels] for i in range(n_channels)]
    return channels, sample_rate, n_channels


def encode_wav(path: str, channels: list, sample_rate: int) -> None:
    n_channels = len(channels)
    n_frames = len(channels[0])
    interleaved = array.array("h")
    for i in range(n_frames):
        for ch in channels:
            interleaved.append(ch[i])
    try:
        with wave.open(path, "wb") as w:
            w.setnchannels(n_channels)
            w.setsampwidth(2)
            w.setframerate(sample_rate)
            w.writeframes(interleaved.tobytes())
    except (wave.Error, OSError) as exc:
        raise DeriveError(EXIT_DERIVE_FAILED, f"fallo al escribir {path}: {exc}") from exc


def _clamp(v: int) -> int:
    return MAX_S16 if v > MAX_S16 else MIN_S16 if v < MIN_S16 else v


# ---------------------------------------------------------------------------
# Derivaciones (aisladas: la lógica se testea sin dependencias)
# ---------------------------------------------------------------------------

def apply_preview(channels: list, sample_rate: int, cfg: dict):
    """Recorta a los primeros preview_seconds con fade lineal en las últimas fade_seconds."""
    target_frames = int(sample_rate * cfg["preview_seconds"])
    n_frames = min(len(channels[0]), target_frames)
    fade_frames = int(sample_rate * cfg["fade_seconds"])
    fade_frames = min(fade_frames, n_frames)

    out = []
    for ch in channels:
        seg = ch[:n_frames]
        if fade_frames > 0:
            seg = array.array("h", seg)  # copia: no mutar el input
            start = n_frames - fade_frames
            for i in range(fade_frames):
                factor = (fade_frames - i) / fade_frames  # 1.0 → 0.0 lineal
                seg[start + i] = _clamp(int(round(seg[start + i] * factor)))
        out.append(seg)
    return out, n_frames


def apply_instrumental(channels: list, sample_rate: int, cfg: dict):
    """Supresión de canal central: out_ch = ch − k·mid, mid = (L+R)/2, k = suppression.

    La voz TTS está centrada (L≈R) ⇒ se cancela; los elementos laterales
    (instrumentos estéreo) sobreviven. k<1 conserva parte del centro.
    """
    if len(channels) < 2:
        raise DeriveError(
            EXIT_FORMAT_INCOMPATIBLE,
            "instrumental requiere WAV estereo con voz centrada; el master es mono",
        )
    k = cfg["instrumental_suppression"]
    left, right = channels[0], channels[1]
    n_frames = min(len(left), len(right))
    half_k = k / 2.0
    out_l = array.array("h", bytes(2 * n_frames))
    out_r = array.array("h", bytes(2 * n_frames))
    for i in range(n_frames):
        mid_l = int(round((left[i] + right[i]) * half_k))
        out_l[i] = _clamp(left[i] - mid_l)
        out_r[i] = _clamp(right[i] - mid_l)
    return [out_l, out_r], n_frames


# ---------------------------------------------------------------------------
# Acciones
# ---------------------------------------------------------------------------

def derive_track(req: dict, cfg: dict | None = None) -> dict:
    cfg = cfg or load_config()
    channels, sample_rate, _n_channels = decode_wav(req["input_wav"])

    if req["action"] == "preview":
        out_channels, n_frames = apply_preview(channels, sample_rate, cfg)
    else:
        out_channels, n_frames = apply_instrumental(channels, sample_rate, cfg)

    encode_wav(req["output_wav"], out_channels, sample_rate)
    return {
        "ok": True,
        "action": req["action"],
        "seconds": round(n_frames / sample_rate, 4),
        "sample_rate": sample_rate,
    }


# ---------------------------------------------------------------------------
# CLI fail-closed
# ---------------------------------------------------------------------------

def run_cli(stdin_stream=None, stdout_stream=None, stderr_stream=None) -> int:
    import sys
    stdin_stream = stdin_stream if stdin_stream is not None else sys.stdin
    stdout_stream = stdout_stream if stdout_stream is not None else sys.stdout
    stderr_stream = stderr_stream if stderr_stream is not None else sys.stderr
    try:
        req = read_request(stdin_stream)
        payload = derive_track(req)
        stdout_stream.write(json.dumps(payload) + "\n")
        stdout_stream.flush()
        return EXIT_OK
    except DeriveError as exc:
        payload = json.dumps({"ok": False, "error": str(exc), "exit_code": exc.exit_code})
        stdout_stream.write(payload + "\n")
        stderr_stream.write(payload + "\n")
        return exc.exit_code
    except Exception as exc:  # nunca exit 0 ante lo imprevisto (fail-closed)
        payload = json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}", "exit_code": EXIT_UNEXPECTED})
        stdout_stream.write(payload + "\n")
        stderr_stream.write(payload + "\n")
        return EXIT_UNEXPECTED


if __name__ == "__main__":
    import sys
    sys.exit(run_cli())
