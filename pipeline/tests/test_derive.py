# test_derive.py — Tests del contrato stdin/stdout de derive.py (ADR 0002 punto 3)
# Corren SIN torch/audioseal/numpy: derive.py usa solo stdlib (wave/array).
# Lo que se testea aquí: validación de request, exit codes, fail-closed, y la
# matemática de preview (recorte + fade lineal) e instrumental (cancelación de centro).
# La retención de la marca AudioSeal en los derivados se testea con el modelo real
# en tests/audio/test_derive_audioseal_real.py (repo pipeline / CI nocturno).

import io
import json
import math
import struct
import wave
from pathlib import Path

import pytest

import derive as dv


# ---------------------------------------------------------------------------
# Helpers: WAV PCM 16-bit de verdad (sin torchaudio)
# ---------------------------------------------------------------------------

def write_wav(path: Path, channels_data, sample_rate: int = 16000):
    """channels_data: lista de listas de int16, una por canal."""
    n_channels = len(channels_data)
    n_frames = len(channels_data[0])
    with wave.open(str(path), "wb") as w:
        w.setnchannels(n_channels)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        frames = bytearray()
        for i in range(n_frames):
            for ch in channels_data:
                frames += struct.pack("<h", ch[i])
        w.writeframes(bytes(frames))


def read_wav(path: Path):
    with wave.open(str(path), "rb") as w:
        assert w.getsampwidth() == 2 and w.getcomptype() == "NONE"
        raw = w.readframes(w.getnframes())
        n_channels = w.getnchannels()
        import array
        interleaved = array.array("h")
        interleaved.frombytes(raw)
        channels = [interleaved[i::n_channels] for i in range(n_channels)]
        return channels, w.getframerate()


def sine(samples: int, rate: int = 16000, freq: int = 440, amp: int = 12000) -> list:
    return [int(amp * math.sin(2 * math.pi * freq * i / rate)) for i in range(samples)]


@pytest.fixture
def stereo_master(tmp_path):
    """Master estereo con 'voz' centrada (L==R) e 'instrumento' lateral (solo L)."""
    p = tmp_path / "master-marked.wav"
    voice = sine(16000, freq=220)              # centrada
    instrument = sine(16000, freq=880, amp=6000)  # lateral (solo izquierda)
    left = [voice[i] + instrument[i] for i in range(16000)]
    right = list(voice)                       # solo voz
    write_wav(p, [left, right])
    return p


@pytest.fixture
def mono_master(tmp_path):
    p = tmp_path / "mono-marked.wav"
    write_wav(p, [sine(16000)])
    return p


def run(payload: dict):
    stdin = io.StringIO(json.dumps(payload))
    captured_out, captured_err = io.StringIO(), io.StringIO()
    code = dv.run_cli(stdin, captured_out, captured_err)
    return code, captured_out.getvalue(), captured_err.getvalue()


def abs_energy(ch) -> int:
    return sum(abs(int(v)) for v in ch)


def ok_last_line(text: str) -> dict:
    return json.loads(text.strip().splitlines()[-1])


# ---------------------------------------------------------------------------
# Validación del request (exit 2)
# ---------------------------------------------------------------------------

def test_rejects_non_json_stdin():
    code, out, _ = run({"action": "no-json"})
    # bypass: alimentamos stdin inválido directamente
    captured_out, captured_err = io.StringIO(), io.StringIO()
    code = dv.run_cli(io.StringIO("no es json"), captured_out, captured_err)
    assert code == dv.EXIT_BAD_REQUEST
    payload = json.loads(captured_out.getvalue().strip().splitlines()[-1])
    assert payload["ok"] is False


def test_rejects_non_object_json():
    captured_out, captured_err = io.StringIO(), io.StringIO()
    code = dv.run_cli(io.StringIO("[1]"), captured_out, captured_err)
    assert code == dv.EXIT_BAD_REQUEST


def test_rejects_unknown_action():
    with pytest.raises(dv.DeriveError) as e:
        dv.read_request(io.StringIO('{"action":"explode"}'))
    assert e.value.exit_code == dv.EXIT_BAD_REQUEST


def test_rejects_missing_fields():
    with pytest.raises(dv.DeriveError) as e:
        dv.read_request(io.StringIO('{"action":"preview"}'))
    assert e.value.exit_code == dv.EXIT_BAD_REQUEST


def test_rejects_stdin_binary_input_dash():
    with pytest.raises(dv.DeriveError) as e:
        dv.read_request(io.StringIO('{"action":"preview","input_wav":"-","output_wav":"o.wav"}'))
    assert e.value.exit_code == dv.EXIT_BAD_REQUEST
    # '-' no soportado a propósito: el master marcado vive en disco (ADR 0002 punto 3)


def test_rejects_output_equals_input():
    with pytest.raises(dv.DeriveError) as e:
        dv.read_request(io.StringIO('{"action":"preview","input_wav":"a.wav","output_wav":"a.wav"}'))
    assert e.value.exit_code == dv.EXIT_BAD_REQUEST


# ---------------------------------------------------------------------------
# Archivo ausente (exit 3)
# ---------------------------------------------------------------------------

def test_missing_input_file_exit_3(tmp_path):
    code, out, err = run({"action": "preview", "input_wav": str(tmp_path / "ghost.wav"),
                          "output_wav": str(tmp_path / "out.wav")})
    assert code == dv.EXIT_FILE_NOT_FOUND
    payload = ok_last_line(out)
    assert payload["ok"] is False and payload["exit_code"] == dv.EXIT_FILE_NOT_FOUND


# ---------------------------------------------------------------------------
# Preview: recorte a preview_seconds + fade lineal final
# ---------------------------------------------------------------------------

def test_preview_trims_to_configured_seconds(stereo_master, tmp_path):
    """Master de 1 s < preview_seconds(30) ⇒ se entrega completo (n_frames = min())."""
    out = tmp_path / "preview.wav"
    code, stdout, _ = run({"action": "preview", "input_wav": str(stereo_master),
                           "output_wav": str(out)})
    assert code == dv.EXIT_OK
    payload = ok_last_line(stdout)
    assert payload["ok"] is True and payload["action"] == "preview"
    assert payload["seconds"] == pytest.approx(1.0)


def test_preview_trims_long_master(mono_master, tmp_path):
    # master de 1 s con preview_seconds=0.5 vía config override
    cfg_path = tmp_path / "derive.json"
    cfg_path.write_text(json.dumps({"preview_seconds": 0.5, "fade_seconds": 0.1}))
    import os
    old = os.environ.get("DERIVE_CONFIG")
    os.environ["DERIVE_CONFIG"] = str(cfg_path)
    try:
        out = tmp_path / "preview.wav"
        code, stdout, _ = run({"action": "preview", "input_wav": str(mono_master),
                               "output_wav": str(out)})
        assert code == dv.EXIT_OK
        channels, sr = read_wav(out)
        assert len(channels[0]) == 8000  # 0.5 s × 16000 Hz
    finally:
        if old is None:
            os.environ.pop("DERIVE_CONFIG", None)
        else:
            os.environ["DERIVE_CONFIG"] = old


def test_preview_fade_is_linear_at_end(mono_master, tmp_path):
    # preview completo del master de 1 s con fade de 0.5 s: la segunda mitad decae linealmente
    cfg_path = tmp_path / "derive.json"
    cfg_path.write_text(json.dumps({"preview_seconds": 30, "fade_seconds": 0.5}))
    import os
    os.environ["DERIVE_CONFIG"] = str(cfg_path)
    try:
        out = tmp_path / "preview.wav"
        code, _, _ = run({"action": "preview", "input_wav": str(mono_master),
                          "output_wav": str(out)})
        assert code == dv.EXIT_OK
        channels, _ = read_wav(out)
        ch = channels[0]
        n = len(ch)
        fade_n = 8000  # 0.5 s × 16000 Hz
        # energía de la mitad SIN fade vs la mitad CON fade lineal (factor medio 0.5)
        head_energy = abs_energy(ch[: n - fade_n])
        tail_energy = abs_energy(ch[n - fade_n:])
        assert tail_energy < head_energy * 0.60
        assert tail_energy > head_energy * 0.40  # lineal, no hard-cut
        assert abs(ch[-1]) < abs(ch[n - fade_n - 64])  # el final ≈ 0, el arranque del fade no
    finally:
        os.environ.pop("DERIVE_CONFIG", None)


def test_preview_preserves_stereo_channels(stereo_master, tmp_path):
    out = tmp_path / "preview.wav"
    code, _, _ = run({"action": "preview", "input_wav": str(stereo_master),
                      "output_wav": str(out)})
    assert code == dv.EXIT_OK
    with wave.open(str(out), "rb") as w:
        assert w.getnchannels() == 2


# ---------------------------------------------------------------------------
# Instrumental: cancelación del centro
# ---------------------------------------------------------------------------

def test_instrumental_removes_centered_voice(stereo_master, tmp_path):
    out = tmp_path / "instrumental.wav"
    code, stdout, _ = run({"action": "instrumental", "input_wav": str(stereo_master),
                           "output_wav": str(out)})
    assert code == dv.EXIT_OK
    payload = ok_last_line(stdout)
    assert payload["action"] == "instrumental"
    (out_l, out_r), _ = read_wav(out)
    # Cancelación de centro: por construcción out_l = inst/2 (la voz L==R se elimina
    # algebraicamente). Triple criterio sobre el canal izquierdo de salida:
    voice = sine(16000, freq=220)
    instrument = sine(16000, freq=880, amp=6000)
    out_energy = abs_energy(out_l)
    # 1) La energía restante ES el instrumento a media escala (± redondeo entero).
    assert out_energy == pytest.approx(abs_energy(instrument) / 2, rel=0.15)
    # 2) Correlación con la voz ≈ 0: la voz se canceló de verdad.
    corr_voice = sum(a * b for a, b in zip(list(out_l), voice))
    assert abs(corr_voice) < abs_energy(voice) * 0.05
    # 3) Lo que sobrevive correlaciona positivamente con el instrumento.
    corr_inst = sum(a * b for a, b in zip(list(out_l), instrument))
    assert corr_inst > 0


def test_instrumental_keeps_side_instrument(stereo_master, tmp_path):
    out = tmp_path / "instrumental.wav"
    run({"action": "instrumental", "input_wav": str(stereo_master), "output_wav": str(out)})
    (out_l, _), _ = read_wav(out)
    instrument = sine(16000, freq=880, amp=6000)
    assert abs_energy(out_l) > 0  # el lateral sobrevive
    corr = sum(a * b for a, b in zip(list(out_l)[:4000], instrument[:4000]))
    assert corr > 0  # correlación positiva con el instrumento original


def test_instrumental_mono_rejects_exit_6(mono_master, tmp_path):
    code, out, err = run({"action": "instrumental", "input_wav": str(mono_master),
                          "output_wav": str(tmp_path / "inst.wav")})
    assert code == dv.EXIT_FORMAT_INCOMPATIBLE
    payload = ok_last_line(out)
    assert payload["ok"] is False and payload["exit_code"] == dv.EXIT_FORMAT_INCOMPATIBLE


# ---------------------------------------------------------------------------
# Formato incompatible (exit 6): WAV comprimido o width≠16
# ---------------------------------------------------------------------------

def test_rejects_8bit_wav_exit_6(tmp_path):
    import array as _array
    p = tmp_path / "8bit.wav"
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(1)
        w.setframerate(16000)
        w.writeframes(bytes([128] * 1000))
    code, out, _ = run({"action": "preview", "input_wav": str(p),
                        "output_wav": str(tmp_path / "o.wav")})
    assert code == dv.EXIT_FORMAT_INCOMPATIBLE


def test_rejects_not_a_wav_exit_3(tmp_path):
    p = tmp_path / "fake.wav"
    p.write_bytes(b"esto no es un wav")
    code, out, _ = run({"action": "preview", "input_wav": str(p),
                        "output_wav": str(tmp_path / "o.wav")})
    assert code == dv.EXIT_FILE_NOT_FOUND  # ilegible ⇒ exit 3 (fail-closed, no publica nada)


# ---------------------------------------------------------------------------
# Fail-closed: error inesperado ⇒ exit 70, jamás exit 0
# ---------------------------------------------------------------------------

def test_unexpected_exception_exit_70(mono_master, tmp_path, monkeypatch):
    def explode(req, cfg):
        raise RuntimeError("caos total")
    monkeypatch.setattr(dv, "derive_track", explode)
    code, out, err = run({"action": "preview", "input_wav": str(mono_master),
                          "output_wav": str(tmp_path / "o.wav")})
    assert code == dv.EXIT_UNEXPECTED
    assert ok_last_line(out)["exit_code"] == dv.EXIT_UNEXPECTED


# ---------------------------------------------------------------------------
# Integración como subproceso real (como lo invoca el orquestador Node)
# ---------------------------------------------------------------------------

def test_subprocess_cli_bad_request_exit_nonzero(tmp_path):
    import subprocess, sys
    proc = subprocess.run(
        [sys.executable, str(Path(dv.__file__))],
        input='{"action":' + "malformed",
        capture_output=True, text=True,
    )
    assert proc.returncode != 0
    payload = json.loads(proc.stdout.strip().splitlines()[-1])
    assert payload["ok"] is False
