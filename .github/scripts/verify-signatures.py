#!/usr/bin/env python3
"""Verifica doble firma doctrinal + lingüística y status approved en un JSON i18n.

Uso:
    python3 .github/scripts/verify-signatures.py --file <path.json> --lang <es|en|pt|zh|hi>

Exit:
    0 = firma válida (status approved + doctrinal_review + linguistic_review válidos)
    1 = firma inválida (con mensaje claro en stderr)
"""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone

VALID_LANGS = {"es", "en", "pt", "zh", "hi"}
DOCTRINAL_PREFIX = "rfc-ai-doctrinal-"
LINGUISTIC_PREFIX = "rfc-ai-linguist-"


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def ok(msg: str) -> None:
    print(f"OK: {msg}")
    sys.exit(0)


def parse_iso(s: str) -> datetime:
    """Parsea ISO-8601. Acepta sufijo Z como UTC."""
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def check_review_field(meta: dict, field: str, prefix: str, lang: str) -> None:
    if field not in meta:
        fail(f"falta _meta.{field}")
    review = meta[field]
    if not isinstance(review, dict):
        fail(f"_meta.{field} debe ser un objeto con reviewer y signed_at")
    reviewer = review.get("reviewer")
    if not isinstance(reviewer, str) or not reviewer.strip():
        fail(f"_meta.{field}.reviewer debe ser string no vacío")
    if not reviewer.startswith(prefix):
        fail(f"_meta.{field}.reviewer debe empezar por '{prefix}' (recibido: '{reviewer}')")
    expected_suffix = f"-{lang}"
    if not reviewer.endswith(expected_suffix):
        fail(f"_meta.{field}.reviewer debe terminar en '{expected_suffix}' (recibido: '{reviewer}')")
    signed_at = review.get("signed_at")
    if not isinstance(signed_at, str) or not signed_at.strip():
        fail(f"_meta.{field}.signed_at debe ser string ISO-8601 no vacío")
    try:
        parse_iso(signed_at)
    except ValueError as e:
        fail(f"_meta.{field}.signed_at no es ISO-8601 válido: {e}")



def check_signed_after_last_commit(file_path: str, signed_at_str: str) -> None:
    """Regla 6 fase 2: signed_at debe ser posterior a la última modificación del archivo vía git log."""
    EXEMPT_PATHS = {
        "docs/handoffs/i18n-signature-example.json",
        "i18n-staging/_example-signed.json",
    }
    # Normalizar: quitar prefijo de checkout (master/, child/, public/) para el check de exención
    rel_path = file_path
    repo_dir = "."
    for prefix in ("master/", "child/", "public/"):
        if rel_path.startswith(prefix):
            rel_path = rel_path[len(prefix):]
            repo_dir = prefix.rstrip("/")
            break
    if rel_path in EXEMPT_PATHS:
        return  # archivos de ejemplo: exentos (lista blanca exacta)
    try:
        result = subprocess.run(
            ["git", "-C", repo_dir, "log", "-1", "--format=%at", "--", rel_path],
            capture_output=True, text=True, check=True
        )
        last_commit_ts = result.stdout.strip()
        if not last_commit_ts:
            return
        last_commit_dt = datetime.fromtimestamp(int(last_commit_ts), tz=timezone.utc)
    except (subprocess.CalledProcessError, ValueError):
        return

    signed_dt = parse_iso(signed_at_str)
    if signed_dt < last_commit_dt:
        fail(
            f"signed_at ({signed_at_str}) es anterior a la última modificación del archivo "
            f"({last_commit_dt.isoformat()}). El archivo fue modificado después de la firma."
        )

def main() -> None:
    parser = argparse.ArgumentParser(description="Verifica doble firma en JSON i18n")
    parser.add_argument("--file", required=True, help="ruta del JSON a verificar")
    parser.add_argument("--lang", required=True, help="idioma esperado (es, en, pt, zh, hi)")
    args = parser.parse_args()

    if args.lang not in VALID_LANGS:
        fail(f"idioma no válido: '{args.lang}'. Válidos: {sorted(VALID_LANGS)}")

    try:
        with open(args.file, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        fail(f"archivo no encontrado: {args.file}")
    except json.JSONDecodeError as e:
        fail(f"JSON inválido en {args.file}: {e}")

    if not isinstance(data, dict):
        fail("el JSON raíz debe ser un objeto")

    meta = data.get("_meta")
    if not isinstance(meta, dict):
        fail("falta _meta (objeto)")

    status = meta.get("status")
    if status != "approved":
        fail(f"_meta.status debe ser 'approved' (recibido: {status!r})")

    check_review_field(meta, "doctrinal_review", DOCTRINAL_PREFIX, args.lang)
    check_review_field(meta, "linguistic_review", LINGUISTIC_PREFIX, args.lang)
    check_signed_after_last_commit(args.file, meta["doctrinal_review"]["signed_at"])
    check_signed_after_last_commit(args.file, meta["linguistic_review"]["signed_at"])

    ok(f"{args.file} (lang={args.lang}) firma válida — status approved + doble firma OK")


if __name__ == "__main__":
    main()
