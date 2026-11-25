# test_benchmark_40min.py — Benchmark de peor caso F2 (bloqueante, ROADMAP §2.0)
# ESCENARIO: predicación de 40 min (micro ritmo-preaching, ARCHITECTURE §3.2) con
# torch COLD-START dentro del timeout de 90 min del workflow de publish.
#
# ESTADO: ESQUELETO — corre con AudioSeal real SOLO en el repo pipeline
# (ritmo-fuego-celestial-ai-pipeline) y en CI nocturno; sin torch ⇒ auto-skip.
# El slot correspondiente ya existe comentado en pipeline/workflows/
# publish-watermark-test.yml (descomentar al migrar).
#
# Qué mide y qué ASSERTA:
#   1. Cold-start de torch+AudioSeal (import + load de modelos) — segundos.
#   2. Embed de un WAV de 40 min — segundos y RSS pico aproximado.
#   3. Presupuesto total < 5400 s (90 min) con margen ≥ 2× (fail si total > 2700 s):
#      el workflow corre 10+ pasos más; el benchmark no puede consumir el timeout entero.
# Resultado impreso como línea `BENCHMARK: {...}` para extraerla del log de Actions.

import json
import math
import struct
import subprocess
import sys
import time
import wave
from pathlib import Path

import pytest

torch = pytest.importorskip("torch")  # sin torch ⇒ SKIP, no FAIL

BENCH_SECONDS = 40 * 60          # peor caso: predicación de 40 min
TOTAL_BUDGET_S = 5400            # timeout del job de publish (90 min)
SAFE_TOTAL_S = 2700              # margen ≥ 2×: fail si el benchmark alone supera esto
RATE = 16000

TESTS_AUDIO_DIR = Path(__file__).resolve().parent
WM = TESTS_AUDIO_DIR.parent / "audio" / "watermark.py"
WM_ID = "preaching:bench-40min:track-000:es:v1"


def write_40min_wav(path: Path, rate: int = RATE, seconds: float = BENCH_SECONDS):
    """WAV PCM 16-bit mono de 40 min generado por bloques (sin torch, memoria acotada)."""
    n = int(rate * seconds)
    block = rate * 60  # 1 min por bloque
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        written = 0
        while written < n:
            take = min(block, n - written)
            frames = b"".join(
                struct.pack("<h", int(12000 * math.sin(2 * math.pi * 220 * (written + i) / rate)))
                for i in range(take)
            )
            w.writeframes(frames)
            written += take


def run_step(payload: dict, timeout: int = TOTAL_BUDGET_S) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(WM)],
        input=json.dumps(payload), capture_output=True, text=True, timeout=timeout,
    )


def peak_rss_mb() -> float:
    try:
        import resource
        return resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024
    except Exception:
        return -1.0


@pytest.mark.slow
def test_benchmark_40min_within_budget(tmp_path):
    src = tmp_path / "sermon-40min.wav"
    marked = tmp_path / "master-40min.wav"

    t0 = time.monotonic()
    write_40min_wav(src)
    t_gen = time.monotonic() - t0  # no cuenta al presupuesto: el WAV real viene del TTS

    # 1) cold-start + embed de 40 min (torch se importa dentro del subproceso)
    t0 = time.monotonic()
    emb = run_step({"action": "embed", "input_wav": str(src),
                    "output_wav": str(marked), "watermark_id": WM_ID})
    t_embed = time.monotonic() - t0
    assert emb.returncode == 0, emb.stdout + emb.stderr

    # 2) verify del master completo
    t0 = time.monotonic()
    ver = run_step({"action": "verify", "input_wav": str(marked), "watermark_id": WM_ID})
    t_verify = time.monotonic() - t0
    assert ver.returncode == 0, ver.stdout + ver.stderr
    conf = json.loads(ver.stdout.splitlines()[-1])["detect_confidence"]
    assert conf >= 0.90  # criterio ADR 0002 §5 también en 40 min

    total = t_embed + t_verify
    report = {
        "wav_generation_s": round(t_gen, 1),
        "embed_s": round(t_embed, 1),
        "verify_s": round(t_verify, 1),
        "total_s": round(total, 1),
        "peak_rss_mb": round(peak_rss_mb(), 1),
        "budget_total_s": TOTAL_BUDGET_S,
        "budget_safe_s": SAFE_TOTAL_S,
        "margin_factor": round(TOTAL_BUDGET_S / max(total, 0.001), 1),
    }
    print(f"\nBENCHMARK: {json.dumps(report)}")

    assert total < SAFE_TOTAL_S, (
        f"benchmark de 40 min consume {total:.0f}s >= margen seguro {SAFE_TOTAL_S}s "
        f"(budget workflow {TOTAL_BUDGET_S}s): BLOQUEANTE F2 no superado — "
        f"requiere GPU o procesamiento por lotes (ADR 0002 punto 7)"
    )
