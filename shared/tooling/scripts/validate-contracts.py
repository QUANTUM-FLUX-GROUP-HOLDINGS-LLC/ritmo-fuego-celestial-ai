#!/usr/bin/env python3
"""validate-contracts.py — valida los JSON vivos contra los contratos (ROADMAP F3.5).

Serie S108. Cierra el TODO(F1/F3) «ajv against schemas» del ci-global: aqui se
valida, sin red, con jsonschema (pypi). Exit != 0 si algun archivo real no
cumple su schema.

Que se valida:
  - index.json            contra shared/contracts/index.schema.json
  - config.json (shell)   contra shared/contracts/config.schema.json   (si trae 'micro')
  - micros/*/config.json  contra shared/contracts/config.schema.json
  - micros/*/health.json  contra shared/contracts/health.schema.json   (cuando exista)
  - shared/contracts/*.json y schemas: sintaxis JSON (ya la cubre el ci)
"""
import glob
import json
import sys
from pathlib import Path

try:
    import jsonschema
    from jsonschema import Draft7Validator
except ImportError:  # pragma: no cover
    print('validate-contracts: FALTA jsonschema (pip install jsonschema)')
    sys.exit(2)

ROOT = Path(__file__).resolve().parents[3]


def load(p):
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def check(label, doc, schema_path):
    schema = load(ROOT / schema_path)
    v = Draft7Validator(schema)
    errs = sorted(v.iter_errors(doc), key=lambda e: list(e.absolute_path))
    if errs:
        for e in errs:
            path = '/'.join(str(x) for x in e.absolute_path) or '(raíz)'
            print('FAIL %s → %s: %s' % (label, path, e.message))
        return 1
    print('OK   %s' % label)
    return 0


def main():
    fails = 0
    targets = []
    idx = ROOT / 'index.json'
    if idx.exists():
        targets.append(('index.json', load(idx), 'shared/contracts/index.schema.json'))
    for cfg in sorted(glob.glob(str(ROOT / 'micros' / '*' / 'config.json'))):
        rel = str(Path(cfg).relative_to(ROOT))
        targets.append((rel, load(cfg), 'shared/contracts/config.schema.json'))
    shell_cfg = ROOT / 'config.json'
    if shell_cfg.exists():
        doc = load(shell_cfg)
        if 'micro' in doc:
            targets.append(('config.json', doc, 'shared/contracts/config.schema.json'))
    for h in sorted(glob.glob(str(ROOT / 'micros' / '*' / 'health.json'))):
        rel = str(Path(h).relative_to(ROOT))
        targets.append((rel, load(h), 'shared/contracts/health.schema.json'))

    for label, doc, schema in targets:
        try:
            fails += check(label, doc, schema)
        except jsonschema.exceptions.SchemaError as e:  # schema roto = fallo duro
            print('FAIL schema roto para %s: %s' % (label, e.message))
            fails += 1
    print('validate-contracts: %s (%d archivos)' % ('OK' if fails == 0 else 'FAIL', len(targets)))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
