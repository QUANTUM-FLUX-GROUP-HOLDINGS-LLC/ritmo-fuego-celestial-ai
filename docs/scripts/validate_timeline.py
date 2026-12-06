#!/usr/bin/env python3
# validate_timeline.py — Validador binario de contigüidad de timelines
## Ritmo Fuego Celestial AI
#
# Versión: 1.1.0 · Última actualización: 2026-12-06
# Hogar: docs/scripts/validate_timeline.py
# Origen: verificación ad hoc de la Serie B03 (Tanda 3, commit 956c15a) y de la
#         Serie B04 Tanda 2b; este script la convierte en estándar del repo.
# Uso:    python3 docs/scripts/validate_timeline.py <archivo.md>
#         python3 docs/scripts/validate_timeline.py <archivo.md> --mode meditation
# Salida: modo study (default): "OK: contiguo 0-><fin>, <N> secciones, eventos y capítulos coinciden" (exit 0)
#         modo meditation: "OK: meditation contiguo 0:00->MM:SS (<N> eventos, <M> capítulos)" (exit 0)
#         o lista de discrepancias (exit 1 — veredicto binario, no ojo cansado).
# Alcance v1.1.0: archivos EXAMPLE-* con tabla de duración (§4) + timeline JSON
#         (§3) conforme a PROMPT-STUDY-MASTER §1 SALIDA B (modo study);
#         dialecto meditation de los EXAMPLE-MEDITATION-* (modo meditation):
#         reloj MM:SS, eventos con duration_sec propio, terminador `end`,
#         silence_ratio contra timeline.schema.json (silencio >= 50% del TIEMPO,
#         no del conteo de eventos). Especificación contractual y censo 9/9 en
#         docs/scripts/VALIDATOR-V1.1-MEDITATION-EVIDENCE.md (commits 9539876,
#         86f9f82). FUERA de alcance v1.1.0: worship y preaching (rehusados).
# Candidato a ascenso al pipeline (workflow CI) con su propio handoff en la Serie A.

import argparse
import re
import sys


def fail(errors):
    for e in errors:
        print("FAIL: %s" % e)
    sys.exit(1)


def parse_clock(ts):
    """'MM:SS' o 'M:SS' -> segundos. Rechaza horas (corpus 9/9 sin horas)."""
    m = re.fullmatch(r"(\d+):([0-5]\d)", ts.strip().strip('"'))
    if not m:
        raise ValueError("timestamp de reloj inválido: %r (solo MM:SS)" % ts)
    return int(m.group(1)) * 60 + int(m.group(2))


def validate_meditation(s):
    errors = []

    # ── 1. duration_sec total de la metadata ──
    m = re.search(r'"duration_sec":\s*(\d+)', s)
    if not m:
        return ['"duration_sec" no encontrado en la metadata'], []
    total = int(m.group(1))

    # ── 2. Bloque timeline[]: eventos de reloj ──
    tl = re.search(r'"timeline":\s*\[(.*?)\n      \]', s, re.S)
    if not tl:
        return ['bloque "timeline" no encontrado (¿formato meditation ausente?)'], []
    block = tl.group(1)
    events = re.findall(
        r'\{\s*"timestamp":\s*"([^"]+)",\s*"type":\s*"([a-z_]+)"(?:,\s*"text":\s*"[^"]*")?(?:,\s*"duration_sec":\s*(\d+))?\s*\}',
        block)
    if not events:
        return ['timeline sin eventos parseables'], []

    parsed = []
    for ts, typ, dur in events:
        try:
            t = parse_clock(ts)
        except ValueError as e:
            errors.append(str(e))
            continue
        parsed.append((t, typ, int(dur) if dur else None))

    # ── 3. Contigüidad: ts[i+1] == ts[i] + dur[i] ──
    for i in range(len(parsed) - 1):
        t, typ, dur = parsed[i]
        nxt = parsed[i + 1][0]
        if dur is None:
            errors.append('evento %d ("%s") sin duration_sec y no es el terminador' % (i + 1, typ))
            continue
        if nxt != t + dur:
            if nxt < t + dur:
                errors.append('solape en evento %d: %s termina en %d pero el siguiente empieza en %d'
                              % (i + 1, typ, t + dur, nxt))
            else:
                errors.append('hueco en evento %d: %s termina en %d pero el siguiente empieza en %d'
                              % (i + 1, typ, t + dur, nxt))

    # ── 4. Terminador end: único sin duration_sec; cierra en == duration_sec ──
    if parsed[-1][1] != "end":
        errors.append('el último evento no es el terminador "end" (es "%s")' % parsed[-1][1])
    elif parsed[-1][0] != total:
        errors.append('el "end" cierra en %d s pero duration_sec es %d' % (parsed[-1][0], total))
    if sum(1 for _, _, d in parsed if d is None) > 1:
        errors.append('más de un evento sin duration_sec (solo "end" puede omitirlo)')

    # ── 5. Silencio: regla dura del schema = >= 50% del TIEMPO real ──
    # La errata del ratio DECLARADO (aproximación que no cuadra con los eventos,
    # hallada en 8/9 del corpus por este validador — decreto del mantenedor en
    # B06) se reporta como NOTA, no bloquea: la autoridad es el tiempo real del
    # timeline, no la metadata declarativa.
    sr = re.search(r'"silence_ratio":\s*([\d.]+)', s)
    quiet = sum(d for _, ty, d in parsed if ty in ("silence", "fade_out") and d)
    notes = []
    if quiet * 2 < total:
        errors.append('silencio+fade_out = %d s (%.0f%%) < 50%% de %d s — regla del schema (TIEMPO, no conteo de eventos)'
                      % (quiet, 100.0 * quiet / total, total))
    if sr:
        declared = float(sr.group(1)) * total
        if abs(declared - quiet) > max(2, total * 0.02):
            notes.append('NOTA: silence_ratio declarado %s (~%.0f s) difiere del tiempo real de silencio+fade_out (%d s) — errata del ejemplo; regla dura (>=50%% del tiempo) cumplida'
                         % (sr.group(1), declared, quiet))

    # ── 6. Chapters: reloj en rango, títulos no vacíos, prefijo de eventos ──
    ch = re.search(r'"chapters":\s*\[(.*?)\n      \]', s, re.S)
    ch_n = 0
    if ch:
        chs = re.findall(r'\{\s*"title":\s*"([^"]*)",\s*"timestamp":\s*"([^"]+)"\s*\}', ch.group(1))
        ch_n = len(chs)
        ev_ts = [t for t, _, _ in parsed]
        ch_ts = []
        for title, ts in chs:
            if not title.strip():
                errors.append('capítulo con title vacío')
            try:
                ct = parse_clock(ts)
            except ValueError as e:
                errors.append(str(e))
                continue
            ch_ts.append(ct)
            if ct < 0 or ct > total:
                errors.append('capítulo "%s" fuera de rango (en %d s, total %d s)' % (title, ct, total))
        # prefijo suave: cada capítulo debe existir como inicio de evento
        for ct, (title, _) in zip(ch_ts, chs):
            if ct not in ev_ts:
                errors.append('capítulo "%s" (en %d s) no coincide con el inicio de ningún evento' % (title, ct))

    if errors:
        return errors, notes
    print("OK: meditation contiguo 0:00->%02d:%02d (%d eventos, %d capítulos)"
          % (total // 60, total % 60, len(parsed), ch_n))
    return [], notes


def validate_study(s):
    errors = []

    # ── 1. Tabla de duración: filas | Sección | inicio | fin | duración | ──
    rows = [(int(a), int(b)) for a, b in re.findall(
        r"^\|[^|]+\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*\d+\s*\|$", s, re.M)]

    if not rows:
        return ["tabla de duración no encontrada (¿§4 ausente o formato cambiado? — o archivo meditation sin --mode)"]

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
        return ['"duration_sec" no encontrado en el timeline JSON']
    duration = int(m.group(1))
    if total != duration:
        errors.append("la tabla cierra en %d pero duration_sec es %d" % (total, duration))

    # ── 3. Eventos: sus timestamps deben ser exactamente los inicios de la tabla ──
    ev = re.search(r'"events":\s*\[(.*?)\]', s, re.S)
    if not ev:
        return ['bloque "events" no encontrado en el timeline JSON']
    ev_ts = [int(x) for x in re.findall(r'"timestamp":\s*(\d+)', ev.group(1))]
    if ev_ts != [r[0] for r in rows]:
        errors.append("timestamps de events %s != inicios de la tabla %s" % (ev_ts, [r[0] for r in rows]))

    # ── 4. Capítulos: subconjunto inicial de los eventos, sin huérfanos ──
    ch = re.search(r'"chapters":\s*\[(.*?)\]', s, re.S)
    if not ch:
        return ['bloque "chapters" no encontrado en el timeline JSON']
    ch_ts = [int(x) for x in re.findall(r'"timestamp":\s*(\d+)', ch.group(1))]
    if ch_ts != ev_ts[:len(ch_ts)]:
        errors.append("capítulos %s no son prefijo de los eventos %s" % (ch_ts, ev_ts))

    if errors:
        return errors

    print("OK: contiguo 0->%d, %d secciones, eventos y capítulos coinciden" % (total, len(rows)))
    return []


def main():
    ap = argparse.ArgumentParser(description="Validación binaria de contigüidad de timeline (0->duración, sin huecos ni solapes).")
    ap.add_argument("file", help="Archivo .md del ejemplo (tabla de duración + timeline JSON)")
    ap.add_argument("--mode", choices=["study", "meditation"], default=None,
                    help="study: tabla §4 + events/chapters numéricos (default auto). "
                         "meditation: timeline reloj MM:SS + duration_sec por evento + terminador end + silence_ratio.")
    args = ap.parse_args()

    try:
        s = open(args.file, encoding="utf-8").read()
    except OSError as e:
        fail(["no puedo abrir %s: %s" % (args.file, e)])

    # auto-detección: timeline[] de reloj => meditation; events[] numérico => study
    mode = args.mode
    if mode is None:
        if re.search(r'"timeline":\s*\[\s*\{\s*"timestamp":\s*"\d', s):
            mode = "meditation"
        else:
            mode = "study"

    if mode == "meditation":
        errors, notes = validate_meditation(s)
    else:
        errors = validate_study(s)
        notes = []
    if errors:
        fail(errors)
    for note in notes:
        print(note)


if __name__ == "__main__":
    main()
