#!/usr/bin/env python3
# watermark.py — Paso de watermarking forense AudioSeal (ADR 0002)
# Contrato stdin/stdout: docs/decisions/0002-audioseal-python.md §2.1
# Fail-closed: cualquier error ⇒ exit ≠ 0 + JSON {"ok": false, "error": ...} en stdout y stderr.
# El orquestador Node trata cualquier exit ≠ 0 como aborto del track.
#
# STDIN (un único objeto JSON):
#   {
#     "action": "embed" | "verify",
#     "input_wav": "ruta o '-' para stdin binario",
#     "output_wav": "ruta (solo embed)",
#     "watermark_id": "{micro}:{album_id}:{track_id}:{language}:{version}"
#   }
# STDOUT (exit 0):
#   {"ok": true, "action": "...", "detect_confidence": 0.97, "threshold": 0.90}
#
# Códigos de salida:
#    0 ok
#    1 confianza de detección < umbral (verify)
#    2 stdin/JSON inválido o campos faltantes
#    3 archivo de entrada no encontrado
#    4 audioseal/torch indisponibles
#    5 fallo durante embed
#    6 mensaje detectado no coincide con watermark_id
#   70 error inesperado
#
# Umbral: NO hardcodeado (ADR 0002 punto 6). Se lee de config/watermark.json
# (ruta por defecto ../config/watermark.json respecto a este script),
# override con la variable de entorno WATERMARK_CONFIG.

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

EXIT_OK = 0
EXIT_BELOW_THRESHOLD = 1
EXIT_BAD_REQUEST = 2
EXIT_FILE_NOT_FOUND = 3
EXIT_MODEL_UNAVAILABLE = 4
EXIT_EMBED_FAILED = 5
EXIT_MESSAGE_MISMATCH = 6
EXIT_UNEXPECTED = 70

VALID_ACTIONS = ("embed", "verify")
N_BITS = 16
DEFAULT_SAMPLE_RATE = 16000

WATERMARK_ID_RE = re.compile(r"^[^:\s]+:[^:\s]+:[^:\s]+:[^:\s]+:[^:\s]+$")

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_CONFIG = SCRIPT_DIR.parent / "config" / "watermark.json"


class WatermarkError(Exception):
    """Error esperado del contrato: se serializa como {"ok": false} y sale con su código."""

    def __init__(self, exit_code: int, message: str):
        super().__init__(message)
        self.exit_code = exit_code


# ---------------------------------------------------------------------------
# Configuración y contrato stdin/stdout
# ---------------------------------------------------------------------------

def load_config() -> dict:
    path = Path(os.environ.get("WATERMARK_CONFIG", str(DEFAULT_CONFIG)))
    cfg: dict = {}
    if path.is_file():
        cfg = json.loads(path.read_text(encoding="utf-8"))
    return {
        "threshold": float(cfg.get("threshold", 0.90)),
        "sample_rate": int(cfg.get("sample_rate", DEFAULT_SAMPLE_RATE)),
        "generator_model": str(cfg.get("generator_model", "audioseal_wm_16bits")),
        "detector_model": str(cfg.get("detector_model", "audioseal_detector_16bits")),
    }


def read_request(stream) -> dict:
    raw = stream.read()
    try:
        req = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise WatermarkError(EXIT_BAD_REQUEST, f"stdin no contiene JSON valido: {exc}") from exc
    if not isinstance(req, dict):
        raise WatermarkError(EXIT_BAD_REQUEST, "stdin debe ser un objeto JSON")

    action = req.get("action")
    if action not in VALID_ACTIONS:
        raise WatermarkError(EXIT_BAD_REQUEST, f"action debe ser {' o '.join(VALID_ACTIONS)}, got: {action!r}")

    watermark_id = req.get("watermark_id")
    if not isinstance(watermark_id, str) or not WATERMARK_ID_RE.match(watermark_id):
        raise WatermarkError(
            EXIT_BAD_REQUEST,
            "watermark_id debe tener formato {micro}:{album_id}:{track_id}:{language}:{version}",
        )

    input_wav = req.get("input_wav")
    if not isinstance(input_wav, str) or not input_wav:
        raise WatermarkError(EXIT_BAD_REQUEST, "input_wav es obligatorio ('-' = stdin binario)")

    if action == "embed":
        output_wav = req.get("output_wav")
        if not isinstance(output_wav, str) or not output_wav:
            raise WatermarkError(EXIT_BAD_REQUEST, "output_wav es obligatorio para embed")
        if output_wav == "-":
            raise WatermarkError(EXIT_BAD_REQUEST, "output_wav no puede ser '-'")
        if output_wav == input_wav:
            raise WatermarkError(EXIT_BAD_REQUEST, "output_wav no puede coincidir con input_wav")

    return req


# ---------------------------------------------------------------------------
# Bits deterministas del watermark_id (payload de 16 bits de AudioSeal)
# ---------------------------------------------------------------------------

def bits_from_id(watermark_id: str) -> list[int]:
    """Deriva 16 bits deterministas de watermark_id (SHA-256, bit bajo a alto)."""
    digest = int(hashlib.sha256(watermark_id.encode("utf-8")).hexdigest(), 16)
    return [(digest >> i) & 1 for i in range(N_BITS)]


# ---------------------------------------------------------------------------
# Carga diferida de modelos (torch + AudioSeal)
# ---------------------------------------------------------------------------

def load_models(cfg: dict):
    """Importa torch/torchaudio/audioseal SOLO cuando se necesita. Devuelve (torch, torchaudio, gen, det)."""
    try:
        import torch
        import torchaudio
        from audioseal import load_detector, load_generator
    except ImportError as exc:
        raise WatermarkError(
            EXIT_MODEL_UNAVAILABLE,
            f"dependencias de audio no disponibles (instalar requirements-audio.txt): {exc}",
        ) from exc
    try:
        generator = load_generator(cfg["generator_model"])
        detector = load_detector(cfg["detector_model"])
    except Exception as exc:
        raise WatermarkError(EXIT_MODEL_UNAVAILABLE, f"fallo al cargar modelos AudioSeal: {exc}") from exc
    return torch, torchaudio, generator, detector


# ---------------------------------------------------------------------------
# I/O de audio (aislado para poder mockear en tests sin torch)
# ---------------------------------------------------------------------------

def decode_wav(torchaudio, source: str):
    """Devuelve (wav[ch, samples], sample_rate). 'source' = '-' lee stdin binario."""
    if source == "-":
        data = sys.stdin.buffer.read()
        fd, tmp = tempfile.mkstemp(suffix=".wav")
        try:
            with os.fdopen(fd, "wb") as fh:
                fh.write(data)
            wav, sr = torchaudio.load(tmp)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    else:
        if not Path(source).is_file():
            raise WatermarkError(EXIT_FILE_NOT_FOUND, f"archivo no encontrado: {source}")
        wav, sr = torchaudio.load(source)
    if wav.dim() == 1:
        wav = wav.unsqueeze(0)
    return wav, int(sr)


def encode_wav(torchaudio, wav, sample_rate: int, destination: str) -> None:
    try:
        torchaudio.save(destination, wav, sample_rate)
    except Exception as exc:
        raise WatermarkError(EXIT_EMBED_FAILED, f"fallo al escribir {destination}: {exc}") from exc


# ---------------------------------------------------------------------------
# Operaciones de modelo (aisladas: la lógica del contrato se testea con fakes)
# ---------------------------------------------------------------------------

def _to_sample_rate(torchaudio, wav, source_rate: int, target_rate: int):
    if source_rate == target_rate:
        return wav
    import torchaudio.functional as TF
    return TF.resample(wav, source_rate, target_rate)


def _generate(models, wav, sample_rate: int, bits: list[int]):
    torch = models[0]
    generator = models[2]
    message = torch.tensor([[float(b) for b in bits]])
    watermarked, _ = generator(wav, sample_rate, message=message)
    return watermarked


def _detect(models, wav, sample_rate: int):
    """Devuelve (confidence, bits_detectados)."""
    torch = models[0]
    detector = models[3]
    result, message = detector(wav, sample_rate)
    confidence = float(torch.as_tensor(result).float().mean())
    return confidence, _message_bits(torch, message)


def _message_bits(torch, message) -> list[int]:
    """Normaliza el mensaje detectado (tensor (1,16) o (1,16,frames)) a 16 bits 0/1."""
    if torch is not None and hasattr(message, "dim"):
        t = message
        if t.dim() == 3:
            t = t.mean(dim=2)
        t = t.reshape(-1)[:N_BITS]
        return [1 if float(v) > 0.5 else 0 for v in t]
    flat = list(message)[:N_BITS]
    return [1 if float(v) > 0.5 else 0 for v in flat]


# ---------------------------------------------------------------------------
# Acciones embed / verify
# ---------------------------------------------------------------------------

def embed_track(models, req: dict, cfg: dict) -> None:
    torchaudio = models[1]
    wav, sr = decode_wav(torchaudio, req["input_wav"])
    wav16 = _to_sample_rate(torchaudio, wav, sr, cfg["sample_rate"])

    bits = bits_from_id(req["watermark_id"])
    try:
        watermarked = _generate(models, wav16, cfg["sample_rate"], bits)
    except WatermarkError:
        raise
    except Exception as exc:
        raise WatermarkError(EXIT_EMBED_FAILED, f"embed fallo: {exc}") from exc

    # AudioSeal opera a 16 kHz; el master guardado conserva el sample rate original.
    wav_out = _to_sample_rate(torchaudio, watermarked, cfg["sample_rate"], sr)
    encode_wav(torchaudio, wav_out, sr, req["output_wav"])


def verify_track(models, req: dict, cfg: dict) -> float:
    torchaudio = models[1]
    wav, sr = decode_wav(torchaudio, req["input_wav"])
    wav16 = _to_sample_rate(torchaudio, wav, sr, cfg["sample_rate"])

    try:
        confidence, detected = _detect(models, wav16, cfg["sample_rate"])
    except WatermarkError:
        raise
    except Exception as exc:
        raise WatermarkError(EXIT_MESSAGE_MISMATCH, f"verificacion fallo: {exc}") from exc

    expected = bits_from_id(req["watermark_id"])
    if list(detected) != expected:
        raise WatermarkError(
            EXIT_MESSAGE_MISMATCH,
            f"mensaje detectado no coincide con watermark_id: {detected} != {expected}",
        )
    if confidence < cfg["threshold"]:
        raise WatermarkError(
            EXIT_BELOW_THRESHOLD,
            f"detect_confidence {confidence:.4f} < threshold {cfg['threshold']}",
        )
    return confidence


def process(req: dict, cfg: dict | None = None) -> dict:
    cfg = cfg or load_config()
    if req["action"] == "embed":
        embed_track(load_models(cfg), req, cfg)
        return {"ok": True, "action": "embed"}
    confidence = verify_track(load_models(cfg), req, cfg)
    return {
        "ok": True,
        "action": "verify",
        "detect_confidence": round(confidence, 4),
        "threshold": cfg["threshold"],
    }


# ---------------------------------------------------------------------------
# CLI fail-closed
# ---------------------------------------------------------------------------

def run_cli(stdin_stream=None) -> int:
    stdin_stream = stdin_stream if stdin_stream is not None else sys.stdin
    try:
        req = read_request(stdin_stream)
        payload = process(req)
        sys.stdout.write(json.dumps(payload) + "\n")
        sys.stdout.flush()
        return EXIT_OK
    except WatermarkError as exc:
        payload = json.dumps({"ok": False, "error": str(exc), "exit_code": exc.exit_code})
        sys.stdout.write(payload + "\n")
        sys.stderr.write(payload + "\n")
        return exc.exit_code
    except Exception as exc:  # nunca exit 0 ante lo imprevisto (fail-closed)
        payload = json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}", "exit_code": EXIT_UNEXPECTED})
        sys.stdout.write(payload + "\n")
        sys.stderr.write(payload + "\n")
        return EXIT_UNEXPECTED


if __name__ == "__main__":
    sys.exit(run_cli())
