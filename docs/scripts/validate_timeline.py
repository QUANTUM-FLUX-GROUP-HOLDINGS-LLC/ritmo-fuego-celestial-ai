#!/usr/bin/env python3
# validate_timeline.py — Validador binario de contigüidad de timelines
## Ritmo Fuego Celestial AI
#
# Versión: 1.0.0 · Última actualización: 2026-12-06
# Hogar: docs/scripts/validate_timeline.py
# Origen: verificación ad hoc de la Serie B03 (Tanda 3, commit 956c15a) y de la
#         Serie B04 Tanda 2b; este script la convierte en estándar del repo.
# Uso:    python3 docs/scripts/validate_timeline.py <archivo.md>
# Salida: "OK: contiguo 0-><fin>, <N> secciones, eventos y capítulos coinciden" (exit 0)
#         o lista de discrepancias (exit 1 — veredicto binario, no ojo cansado).
# Alcance v1.0.0: archivos EXAMPLE-* con tabla de duración (§4) + timeline JSON
#         (§3) conforme a PROMPT-STUDY-MASTER §1 SALIDA B. Candidato a ascenso
#         al pipeline (workflow CI) con su propio handoff en la Serie A.

import argparse
import re
import sys


def fail(errors):
    for e in errors:
        print("FAIL: %s" % e)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description="Validación binaria de contigüidad de timeline (0->duración, sin huecos ni solapes).")
    ap.add_argument("file", help="Archivo .md del ejemplo (tabla de duración + timeline JSON)")
    args = ap.parse_args()

    try:
        s = open(args.file, encoding="utf-8").read()
    except OSError as e:
        fail(["no puedo abrir %s: %s" % (args.file, e)])

    errors = []

    # ── 1. Tabla de duración: filas | Sección | inicio | fin | duración | ──
    rows = [(int(a), int(b)) for a, b in re.findall(
        r"^\|[^|]+\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*\d+\s*\|$", s, re.M)]

    if not rows:
        errors.append("tabla de duración no encontrada (¿§4 ausente o formato cambiado?)")
        fail(errors)

    if rows[0][0] != 0:
        errors.append("la tabla no arranca en 0 (arranca en %d)" % rows[0][0])

    for i in range(len(rows) - 1):
        fin, ini = rows[i][1], rows[i + 1][0]
        if fin != ini:
            if fin < ini:
                errors.append("hueco entre secciones %d-%d: termina en %d, la siguiente empieza en %d" % (i + 1, i + 2, fin, ini))
            else:
                errors.append("solape entre secciones %d-%d: termina en %d, la siguiente empieza en %d" % (i + 1, i + 2, fin, ini))

    total = rows[-1][1]

    # ── 2. duration_sec del JSON: el cierre de la tabla debe coincidir ──
    m = re.search(r'"duration_sec":\s*(\d+)', s)
    if not m:
        errors.append('"duration_sec" no encontrado en el timeline JSON')
        fail(errors)
    duration = int(m.group(1))
    if total != duration:
        errors.append("la tabla cierra en %d pero duration_sec es %d" % (total, duration))

    # ── 3. Eventos: sus timestamps deben ser exactamente los inicios de la tabla ──
    ev = re.search(r'"events":\s*\[(.*?)\]', s, re.S)
    if not ev:
        errors.append('bloque "events" no encontrado en el timeline JSON')
        fail(errors)
    ev_ts = [int(x) for x in re.findall(r'"timestamp":\s*(\d+)', ev.group(1))]
    if ev_ts != [r[0] for r in rows]:
        errors.append("timestamps de events %s != inicios de la tabla %s" % (ev_ts, [r[0] for r in rows]))

    # ── 4. Capítulos: subconjunto inicial de los eventos, sin huérfanos ──
    ch = re.search(r'"chapters":\s*\[(.*?)\]', s, re.S)
    if not ch:
        errors.append('bloque "chapters" no encontrado en el timeline JSON')
        fail(errors)
    ch_ts = [int(x) for x in re.findall(r'"timestamp":\s*(\d+)', ch.group(1))]
    if ch_ts != ev_ts[:len(ch_ts)]:
        errors.append("capítulos %s no son prefijo de los eventos %s" % (ch_ts, ev_ts))

    if errors:
        fail(errors)

    print("OK: contiguo 0->%d, %d secciones, eventos y capítulos coinciden" % (total, len(rows)))


if __name__ == "__main__":
    main()
