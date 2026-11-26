# test_c2pa.py — Tests del contrato stdin/stdout de c2pa.py (ADR 0003)
# Corren SIN librería c2pa y SIN claves: c2pa.py es fail-open, así que el
# camino "failed" es determinista y 100% testeable en stdlib pura.
# Lo que se testea aquí: validación de request (exit 2 = bug orquestador),
# fail-open (exit 0 con c2pa_status "failed" + payload de alerta) en todas
# sus variantes, y el camino "embedded" simulado con módulo c2pa falso.
# La incrustación real con la lib oficial + par de claves es el checklist §4
# del ADR 0003 (trabajo del mantenedor con evidencia, no test de contrato).

import io
import json
import subprocess
import sys
from pathlib import Path

import pytest

import c2pa as cp

SCRIPT = Path(__file__).resolve().parent.parent / "audio" / "c2pa.py"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def run_cli(request_obj, tmp_path, config: dict | None = None):
    """Corre c2pa.py como subproceso real. Devuelve (exit_code, parsed_stdout)."""
    env = {"PATH": "/usr/bin:/bin", "HOME": str(tmp_path)}
    if config is not None:
        cfg_path = tmp_path / "c2pa-test.json"
        cfg_path.write_text(json.dumps(config), encoding="utf-8")
        env["C2PA_CONFIG"] = str(cfg_path)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=json.dumps(request_obj).encode("utf-8"),
        capture_output=True,
        env=env,
        timeout=30,
    )
    out = json.loads(proc.stdout.decode("utf-8"))
    return proc.returncode, out


def make_config(tmp_path) -> dict:
    """Config con rutas que EXISTEN (par de prueba) para llegar hasta el import."""
    key = tmp_path / "key.pem"
    cert = tmp_path / "cert.pem"
    key.write_text("FAKE-KEY", encoding="utf-8")
    cert.write_text("FAKE-CERT", encoding="utf-8")
    return {
        "signer_entity": "Test Entity LLC",
        "signing_key_path": str(key),
        "signing_cert_path": str(cert),
        "claim_algorithm": "es256",
        "provenance_declaration": "AI-generated",
    }


BASE_REQ = {
    "action": "embed",
    "input_file": "in.mp3",
    "output_file": "out.mp3",
}


# ---------------------------------------------------------------------------
# Request inválido => exit 2 (bug del orquestador; único camino fail-closed)
# ---------------------------------------------------------------------------

def test_stdin_no_json():
    proc = subprocess.run([sys.executable, str(SCRIPT)], input=b"not-json{",
                          capture_output=True, timeout=30)
    assert proc.returncode == 2
    out = json.loads(proc.stdout.decode("utf-8"))
    assert out["ok"] is False and "exit_code" in out


@pytest.mark.parametrize("mutate,label", [
    (lambda r: r.pop("action"), "action-ausente"),
    (lambda r: r.update({"action": "verify"}), "action-desconocida"),
    (lambda r: r.pop("input_file"), "input_file-ausente"),
    (lambda r: r.update({"input_file": ""}), "input_file-vacio"),
    (lambda r: r.pop("output_file"), "output_file-ausente"),
    (lambda r: r.update({"input_file": "-"}), "stdin-rechazado"),
    (lambda r: r.update({"asset": "no-soy-objeto"}), "asset-no-objeto"),
])
def test_request_invalido_exit_2(mutate, label, tmp_path):
    req = dict(BASE_REQ)
    mutate(req)
    code, out = run_cli(req, tmp_path)
    assert code == 2, f"caso {label}: esperaba exit 2"
    assert out["ok"] is False


# ---------------------------------------------------------------------------
# Fail-open: TODO lo operativo es exit 0 + c2pa_status "failed" + alerta
# ---------------------------------------------------------------------------

def test_fail_open_claves_no_configuradas(tmp_path):
    code, out = run_cli(dict(BASE_REQ), tmp_path)  # config default: rutas ""
    assert code == 0
    assert out["ok"] is True                      # "failed" es resultado legítimo
    assert out["c2pa_status"] == "failed"
    assert out["alert"]["severity"] == "warning"
    assert "reason" in out


def test_fail_open_input_inexistente(tmp_path):
    code, out = run_cli(dict(BASE_REQ, input_file="no-existe.mp3"), tmp_path)
    assert code == 0
    assert out["c2pa_status"] == "failed"
    assert out["reason"] == "input-not-found"


def test_fail_open_formato_no_soportado(tmp_path):
    code, out = run_cli(dict(BASE_REQ, input_file="track.flac"), tmp_path)
    assert code == 0
    assert out["c2pa_status"] == "failed"
    assert out["reason"] == "unsupported-format"


def test_fail_open_lib_ausente_llega_tras_validar(tmp_path):
    """Con claves apuntando a archivos que existen y sin lib c2pa: el paso
    recorre TODO el plumbing (formato ok, archivo ok) y falla-open en el
    import — el punto exacto que la lib real reemplazará."""
    cfg = make_config(tmp_path)
    inp = tmp_path / "in.mp3"; inp.write_bytes(b"MP3")
    code, out = run_cli(dict(BASE_REQ, input_file=str(inp)), tmp_path, config=cfg)
    assert code == 0
    assert out["c2pa_status"] == "failed"
    assert "librería" in out["reason"]
    assert out["ok"] is True


def test_fail_open_claves_archivos_ausentes(tmp_path):
    """Rutas configuradas pero archivos que no existen: fail-open con motivo."""
    cfg = make_config(tmp_path)
    inp = tmp_path / "in.mp3"; inp.write_bytes(b"MP3")
    Path(cfg["signing_key_path"]).unlink()
    code, out = run_cli(dict(BASE_REQ, input_file=str(inp)), tmp_path, config=cfg)
    assert code == 0
    assert out["c2pa_status"] == "failed"
    assert "ausentes" in out["reason"]


def test_override_config_por_env(tmp_path):
    """ADR 0002 punto 6: config fuera del código, override por C2PA_CONFIG."""
    cfg = make_config(tmp_path)
    cfg["signer_entity"] = "Otra Entidad S.A."
    # embedded simulado no aplica por subproceso (sin lib); verificamos que
    # el config override se carga: el fail-open de lib incluye la entidad
    # solo en éxito, así que probamos el override indirectamente in-process:
    req = dict(BASE_REQ)
    cfg_path = tmp_path / "c2pa-over.json"
    cfg_path.write_text(json.dumps(cfg), encoding="utf-8")
    monkey = pytest.MonkeyPatch()
    monkey.setenv("C2PA_CONFIG", str(cfg_path))
    monkey.setattr("sys.stdin", io.StringIO(json.dumps(req)))
    try:
        assert cp.load_config()["signer_entity"] == "Otra Entidad S.A."
    finally:
        monkey.undo()


# ---------------------------------------------------------------------------
# Camino embedded simulado (módulo c2pa falso, in-process)
# ---------------------------------------------------------------------------

class FakeC2pa:
    """Stub del binding oficial: registra la llamada y escribe el output."""

    last_call = None

    @staticmethod
    def embed_manifest(input_path, output_path, manifest, signing_key, signing_cert):
        FakeC2pa.last_call = {
            "input": input_path, "output": output_path,
            "manifest": manifest, "key": signing_key, "cert": signing_cert,
        }
        Path(output_path).write_bytes(b"MP3-WITH-MANIFEST")
        return {"manifest_id": "fake-manifest-123"}


@pytest.fixture
def fake_c2pa(monkeypatch):
    FakeC2pa.last_call = None
    monkeypatch.setitem(sys.modules, "c2pa", FakeC2pa)
    return FakeC2pa


def run_main_inprocess(request_obj, tmp_path, config, capsys):
    cfg_path = tmp_path / "c2pa-in.json"
    cfg_path.write_text(json.dumps(config), encoding="utf-8")
    import os
    old = os.environ.get("C2PA_CONFIG")
    os.environ["C2PA_CONFIG"] = str(cfg_path)
    sys.stdin = io.StringIO(json.dumps(request_obj))
    try:
        code = cp.main()
    finally:
        sys.stdin = sys.__stdin__
        if old is None:
            os.environ.pop("C2PA_CONFIG", None)
        else:
            os.environ["C2PA_CONFIG"] = old
    return code, json.loads(capsys.readouterr().out)


def test_embedded_completo(fake_c2pa, tmp_path, capsys):
    inp = tmp_path / "in.mp3"; inp.write_bytes(b"MP3")
    outp = tmp_path / "out.mp3"
    cfg = make_config(tmp_path)
    req = dict(BASE_REQ, input_file=str(inp), output_file=str(outp),
               asset={"title": "Track 01", "micro": "preaching"})
    code, out = run_main_inprocess(req, tmp_path, cfg, capsys)
    assert code == 0
    assert out["c2pa_status"] == "embedded"
    assert out["c2pa_manifest_id"] == "fake-manifest-123"
    assert outp.read_bytes() == b"MP3-WITH-MANIFEST"      # output real escrito
    call = fake_c2pa.last_call
    assert call["manifest"]["signature"]["signer_entity"] == "Test Entity LLC"
    assert call["manifest"]["assertions"][1]["data"]["provenance"] == "AI-generated"
    assert call["key"].endswith("key.pem") and call["cert"].endswith("cert.pem")


def test_embedded_sin_manifest_id_genera_uuid(fake_c2pa, tmp_path, capsys):
    """Binding real puede devolver None/otro tipo: fallback uuid determinista."""
    class NoId:
        @staticmethod
        def embed_manifest(**kw):
            Path(kw["output_path"]).write_bytes(b"x")
            return None
    monkey = pytest.MonkeyPatch()
    monkey.setitem(sys.modules, "c2pa", NoId)
    inp = tmp_path / "in.mp3"; inp.write_bytes(b"MP3")
    try:
        code, out = run_main_inprocess(
            dict(BASE_REQ, input_file=str(inp), output_file=str(tmp_path / "o.mp3")),
            tmp_path, make_config(tmp_path), capsys)
    finally:
        monkey.undo()
    assert code == 0
    assert out["c2pa_status"] == "embedded"
    assert len(out["c2pa_manifest_id"]) == 32             # uuid4().hex


def test_embedded_lib_lanza_error_es_fail_open(tmp_path, capsys):
    """Si el binding real lanza a mitad del embed: fail-open, nunca crash."""
    class Exploding:
        @staticmethod
        def embed_manifest(**kw):
            raise ValueError("rust panic simulado")
    monkey = pytest.MonkeyPatch()
    monkey.setitem(sys.modules, "c2pa", Exploding)
    inp = tmp_path / "in.mp3"; inp.write_bytes(b"MP3")
    try:
        code, out = run_main_inprocess(
            dict(BASE_REQ, input_file=str(inp), output_file=str(tmp_path / "o.mp3")),
            tmp_path, make_config(tmp_path), capsys)
    finally:
        monkey.undo()
    assert code == 0
    assert out["c2pa_status"] == "failed"
    assert "embed C2PA falló" in out["reason"]
    assert out["alert"]["severity"] == "warning"
