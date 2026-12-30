#!/usr/bin/env python3
"""i18n-parity-diff.py — Diff de claves i18n entre es y hi/pt/zh.

Uso:
    python3 scripts/i18n-parity-diff.py
    python3 scripts/i18n-parity-diff.py --json out.json
    python3 scripts/i18n-parity-diff.py --micros meditation,preaching

No traduce. Solo reporta:
  - claves en es que faltan en hi/pt/zh (a traducir)
  - claves en hi/pt/zh que no estan en es (sobran, del molde worship)
"""
import json
import sys
from pathlib import Path

MICROS_DEFAULT = ["meditation", "preaching", "study"]
LANGS = ["hi", "pt", "zh"]
BASE = Path("micros")


def flatten(obj, prefix=""):
    """Aplana un dict anidado a claves con puntos."""
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else k
            if isinstance(v, dict):
                out.update(flatten(v, key))
            else:
                out[key] = v
    return out


def load_keys(path):
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as f:
        return flatten(json.load(f))


def diff_micro(micro):
    es_path = BASE / f"ritmo-{micro}" / "i18n" / "es.json"
    es_keys = load_keys(es_path)
    if es_keys is None:
        return {"error": f"no existe {es_path}"}

    result = {"micro": micro, "es_keys": len(es_keys), "langs": {}}
    for lang in LANGS:
        lang_path = BASE / f"ritmo-{micro}" / "i18n" / f"{lang}.json"
        lang_keys = load_keys(lang_path)
        if lang_keys is None:
            result["langs"][lang] = {"error": f"no existe {lang_path}"}
            continue
        missing = sorted(set(es_keys) - set(lang_keys))
        extra = sorted(set(lang_keys) - set(es_keys))
        result["langs"][lang] = {
            "total": len(lang_keys),
            "missing": missing,
            "extra": extra,
        }
    return result


def main():
    args = sys.argv[1:]
    micros = MICROS_DEFAULT
    json_out = None
    i = 0
    while i < len(args):
        if args[i] == "--micros" and i + 1 < len(args):
            micros = [m.strip() for m in args[i + 1].split(",")]
            i += 2
        elif args[i] == "--json" and i + 1 < len(args):
            json_out = args[i + 1]
            i += 2
        else:
            print(f"arg desconocido: {args[i]}", file=sys.stderr)
            sys.exit(2)

    results = [diff_micro(m) for m in micros]

    # Salida legible
    for r in results:
        if "error" in r:
            print(f"\n=== {r['micro']} === ERROR: {r['error']}")
            continue
        print(f"\n=== {r['micro']} === (es: {r['es_keys']} claves)")
        for lang, d in r["langs"].items():
            if "error" in d:
                print(f"  {lang}: ERROR: {d['error']}")
                continue
            print(f"  {lang}: {d['total']} claves | faltan {len(d['missing'])} | sobran {len(d['extra'])}")
            if d["missing"]:
                print(f"    faltan (a traducir): {', '.join(d['missing'][:10])}"
                      + (" ..." if len(d["missing"]) > 10 else ""))
            if d["extra"]:
                print(f"    sobran (borrar): {', '.join(d['extra'][:10])}"
                      + (" ..." if len(d["extra"]) > 10 else ""))

    if json_out:
        with open(json_out, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"\nJSON escrito en {json_out}")


if __name__ == "__main__":
    main()
