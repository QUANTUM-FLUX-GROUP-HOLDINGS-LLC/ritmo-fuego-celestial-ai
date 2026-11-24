# test_audioseal_real.py — Tests de ADR 0002 §5 con AudioSeal REAL (torch requerido)
# Corren en el repo pipeline y en CI nocturno (ROADMAP §2.5); en CI de contrato
# (sin torch instalado) se saltan automáticamente. El workflow de referencia está
# en pipeline/workflows/publish-watermark-test.yml.

import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path

import pytest

torch = pytest.importorskip("torch")  # sin torch ⇒ SKIP, no FAIL

WM = Path(__file__).resolve().parent.parent / "audio" / "watermark.py"
WM_ID = "worship:bench-000:track-000:es:v1"


def write_sine_wav(path: Path, seconds: float = 2.0, rate: int = 16000):
    """Genera un WAV PCM mono válido sin torchaudio (útil también para el benchmark)."""
    n = int(rate * seconds)
    frames = b"".join(
        struct.pack("<h", int(12000 * math.sin(2 * math.pi * 440 * i / rate)))
        for i in range(n)
    )
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(frames)


def run_watermark(payload: dict) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(WM)],
        input=json.dumps(payload), capture_output=True, text=True, timeout=600,
    )


@pytest.mark.slow
def test_embed_then_verify_roundtrip(tmp_path):
    src = tmp_path / "clean.wav"
    marked = tmp_path / "master.wav"
    write_sine_wav(src)

    emb = run_watermark({"action": "embed", "input_wav": str(src),
                         "output_wav": str(marked), "watermark_id": WM_ID})
    assert emb.returncode == 0, emb.stdout + emb.stderr
    assert json.loads(emb.stdout.splitlines()[-1])["ok"] is True
    assert marked.exists()

    ver = run_watermark({"action": "verify", "input_wav": str(marked),
                         "watermark_id": WM_ID})
    assert ver.returncode == 0, ver.stdout + ver.stderr
    out = json.loads(ver.stdout.splitlines()[-1])
    # Criterio ADR 0002 §5: detect_confidence ≥ 0.90
    assert out["detect_confidence"] >= 0.90, out


@pytest.mark.slow
def test_verify_unmarked_audio_fails_closed(tmp_path):
    src = tmp_path / "clean.wav"
    write_sine_wav(src)

    ver = run_watermark({"action": "verify", "input_wav": str(src),
                         "watermark_id": WM_ID})
    # Criterio ADR 0002 §5: audio sin marcar ⇒ exit ≠ 0
    assert ver.returncode != 0
    out = json.loads(ver.stdout.splitlines()[-1])
    assert out["ok"] is False
