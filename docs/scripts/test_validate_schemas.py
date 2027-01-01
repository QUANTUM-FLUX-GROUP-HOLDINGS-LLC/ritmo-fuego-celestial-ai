#!/usr/bin/env python3
# test_validate_schemas.py — Tests de contrato de validate_schemas.py
## Ritmo Fuego Celestial AI
#
# Versión: 1.0.0 · Última actualización: 2026-12-31
# Hogar: docs/scripts/test_validate_schemas.py
# Contrato bajo prueba: docs/scripts/validate_schemas.py v1.0.0
# Ejecutar: python3 docs/scripts/test_validate_schemas.py
#           (o: python3 -m unittest discover -s docs/scripts -p "test_*.py")

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parent / "validate_schemas.py"
REPO = pathlib.Path(__file__).resolve().parents[2]


def run_script(root):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True, text=True,
    )


class TestValidateSchemas(unittest.TestCase):
    def test_datos_reales_validan(self):
        r = run_script(REPO)
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        self.assertIn("OK  index.json", r.stdout)

    def test_index_invalido_falla(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            (root / "docs" / "schemas").mkdir(parents=True)
            for name in ("index.schema.json", "health.schema.json"):
                src = REPO / "docs" / "schemas" / name
                (root / "docs" / "schemas" / name).write_text(
                    src.read_text(encoding="utf-8"), encoding="utf-8"
                )
            (root / "index.json").write_text(
                json.dumps({"version": "1.0.0", "micros": []}), encoding="utf-8"
            )
            (root / "micros").mkdir()
            r = run_script(root)
            self.assertEqual(r.returncode, 1)
            self.assertIn("index.json", r.stderr)

    def test_health_invalido_falla(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            (root / "docs" / "schemas").mkdir(parents=True)
            for name in ("index.schema.json", "health.schema.json"):
                src = REPO / "docs" / "schemas" / name
                (root / "docs" / "schemas" / name).write_text(
                    src.read_text(encoding="utf-8"), encoding="utf-8"
                )
            (root / "index.json").write_text(
                json.dumps({
                    "version": "1.0.0",
                    "micros": [{
                        "id": "ritmo-worship",
                        "path": "micros/ritmo-worship/",
                        "health_url": "https://content.ritmofuegocelestialai.com/ritmo-worship/health.json",
                        "status": "active",
                    }],
                }),
                encoding="utf-8",
            )
            (root / "micros" / "ritmo-worship").mkdir(parents=True)
            (root / "micros" / "ritmo-worship" / "health.json").write_text(
                json.dumps({"micro": "ritmo-worship", "status": "invalido"}),
                encoding="utf-8",
            )
            r = run_script(root)
            self.assertEqual(r.returncode, 1)
            self.assertIn("health.json", r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
