#!/usr/bin/env python3
"""
validate-i18n-parity.py — Valida que todos los idiomas de un grupo i18n
tengan exactamente las mismas claves que el idioma canónico (es.json).

Grupos validados:
  - i18n/*.json                  (shell)
  - shared/i18n-global/*.json    (global)
  - micros/*/i18n/*.json         (cada micro)

Salida: 0 si todo OK, 1 si hay desbalance.
Uso: python3 shared/tooling/scripts/validate-i18n-parity.py [--allow-missing LANG,...]
"""
import json, glob, os, sys, argparse

def keys_set(d, prefix=""):
    s = set()
    for k, v in d.items():
        if k.startswith("_"):
            continue
        if isinstance(v, dict):
            s |= keys_set(v, prefix + k + ".")
        else:
            s.add(prefix + k)
    return s

def check_group(name, files, allow_missing):
    if len(files) < 2:
        return 0
    # El canónico es es.json si existe; si no, el primero
    canonical = None
    for f in files:
        if os.path.basename(f) == "es.json":
            canonical = f
            break
    if canonical is None:
        canonical = files[0]
    canon_keys = keys_set(json.load(open(canonical, encoding="utf-8")))
    errors = 0
    for f in files:
        if f == canonical:
            continue
        lang = os.path.splitext(os.path.basename(f))[0]
        if lang in allow_missing:
            continue
        ks = keys_set(json.load(open(f, encoding="utf-8")))
        missing = canon_keys - ks
        extra = ks - canon_keys
        if missing or extra:
            errors += 1
            print(f"❌ {name} / {lang}: desbalance vs {os.path.basename(canonical)}")
            if missing:
                print(f"   FALTA: {sorted(missing)}")
            if extra:
                print(f"   EXTRA: {sorted(extra)}")
    if errors == 0:
        print(f"✅ {name}: paridad OK ({len(canon_keys)} claves)")
    return errors

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--allow-missing", default="",
                    help="Idiomas exentos de paridad (lista separada por comas)")
    args = ap.parse_args()
    allow = set(x.strip() for x in args.allow_missing.split(",") if x.strip())

    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    os.chdir(root)

    total = 0
    total += check_group("shell", sorted(glob.glob("i18n/*.json")), allow)
    total += check_group("global", sorted(glob.glob("shared/i18n-global/*.json")), allow)
    for micro_dir in sorted(glob.glob("micros/*/i18n")):
        micro = os.path.basename(os.path.dirname(micro_dir))
        total += check_group(f"micro:{micro}", sorted(glob.glob(f"{micro_dir}/*.json")), allow)

    if total:
        print(f"\n❌ {total} grupo(s) con desbalance de claves i18n")
        sys.exit(1)
    print("\n✅ Todos los grupos i18n tienen paridad de claves")
    sys.exit(0)

if __name__ == "__main__":
    main()
