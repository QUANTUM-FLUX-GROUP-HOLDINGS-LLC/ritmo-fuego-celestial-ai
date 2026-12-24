# scripts/sync-continuity.py
#!/usr/bin/env python3
"""Sincroniza CONTINUITY.md (cabecera + mini-prompt + versión corta) con los HEADs reales.

Uso: python3 scripts/sync-continuity.py [--check]

--check: solo verifica, no escribe; exit 1 si hay desfase.

Nota: el mini-prompt se sincroniza solo con el hash (sin paréntesis descriptivo).
El paréntesis (PR #NN: ...) se elimina deliberadamente para evitar que quede
desactualizado cuando el HEAD avanza. El hash es la fuente de verdad.
"""
import re
import subprocess
import sys
from pathlib import Path

CONTINUITY = Path("docs/handoffs/CONTINUITY.md")
PUBLIC_REPO = Path.home() / "projects-repo" / "ritmo-fuego-celestial-ai"
PIPELINE_REPO = Path.home() / "projects-repo" / "ritmo-fuego-celestial-ai-pipeline"


def head(repo: Path) -> str:
    out = subprocess.check_output(
        ["git", "-C", str(repo), "log", "-1", "--oneline", "origin/main"],
        text=True,
    ).strip()
    return out.split()[0]


def replace_block(s: str, pattern: str, replacement: str, name: str) -> str:
    new, n = re.subn(pattern, replacement, s, count=1, flags=re.MULTILINE)
    if n != 1:
        sys.exit(f"ERROR: no encontré bloque '{name}' (n={n})")
    return new


def main() -> int:
    check = "--check" in sys.argv
    pub = head(PUBLIC_REPO)
    pipe = head(PIPELINE_REPO)
    s = CONTINUITY.read_text(encoding="utf-8")

    # 1) Cabecera
    s = replace_block(
        s,
        r"^\*\*Repo público:\*\* ritmo-fuego-celestial-ai — HEAD origin/main = [0-9a-f]+$",
        f"**Repo público:** ritmo-fuego-celestial-ai — HEAD origin/main = {pub}",
        "cabecera público",
    )
    s = replace_block(
        s,
        r"^\*\*Repo pipeline:\*\* ritmo-fuego-celestial-ai-pipeline — HEAD origin/main = [0-9a-f]+$",
        f"**Repo pipeline:** ritmo-fuego-celestial-ai-pipeline — HEAD origin/main = {pipe}",
        "cabecera pipeline",
    )

    # 2) Mini-prompt (dos líneas)
    s = replace_block(
        s,
        r"^- Repo público: HEAD = origin/main = [0-9a-f]+ \(PR #\d+: .+\)$",
        f"- Repo público: HEAD = origin/main = {pub}",
        "mini-prompt público",
    )
    s = replace_block(
        s,
        r"^- Repo pipeline: HEAD = origin/main = [0-9a-f]+ \(.+\)$",
        f"- Repo pipeline: HEAD = origin/main = {pipe}",
        "mini-prompt pipeline",
    )

    # 3) Versión corta
    s = replace_block(
        s,
        r"^Continúo desde ritmo-fuego-celestial-ai \(repo público: [0-9a-f]+; pipeline: [0-9a-f]+\)\.$",
        f"Continúo desde ritmo-fuego-celestial-ai (repo público: {pub}; pipeline: {pipe}).",
        "versión corta",
    )

    if check:
        if s != CONTINUITY.read_text(encoding="utf-8"):
            print(f"DESFASE: {CONTINUITY} necesita sync (pub={pub}, pipe={pipe})")
            return 1
        print(f"OK: {CONTINUITY} sincronizado (pub={pub}, pipe={pipe})")
        return 0

    CONTINUITY.write_text(s, encoding="utf-8")
    print(f"OK: {CONTINUITY} sincronizado (pub={pub}, pipe={pipe})")
    return 0


if __name__ == "__main__":
    sys.exit(main())