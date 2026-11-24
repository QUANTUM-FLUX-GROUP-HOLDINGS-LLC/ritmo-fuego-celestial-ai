# test_watermark.py — Tests del contrato stdin/stdout de watermark.py (ADR 0002 §2.1)
# Corren SIN torch/audioseal: los modelos se simulan con fakes y las funciones de
# modelo/_IO se monkeypatchean. La lógica fail-closed es lo que se testa aquí;
# el test con AudioSeal real corre en CI nocturno y en publish (ROADMAP §2.5).

import io
import json
import subprocess
import sys
from pathlib import Path

import pytest

import watermark as wm

WM_ID = "worship:album-001:track-01:es:v1"
BASE_REQ = {"action": "verify", "input_wav": "x.wav", "watermark_id": WM_ID}


# ---------------------------------------------------------------------------
# Fakes de módulos torch/torchaudio/modelos
# ---------------------------------------------------------------------------

class FakeTensor(list):
    """Lista anidada que simula lo mínimo de tensor torch: dim()/float()/mean()/reshape()/unsqueeze()."""

    def __init__(self, data, _dim=None):
        wrapped = [_wrap(i) for i in data]
        super().__init__(wrapped)
        self._dim = _dim if _dim is not None else (
            1 + max((getattr(i, "_dim", 0) for i in wrapped), default=0)
        )

    def dim(self):
        return self._dim

    def float(self):
        return self

    def mean(self, dim=None):
        if dim is None:
            vals = _flat(self)
            return sum(vals) / len(vals) if vals else 0.0
        # mean sobre el último eje (caso (1,16,frames)): promedia cada fila
        rows = [FakeTensor([_flat(r)]) for r in self] if self else []
        return FakeTensor([r] for r in rows) if rows else FakeTensor([])

    def squeeze(self, _):
        return self[0] if len(self) == 1 else self

    def unsqueeze(self, _):
        return FakeTensor([list(self)], _dim=self._dim + 1)

    def reshape(self, *_):
        return FakeTensor(_flat(self), _dim=1)


def _wrap(x):
    if isinstance(x, FakeTensor):
        return x
    if isinstance(x, (list, tuple)):
        return FakeTensor(list(x))
    return x


def _flat(x):
    out = []
    stack = [x]
    while stack:
        cur = stack.pop()
        if isinstance(cur, (list, tuple)):
            stack.extend(reversed(cur))
        else:
            out.append(float(cur))
    return out


class FakeTorch:
    @staticmethod
    def tensor(data, dtype=None):
        return data

    @staticmethod
    def as_tensor(value):
        if isinstance(value, FakeTensor):
            return value
        if isinstance(value, (list, tuple)):
            return FakeTensor(list(value))
        return FakeTensor([float(value)])

    class _F:
        pass


class FakeTorchaudio:
    class functional:
        @staticmethod
        def resample(wav, source_rate, target_rate):
            return wav  # no-op: los tests operan a 16 kHz

    @staticmethod
    def load(path):
        # (1 canal, 1600 muestras @ 16 kHz)
        return FakeTensor([FakeTensor([0.0] * 1600)]), 16000

    @staticmethod
    def save(path, wav, sample_rate):
        Path(path).write_bytes(b"RIFF-fake")


class FakeGenerator:
    def __call__(self, wav, sample_rate, message=None):
        assert message is not None
        assert len(message[0]) == wm.N_BITS
        return wav, None


class FakeDetectorConfidence(float):
    pass


class FakeDetectorOk:
    """Detector que 've' los bits correctos con confianza configurable."""

    def __init__(self, confidence=0.97, bits=None):
        self.confidence = confidence
        self.bits = bits

    def __call__(self, wav, sample_rate):
        bits = self.bits if self.bits is not None else wm.bits_from_id(WM_ID)
        return FakeTensor([self.confidence]), FakeTensor([bits], _dim=1)


def fake_models(confidence=0.97, bits=None, generator=None):
    return (
        FakeTorch,
        FakeTorchaudio,
        generator or FakeGenerator(),
        FakeDetectorOk(confidence, bits),
    )


@pytest.fixture
def wav(tmp_path):
    p = tmp_path / "in.wav"
    p.write_bytes(b"RIFF-fake")
    return p


# ---------------------------------------------------------------------------
# Validación del request (exit 2)
# ---------------------------------------------------------------------------

def test_rejects_non_json_stdin(capsys):
    code = wm.run_cli(io.StringIO("esto no es json"))
    assert code == wm.EXIT_BAD_REQUEST
    out = json.loads(capsys.readouterr().out)
    assert out["ok"] is False and out["exit_code"] == wm.EXIT_BAD_REQUEST


def test_rejects_non_object_json(capsys):
    code = wm.run_cli(io.StringIO("[1,2,3]"))
    assert code == wm.EXIT_BAD_REQUEST


def test_rejects_unknown_action():
    with pytest.raises(wm.WatermarkError) as e:
        wm.read_request(io.StringIO('{"action":"destroy"}'))
    assert e.value.exit_code == wm.EXIT_BAD_REQUEST


def test_rejects_malformed_watermark_id():
    bad = dict(BASE_REQ, watermark_id="sin-formato-valido")
    with pytest.raises(wm.WatermarkError) as e:
        wm.read_request(io.StringIO(json.dumps(bad)))
    assert e.value.exit_code == wm.EXIT_BAD_REQUEST


def test_accepts_valid_embed_request():
    good = {"action": "embed", "input_wav": "in.wav", "output_wav": "out.wav",
            "watermark_id": WM_ID}
    req = wm.read_request(io.StringIO(json.dumps(good)))
    assert req["action"] == "embed"


def test_embed_requires_output_wav():
    bad = {"action": "embed", "input_wav": "in.wav", "watermark_id": WM_ID}
    with pytest.raises(wm.WatermarkError) as e:
        wm.read_request(io.StringIO(json.dumps(bad)))
    assert e.value.exit_code == wm.EXIT_BAD_REQUEST


def test_embed_rejects_output_equals_input():
    bad = {"action": "embed", "input_wav": "same.wav", "output_wav": "same.wav",
           "watermark_id": WM_ID}
    with pytest.raises(wm.WatermarkError) as e:
        wm.read_request(io.StringIO(json.dumps(bad)))
    assert e.value.exit_code == wm.EXIT_BAD_REQUEST


# ---------------------------------------------------------------------------
# Archivo no encontrado (exit 3)
# ---------------------------------------------------------------------------

def test_verify_missing_file_exit_3(monkeypatch, tmp_path):
    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models())
    req = {"action": "verify", "input_wav": str(tmp_path / "nope.wav"), "watermark_id": WM_ID}
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    assert code == wm.EXIT_FILE_NOT_FOUND


# ---------------------------------------------------------------------------
# Dependencias ausentes (exit 4)
# ---------------------------------------------------------------------------

def test_missing_audioseal_exit_4(monkeypatch):
    import builtins
    real_import = builtins.__import__

    def blocked(name, *args, **kwargs):
        if name.startswith(("torch", "audioseal")):
            raise ImportError(name)
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", blocked)
    code = wm.run_cli(io.StringIO(json.dumps(BASE_REQ)))
    assert code == wm.EXIT_MODEL_UNAVAILABLE


# ---------------------------------------------------------------------------
# Embed (exit 0 / exit 5)
# ---------------------------------------------------------------------------

def test_embed_ok_writes_output(monkeypatch, wav, tmp_path):
    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models())
    out = tmp_path / "master.wav"
    req = {"action": "embed", "input_wav": str(wav), "output_wav": str(out),
           "watermark_id": WM_ID}
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    assert code == wm.EXIT_OK
    assert out.exists()


def test_embed_generator_crash_exit_5(monkeypatch, wav, tmp_path):
    class BrokenGen:
        def __call__(self, *a, **k):
            raise RuntimeError("boom")

    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models(generator=BrokenGen()))
    out = tmp_path / "master.wav"
    req = {"action": "embed", "input_wav": str(wav), "output_wav": str(out),
           "watermark_id": WM_ID}
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    assert code == wm.EXIT_EMBED_FAILED
    assert not out.exists()  # fail-closed: sin master sin marca


# ---------------------------------------------------------------------------
# Verify: test positivo (>= 0.90) y negativo (< umbral ⇒ exit ≠ 0) — ADR 0002 §5
# ---------------------------------------------------------------------------

def test_verify_positive_confidence_above_threshold(monkeypatch, wav, capsys):
    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models(confidence=0.97))
    req = dict(BASE_REQ, input_wav=str(wav))
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    out = json.loads(capsys.readouterr().out)
    assert code == wm.EXIT_OK
    assert out["ok"] is True and out["action"] == "verify"
    assert out["detect_confidence"] >= 0.90
    assert out["threshold"] == 0.90


def test_verify_negative_unmarked_audio_exits_nonzero(monkeypatch, wav):
    """Criterio ADR 0002 §5: audio sin marca ⇒ exit ≠ 0 (aquí simulado como confianza baja)."""
    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models(confidence=0.31))
    req = dict(BASE_REQ, input_wav=str(wav))
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    assert code == wm.EXIT_BELOW_THRESHOLD
    assert code != wm.EXIT_OK  # fail-closed explícito


def test_verify_message_mismatch_exit_6(monkeypatch, wav):
    wrong_bits = [0] * wm.N_BITS
    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models(confidence=0.99, bits=wrong_bits))
    req = dict(BASE_REQ, input_wav=str(wav))
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    assert code == wm.EXIT_MESSAGE_MISMATCH


def test_verify_threshold_read_from_config(monkeypatch, wav, tmp_path):
    cfg_path = tmp_path / "wm.json"
    cfg_path.write_text(json.dumps({"threshold": 0.5}))
    monkeypatch.setenv("WATERMARK_CONFIG", str(cfg_path))
    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models(confidence=0.62))
    req = dict(BASE_REQ, input_wav=str(wav))
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    assert code == wm.EXIT_OK  # 0.62 >= umbral 0.5 del config: pasa


# ---------------------------------------------------------------------------
# Determinismo del payload
# ---------------------------------------------------------------------------

def test_bits_from_id_deterministic_16_bits():
    a = wm.bits_from_id(WM_ID)
    b = wm.bits_from_id(WM_ID)
    assert a == b
    assert len(a) == 16
    assert set(a) <= {0, 1}


def test_bits_different_ids_differ():
    assert wm.bits_from_id(WM_ID) != wm.bits_from_id("worship:album-001:track-02:es:v1")


def test_process_embed_returns_ok_payload(monkeypatch, wav, tmp_path):
    monkeypatch.setattr(wm, "load_models", lambda cfg: fake_models())
    out = tmp_path / "m.wav"
    req = {"action": "embed", "input_wav": str(wav), "output_wav": str(out),
           "watermark_id": WM_ID}
    payload = wm.process(req)
    assert payload == {"ok": True, "action": "embed"}


# ---------------------------------------------------------------------------
# Error inesperado (exit 70) — nunca exit 0 ante lo imprevisto
# ---------------------------------------------------------------------------

def test_unexpected_exception_exit_70(monkeypatch, wav):
    def explode(_cfg):
        raise RuntimeError("caos total")

    monkeypatch.setattr(wm, "load_models", explode)
    req = dict(BASE_REQ, input_wav=str(wav))
    code = wm.run_cli(io.StringIO(json.dumps(req)))
    assert code == wm.EXIT_UNEXPECTED


# ---------------------------------------------------------------------------
# Test de integración de CLI como subproceso real (como lo invoca Node)
# ---------------------------------------------------------------------------

def test_subprocess_cli_bad_request_exit_nonzero(tmp_path):
    proc = subprocess.run(
        [sys.executable, str(Path(wm.__file__))],
        input='{"action":' + "malformed",
        capture_output=True, text=True,
    )
    assert proc.returncode != 0
    payload = json.loads(proc.stdout.strip().splitlines()[-1])
    assert payload["ok"] is False
