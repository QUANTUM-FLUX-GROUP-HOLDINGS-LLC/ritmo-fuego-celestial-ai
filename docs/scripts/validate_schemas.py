#!/usr/bin/env python3
# validate_schemas.py — Valida index.json y micros/*/health.json contra docs/schemas/*.schema.json
## Ritmo Fuego Celestial AI
#
# Versión: 1.0.0 · Última actualización: 2026-12-31
# Hogar: docs/scripts/validate_schemas.py
# Contrato: docs/schemas/index.schema.json + docs/schemas/health.schema.json
# Uso:    python3 docs/scripts/validate_schemas.py
#         python3 docs/scripts/validate_schemas.py --root .
# Exit:   0 si todo válido; 1 si algún archivo falla.

import argparse
import json
import pathlib
import sys

from jsonschema import Draft202012Validator


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate_one(data_path, schema_path):
    data = load_json(data_path)
    schema = load_json(schema_path)
    validator = Draft202012Validator(schema)
    return sorted(validator.iter_errors(data), key=lambda e: list(e.path))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="Raíz del repo público")
    args = ap.parse_args(argv)
    root = pathlib.Path(args.root).resolve()

    schemas = root / "docs" / "schemas"
    index_schema = schemas / "index.schema.json"
    health_schema = schemas / "health.schema.json"

    failures = []

    index_json = root / "index.json"
    if not index_json.exists():
        failures.append(f"FALTA {index_json}")
    else:
        errs = validate_one(index_json, index_schema)
        if errs:
            for e in errs:
                failures.append(f"index.json: {e.message} (path: {list(e.path)})")
        else:
            print("OK  index.json")

    for h in sorted((root / "micros").glob("*/health.json")):
        errs = validate_one(h, health_schema)
        if errs:
            for e in errs:
                failures.append(f"{h.relative_to(root)}: {e.message} (path: {list(e.path)})")
        else:
            print(f"OK  {h.relative_to(root)}")

    if failures:
        print("\nFALLOS:", file=sys.stderr)
        for f in failures:
            print(f"  - {f}", file=sys.stderr)
        return 1
    print("\nTodos los JSON validan contra sus esquemas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
