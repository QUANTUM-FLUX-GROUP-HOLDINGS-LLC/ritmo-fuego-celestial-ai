#!/usr/bin/env python3
# c2pa.py — Paso C2PA Content Credentials (ADR 0003) — FAIL-OPEN
# Contrato stdin/stdout espejo de watermark.py / derive.py, con la asimetría
# de ADR 0003: C2PA es transparencia, NO gate. La incrustación fallida NO
# bloquea la publicación (el gate sigue siendo el watermark AudioSeal).
#
# STDIN (un único objeto JSON):
#   {
#     "action": "embed",
#     "input_file": "ruta del MP3/MP4 a publicar",
#     "output_file": "ruta de salida con manifiesto incrustado",
#     "asset": {                       # opcional, alimenta el manifiesto
#       "title": "...", "track_id": "...", "album_id": "...",
#       "language": "...", "micro": "..."
#     }
#   }
#
# STDOUT (SIEMPRE exit 0 salvo request inválido):
#   Éxito:
#     {"ok": true, "c2pa_status": "embedded", "c2pa_manifest_id": "..."}
#   Fail-open (publica igual; orquestador dispara alerta + c2pa_status en metadata):
#     {"ok": true, "c2pa_status": "failed", "reason": "...",
#      "alert": {"severity": "warning", "message": "..."}}
#
# Códigos de salida:
#    0 ok — embedded y "failed" (fail-open: "failed" es un resultado legítimo)
#    2 stdin/JSON inválido o campos faltantes (bug del orquestador ⇒ aborta)
#
# NOTA: a diferencia de watermark.py, NO existen exit 1/3/4/5/6: cualquier
# fallo operativo (lib ausente, clave ausente, embed error, error inesperado)
# es fail-open ⇒ exit 0 + c2pa_status "failed" + payload de alerta.
#
# Config: config/c2pa.json (ruta por defecto ../config/c2pa.json respecto a
# este script), override con la variable de entorno C2PA_CONFIG (ADR 0002
# punto 6: config fuera del código). Claves NUNCA en config: solo rutas.
#
# Modo degradado: sin librería c2pa o sin clave/cert de firma, el paso valida
# el request completo, recorre todo el plumbing y termina en "failed" —
# el camino fail-open queda ejercitado de forma determinista (dry-run real).

from __future__ import annotations

import json
import os
import sys
import uuid
from pathlib import Path

EXIT_OK = 0
EXIT_BAD_REQUEST = 2

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_CONFIG = SCRIPT_DIR.parent / "config" / "c2pa.json"

ALLOWED_INPUT_SUFFIXES = {".mp3", ".mp4", ".wav"}


class BadRequest(Exception):
    """Violación del contrato de request: bug del orquestador => exit 2."""


# ---------------------------------------------------------------------------
# Configuración
# ---------------------------------------------------------------------------

def load_config() -> dict:
    path = Path(os.environ.get("C2PA_CONFIG", str(DEFAULT_CONFIG)))
    cfg: dict = {}
    if path.is_file():
        cfg = json.loads(path.read_text(encoding="utf-8"))
    return {
        "signer_entity": str(cfg.get("signer_entity", "Quantum Flux Group Holdings LLC")),
        "signing_key_path": str(cfg.get("signing_key_path", "")),
        "signing_cert_path": str(cfg.get("signing_cert_path", "")),
        "claim_algorithm": str(cfg.get("claim_algorithm", "es256")),
        "provenance_declaration": str(cfg.get("provenance_declaration", "AI-generated")),
    }


def read_request() -> dict:
    raw = sys.stdin.read()
    try:
        req = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise BadRequest(f"stdin no es JSON válido: {exc}") from exc
    if not isinstance(req, dict):
        raise BadRequest("request debe ser un objeto JSON")
    if req.get("action") != "embed":
        raise BadRequest("'action' debe ser 'embed' (única acción definida en ADR 0003)")
    for field in ("input_file", "output_file"):
        value = req.get(field)
        if not isinstance(value, str) or not value.strip():
            raise BadRequest(f"campo requerido ausente o vacío: '{field}'")
        if value == "-":
            raise BadRequest(f"'{field}' no acepta '-': C2PA opera sobre archivos en disco")
    asset = req.get("asset", {})
    if not isinstance(asset, dict):
        raise BadRequest("'asset' debe ser un objeto JSON")
    return req


def emit(payload: dict, exit_code: int) -> int:
    text = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    print(text)
    if exit_code != EXIT_OK:
        print(text, file=sys.stderr)
    return exit_code


def fail_open(reason: str, message: str) -> int:
    return emit({
        "ok": True,
        "c2pa_status": "failed",
        "reason": reason,
        "alert": {"severity": "warning", "message": message},
    }, EXIT_OK)


# ---------------------------------------------------------------------------
# Incrustación (aislada: adaptador único a la librería oficial c2pa-python)
# ---------------------------------------------------------------------------

def build_manifest(cfg: dict, asset: dict) -> dict:
    return {
        "claim_generator": "ritmo-fuego-celestial-ai/1.0",
        "signature": {
            "signer_entity": cfg["signer_entity"],
            "algorithm": cfg["claim_algorithm"],
        },
        "assertions": [
            {
                "label": "std.schema.orgCreativeWork",
                "data": {
                    "creator": cfg["signer_entity"],
                    "title": asset.get("title", ""),
                },
            },
            {
                "label": "training-mining-reservation",
                "data": {
                    "provenance": cfg["provenance_declaration"],
                    "disclosure": "Generado con IA conforme a metadata.json",
                },
            },
        ],
    }


def embed(cfg: dict, input_file: str, output_file: str, asset: dict) -> tuple[str, str]:
    """Intenta incrustar. Devuelve (status, manifest_id) o lanza RuntimeError.

    Aislado a propósito: TODO contacto con la librería c2pa vive aquí, para
    que el resto del paso sea verificable sin dependencias.
    """
    key_path = Path(cfg["signing_key_path"])
    cert_path = Path(cfg["signing_cert_path"])
    if not key_path or not cert_path:
        raise RuntimeError("rutas de clave/cert de firma no configuradas en c2pa.json")
    if not key_path.is_file() or not cert_path.is_file():
        raise RuntimeError("clave o cert de firma ausentes en las rutas configuradas")

    # Guard anti-sombra: al correr este script como proceso, sys.path[0] es
    # pipeline/audio/ y "import c2pa" importaria el PROPIO script (importa
    # limpio por el guard __name__), eclipsando a la libreria oficial para
    # siempre. Se saca el dir del script de sys.path SOLO durante el import.
    script_dir = str(Path(__file__).resolve().parent)
    restore = None
    if script_dir in sys.path:
        restore = (sys.path.index(script_dir), script_dir)
        sys.path.pop(restore[0])
    try:
        import c2pa  # type: ignore[import-not-found]  # binding oficial (Rust)
    except ImportError as exc:
        raise RuntimeError("librería c2pa no instalada en este entorno") from exc
    finally:
        if restore is not None:
            sys.path.insert(*restore)

    manifest = build_manifest(cfg, asset)
    try:
        result = c2pa.embed_manifest(
            input_path=input_file,
            output_path=output_file,
            manifest=manifest,
            signing_key=str(key_path),
            signing_cert=str(cert_path),
        )
    except Exception as exc:  # noqa: BLE001 — fail-open: cualquier error de embed es "failed"
        raise RuntimeError(f"embed C2PA falló: {exc}") from exc

    manifest_id = ""
    if isinstance(result, dict):
        manifest_id = str(result.get("manifest_id", ""))
    if not manifest_id:
        manifest_id = uuid.uuid4().hex
    return "embedded", manifest_id


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    try:
        req = read_request()
    except BadRequest as exc:
        return emit({"ok": False, "error": str(exc), "exit_code": EXIT_BAD_REQUEST}, EXIT_BAD_REQUEST)

    cfg = load_config()
    input_suffix = Path(req["input_file"]).suffix.lower()
    if input_suffix not in ALLOWED_INPUT_SUFFIXES:
        # Fail-open con motivo de contrato: el formato no es soportado hoy.
        return fail_open(
            "unsupported-format",
            f"extensión '{input_suffix}' fuera de {sorted(ALLOWED_INPUT_SUFFIXES)}; "
            "track se publica sin C2PA",
        )
    if not Path(req["input_file"]).is_file():
        # Fail-open: el orquestador debe revisar, pero C2PA no bloquea.
        return fail_open(
            "input-not-found",
            f"input_file inexistente: {req['input_file']}; track se publica sin C2PA",
        )

    try:
        status, manifest_id = embed(cfg, req["input_file"], req["output_file"], req.get("asset", {}))
    except RuntimeError as exc:
        return fail_open(str(exc)[:200], f"C2PA fail-open activo: {exc}")
    except Exception as exc:  # noqa: BLE001 — incluso lo inesperado es fail-open (ADR 0003 §2.2)
        return fail_open("unexpected-embed-error", f"error inesperado en embed: {exc}")

    return emit({
        "ok": True,
        "c2pa_status": status,
        "c2pa_manifest_id": manifest_id,
        "signer_entity": cfg["signer_entity"],
        "provenance": cfg["provenance_declaration"],
    }, EXIT_OK)


if __name__ == "__main__":
    sys.exit(main())
