# test_derive_audioseal_real.py — Retención de la marca AudioSeal en los derivados
# Extensión de ADR 0002 §5 al paso derive.py: preview e instrumental se generan del
# master YA marcado, y la marca debe seguir siendo VERIFICABLE (≥ 0.90) en ambos.
# Corre SOLO con AudioSeal real (repo pipeline / CI nocturno); sin torch ⇒ auto-skip.
# Aquí NO se testea el DSP de derive.py (eso ya está cubierto sin torch en
# pipeline/tests/test_derive.py): aquí se testea la propiedad forense del sistema.

import math

import json
import struct
import subprocess
import sys
import wave
from pathlib import Path

import pytest

torch = pytest.importorskip("torch")  # sin torch ⇒ SKIP, no FAIL

TESTS_AUDIO_DIR = Path(__file__).resolve().parent
PIPELINE_DIR = TESTS_AUDIO_DIR.parent
WM = PIPELINE_DIR / "audio" / "watermark.py"
DV = PIPELINE_DIR / "audio" / "derive.py"
WM_ID = "worship:bench-000:track-000:es:v1"


def write_sine_wav(path: Path, seconds: float, rate: int = 16000, stereo: bool = False):
    """WAV PCM 16-bit puro con wave/struct: senoidal 'voz'; si estereo, L=R (voz centrada)."""
    n = int(rate * seconds)
    frames = bytearray()
    for i in range(n):
        s = int(12000 * math.sin(2 * math.pi * 220 * i / rate))
        frames += struct.pack("<h", s)
        if stereo:
            frames += struct.pack("<h", s)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2 if stereo else 1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(bytes(frames))


def run_step(script: Path, payload: dict) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(script)],
        input=json.dumps(payload), capture_output=True, text=True, timeout=1800,
    )


def verified_master(tmp_path: Path) -> Path:
    """Embed + verify del master mono (garantía fail-closed antes de derivar)."""
    src = tmp_path / "clean.wav"
    write_sine_wav(src, seconds=3.0, stereo=True)
    marked = tmp_path / "master.wav"
    emb = run_step(WM, {"action": "embed", "input_wav": str(src),
                        "output_wav": str(marked), "watermark_id": WM_ID})
    assert emb.returncode == 0, emb.stdout + emb.stderr
    ver = run_step(WM, {"action": "verify", "input_wav": str(marked),
                        "watermark_id": WM_ID})
    assert ver.returncode == 0, ver.stdout + ver.stderr  # ≥ 0.90 garantizado
    return marked


def verify_marks(path: Path) -> float:
    ver = run_step(WM, {"action": "verify", "input_wav": str(path),
                        "watermark_id": WM_ID})
    assert ver.returncode == 0, ver.stdout + ver.stderr
    return json.loads(ver.stdout.splitlines()[-1])["detect_confidence"]


@pytest.mark.slow
def test_preview_retains_watermark(tmp_path):
    """ADR 0002 punto 3 + §5: el preview derivado del master marcado sigue verificándose."""
    marked = verified_master(tmp_path)
    preview = tmp_path / "preview.wav"
    der = run_step(DV, {"action": "preview", "input_wav": str(marked),
                        "output_wav": str(preview)})
    assert der.returncode == 0, der.stdout + der.stderr
    conf = verify_marks(preview)
    assert conf >= 0.90  # criterio ADR 0002 §5 aplicado al derivado


@pytest.mark.slow
def test_instrumental_retains_watermark(tmp_path):
    """La cancelación de centro NO destruye la marca: sigue verificándose ≥ 0.90."""
    marked = verified_master(tmp_path)
    inst = tmp_path / "instrumental.wav"
    der = run_step(DV, {"action": "instrumental", "input_wav": str(marked),
                        "output_wav": str(inst)})
    assert der.returncode == 0, der.stdout + der.stderr
    conf = verify_marks(inst)
    assert conf >= 0.90
