#!/usr/bin/env python3
# validate_timeline.py — Validador binario de contigüidad de timelines
## Ritmo Fuego Celestial AI
#
# Versión: 1.3.0 · Última actualización: 2026-12-07
# Hogar: docs/scripts/validate_timeline.py
# Origen: verificación ad hoc de la Serie B03 (Tanda 3, commit 956c15a) y de la
#         Serie B04 Tanda 2b; este script la convierte en estándar del repo.
# Uso:    python3 docs/scripts/validate_timeline.py <archivo.md>
#         python3 docs/scripts/validate_timeline.py <archivo.md> --mode worship
# Alcance v1.2.0: study (default) + meditation (--mode) + worship (--mode):
#         sections[] start_sec/end_sec contiguas 0->duration_sec, enum de
#         LYRICS-GUIDELINES §3, rango 2-5 min (checklist worship-v1 §5), text
#         poblado en secciones cantadas. Censo worship 6/6 y criterios W1-W5
#         en docs/scripts/VALIDATOR-V1.2-WORSHIP-EVIDENCE.md (Serie B08).
# Alcance v1.3.0 (+ preaching): timeline[] de checkpoints con reloj MM:SS
#         estrictamente creciente, 00:00 primero, cierre <= duration_sec;
#         enums type/section y rango 600-2700 s del schema; chapters alineados
#         con inicios de evento. Población 4/5 (ARABIC sin reloj: expediente
#         abierto en B09 hacia B10).

import argparse
import json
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


WORSHIP_TYPES = ("intro", "verse", "pre-chorus", "chorus", "bridge", "outro")
WORSHIP_SUNG = ("verse", "pre-chorus", "chorus", "bridge")


def validate_worship(s):
    errors = []

    # ── 1. duration_sec: presente y consistente entre bloques JSON ──
    durs = [int(x) for x in re.findall(r'"duration_sec":\s*(\d+)', s)]
    if not durs:
        return ['"duration_sec" no encontrado (¿dialecto worship ausente?)'], []
    total = durs[0]
    if len(set(durs)) > 1:
        errors.append('duration_sec inconsistente entre bloques JSON: %s' % sorted(set(durs)))

    # ── 2. Bloque sections[] (shape LYRICS-GUIDELINES §3) ──
    sec = re.search(r'"sections":\s*\[(.*?)\n      \]', s, re.S)
    if not sec:
        return errors + ['bloque "sections" no encontrado'], []
    block = sec.group(1)
    objs = list(re.finditer(
        r'\{\s*"type":\s*"([^"]+)",\s*"start_sec":\s*(\d+),\s*"end_sec":\s*(\d+),\s*"text":\s*("(?:[^"\\]|\\.)*")',
        block))
    if not objs:
        return errors + ['sections[] sin secciones parseables'], []
    parsed = [(m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)) for m in objs]

    # ── W3. Enum de types (LYRICS-GUIDELINES §3) ──
    for i, (typ, _, _, _) in enumerate(parsed):
        if typ not in WORSHIP_TYPES:
            errors.append('sección %d: type "%s" fuera del enum (intro/verse/pre-chorus/chorus/bridge/outro)'
                          % (i + 1, typ))

    # ── W1. Contigüidad: start[0]=0 y start[i+1]=end[i] ──
    if parsed[0][1] != 0:
        errors.append('la primera sección no arranca en 0 (arranca en %d)' % parsed[0][1])
    for i in range(len(parsed) - 1):
        fin, ini = parsed[i][2], parsed[i + 1][1]
        if fin != ini:
            if fin < ini:
                errors.append('hueco entre secciones %d-%d: termina en %d, la siguiente empieza en %d'
                              % (i + 1, i + 2, fin, ini))
            else:
                errors.append('solape entre secciones %d-%d: termina en %d, la siguiente empieza en %d'
                              % (i + 1, i + 2, fin, ini))

    # ── W2. Cierre: la última sección termina en duration_sec ──
    if parsed[-1][2] != total:
        errors.append('la última sección cierra en %d pero duration_sec es %d'
                      % (parsed[-1][2], total))

    # ── W4. Rango 2-5 min (checklist worship-v1 §5) ──
    if not 120 <= total <= 300:
        errors.append('duration_sec %d fuera del rango 2-5 min del checklist worship-v1 §5 (120-300 s)'
                      % total)

    # ── W5. text poblado en secciones cantadas (vacío permitido en intro/outro) ──
    for i, (typ, _, _, text) in enumerate(parsed):
        if typ in WORSHIP_SUNG and text == '""':
            errors.append('sección %d ("%s") cantada pero con text vacío' % (i + 1, typ))

    if errors:
        return errors, []
    print("OK: worship contiguo 0->%d, %d secciones" % (total, len(parsed)))
    return [], []


PREACHING_SECTIONS = ("intro", "punto_1", "punto_2", "punto_3", "application", "conclusion", "outro")
PREACHING_TYPES = ("voice", "illustration", "application", "prayer", "cta")


def validate_preaching(s):
    errors = []
    notes = []

    # ── P1. Bloque timeline: exactamente un ```json con preaching_id + timeline, y JSON válido ──
    candidatos = []
    for i, b in enumerate(re.findall(r"```json\s*\n(.*?)\n```", s, re.S)):
        try:
            d = json.loads(b)
        except ValueError:
            if '"timeline"' in b:
                errors.append('bloque json #%d menciona "timeline" pero no compila como JSON' % (i + 1))
            continue
        if isinstance(d, dict) and "preaching_id" in d and "timeline" in d:
            candidatos.append(d)
    if not candidatos:
        return errors + ['bloque timeline preaching no encontrado (```json con "preaching_id" y "timeline")'], []
    if len(candidatos) > 1:
        errors.append('esperaba 1 bloque timeline preaching, hay %d' % len(candidatos))
    doc = candidatos[0]

    for campo in ("preaching_id", "title", "language", "duration_sec", "timeline"):
        if campo not in doc:
            errors.append('campo requerido "%s" ausente (schema preaching-timeline)' % campo)
    total = doc.get("duration_sec")
    if not isinstance(total, int):
        errors.append('duration_sec no es entero: %r' % total)
        total = 0
    if errors:
        return errors, []

    # ── P2. Relojes: MM:SS estrictamente crecientes, 00:00 primero, cierre <= duration_sec ──
    eventos = doc["timeline"]
    if not isinstance(eventos, list) or len(eventos) < 2:
        errors.append('timeline debe ser lista de >= 2 eventos (schema minItems 2)')
        eventos = []
    relojes = []
    for i, ev in enumerate(eventos):
        if not isinstance(ev, dict):
            errors.append('evento %d no es objeto' % (i + 1))
            continue
        for campo in ("timestamp", "type", "section"):
            if campo not in ev:
                errors.append('evento %d sin campo requerido "%s"' % (i + 1, campo))
        try:
            t = parse_clock(ev.get("timestamp", ""))
        except ValueError as e:
            errors.append('evento %d: %s' % (i + 1, e))
            continue
        relojes.append((t, ev))
    if relojes:
        if relojes[0][0] != 0:
            errors.append('el primer evento no arranca en 00:00 (arranca en %d s)' % relojes[0][0])
        for i in range(len(relojes) - 1):
            if relojes[i + 1][0] <= relojes[i][0]:
                errors.append('reloj no creciente en evento %d: %d s no supera %d s'
                              % (i + 2, relojes[i + 1][0], relojes[i][0]))
        if relojes[-1][0] > total:
            errors.append('el último evento (%d s) excede duration_sec (%d s)' % (relojes[-1][0], total))

    # ── P3. Enums type/section del schema ──
    for i, ev in enumerate(eventos):
        if not isinstance(ev, dict):
            continue
        if ev.get("type") not in PREACHING_TYPES:
            errors.append('evento %d: type "%s" fuera del enum (voice/illustration/application/prayer/cta)' % (i + 1, ev.get("type")))
        if ev.get("section") not in PREACHING_SECTIONS:
            errors.append('evento %d: section "%s" fuera del enum (intro/punto_1/punto_2/punto_3/application/conclusion/outro)' % (i + 1, ev.get("section")))
        txt = ev.get("text")
        if txt is not None and len(txt) > 1000:
            errors.append('evento %d: text excede maxLength 1000 (%d)' % (i + 1, len(txt)))

    # ── P4. Rango 600-2700 s del schema (20-40 min; infantil 12 min admitido) ──
    if not 600 <= total <= 2700:
        errors.append('duration_sec %d fuera del rango 600-2700 del schema' % total)

    # ── P5. Capítulos: reloj válido, dentro de rango, coincide con inicio de evento ──
    ch_n = 0
    capitulos = doc.get("chapters", [])
    if not isinstance(capitulos, list):
        errors.append('"chapters" debe ser lista')
        capitulos = []
    ev_ts = [t for t, _ in relojes]
    for i, ch in enumerate(capitulos):
        if not isinstance(ch, dict) or "title" not in ch or "timestamp" not in ch:
            errors.append('capítulo %d sin campos requeridos title/timestamp' % (i + 1))
            continue
        if not str(ch["title"]).strip():
            errors.append('capítulo %d con title vacío' % (i + 1))
        try:
            ct = parse_clock(ch["timestamp"])
        except ValueError as e:
            errors.append('capítulo %d: %s' % (i + 1, e))
            continue
        ch_n += 1
        if ct > total:
            errors.append('capítulo %d ("%s") fuera de rango (%d s > %d s)' % (i + 1, ch["title"], ct, total))
        if ct not in ev_ts:
            errors.append('capítulo %d ("%s", %d s) no coincide con el inicio de ningún evento' % (i + 1, ch["title"], ct))

    # ── P6. Patrones de identidad (schema) ──
    if not re.fullmatch(r"[a-z0-9-]+", str(doc["preaching_id"])):
        errors.append('preaching_id "%s" viola el pattern ^[a-z0-9-]+$' % doc["preaching_id"])
    if not re.fullmatch(r"[a-z]{2}", str(doc["language"])):
        errors.append('language "%s" viola el pattern ^[a-z]{2}$' % doc["language"])
    if len(str(doc["title"])) > 200:
        errors.append('title excede maxLength 200 (%d)' % len(str(doc["title"])))

    if errors:
        return errors, notes
    print("OK: preaching %d checkpoints 00:00->%02d:%02d (techo %d s), %d capítulos"
          % (len(eventos), relojes[-1][0] // 60, relojes[-1][0] % 60, total, ch_n))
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
    ap.add_argument("--mode", choices=["study", "meditation", "worship", "preaching"], default=None,
                    help="study: tabla §4 + events/chapters numéricos (default auto). "
                         "meditation: timeline reloj MM:SS + duration_sec por evento + terminador end + silence_ratio. "
                         "worship: sections[] start_sec/end_sec contiguas 0->duration_sec, enum §3, rango 2-5 min. "
                         "preaching: timeline[] checkpoints MM:SS estrictamente crecientes, enum del schema, 600-2700 s, chapters alineados.")
    args = ap.parse_args()

    try:
        s = open(args.file, encoding="utf-8").read()
    except OSError as e:
        fail(["no puedo abrir %s: %s" % (args.file, e)])

    # auto-detección: timeline[] de reloj => meditation; sections[] con type =>
    # worship; events[] numérico => study
    mode = args.mode
    if mode is None:
        if '"preaching_id"' in s:
            mode = "preaching"  # firma de reloj idéntica a meditation: discriminar antes del regex
        elif re.search(r'"timeline":\s*\[\s*\{\s*"timestamp":\s*"\d', s):
            mode = "meditation"
        elif re.search(r'"sections":\s*\[\s*\{\s*"type"', s):
            mode = "worship"
        else:
            mode = "study"

    if mode == "meditation":
        errors, notes = validate_meditation(s)
    elif mode == "worship":
        errors, notes = validate_worship(s)
    elif mode == "preaching":
        errors, notes = validate_preaching(s)
    else:
        errors = validate_study(s)
        notes = []
    if errors:
        fail(errors)
    for note in notes:
        print(note)


if __name__ == "__main__":
    main()
