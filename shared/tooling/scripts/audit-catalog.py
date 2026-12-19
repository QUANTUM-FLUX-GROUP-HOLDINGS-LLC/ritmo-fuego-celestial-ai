#!/usr/bin/env python3
# audit-catalog.py — Auditoría de fidelidad catálogo ↔ ejemplos aprobados del disco
# Serie S08 (item 4 de la cola S07), instaurado como juez en S09.
# Serie S13 (item 2 de la cola S12 §6.2): registro de favoritos — el juez ahora
# CONOCE los ids que los corazones pueden pedir al motor (attr del DOM + id_key
# del catálogo + FAV_KEY de storage propio) y canta los HUERFANOS como WARNING,
# no fail: un favorito huérfano es obsolescencia (la entrada salió del catálogo),
# no corrupción.
# Para cada micro: TODO ejemplo aprobado del disco vive en el catálogo con TODOS
# sus campos exactos, y NINGUNA entrada del catálogo canta contenido que el disco
# no tiene. Bijección, no promesa.
# Uso: python3 shared/tooling/scripts/audit-catalog.py [--exports DIR] [micro ...]
# Sin argumentos audita todos los micros con contrato conocido.

import json
import re
import sys
import glob

# Patrón determinista del watermark (ADR 0002): {micro}:{album_id}:{track_id}:{language}:{version}
# Copiado de los schemas (metadata/manifest): misma autoridad, cero fe en el ejemplo.
WATERMARK_RE = re.compile(
    r'^(ritmo-worship|ritmo-preaching|ritmo-meditation|ritmo-study):'
    r'[a-z0-9-]+:[a-z0-9-]+:[a-z]{2}:\d+\.\d+\.\d+$'
)

# Contrato por micro: tipo de ejemplo, clave id, campo items, campos auditados.
# Los ejemplos llevan la metadata DUPLICADA en el cuerpo (bloque benchmark) y el
# original anida un nivel — por eso un solo match por campo y la serie deriva
# del watermark: ritmo-<vertical>:<serie>:<id>:<lang>:<ver>.
# S13: fav_dom_attr = attr con el que el corazón marca el id en el DOM;
# fav_key = storage propio del motor («dos micros nunca comparten storage», S12 §2).
CONTRACTS = {
    'ritmo-worship': {
        'glob': 'docs/examples/EXAMPLE-WORSHIP-*APPROVED.md',
        'id_key': 'track_id',
        'items': 'tracks',
        'fields': {'title': 'title', 'watermark_id': 'watermark_id', 'language': 'language',
                   'genre_norm': 'genre'},  # genre: comparado lowercase (UI usa minúsculas)
        'numeric': {'duration_sec': 'duration_sec'},
        'collection': 'albums',
        'owner_key': 'album_id',
        'fav_dom_attr': 'data-track-id',
        'fav_key': 'RFC_WORSHIP_FAVORITES',
    },
    'ritmo-preaching': {
        'glob': 'docs/examples/EXAMPLE-PREACHING-*APPROVED.md',
        'id_key': 'preaching_id',
        'catalog_id_key': 'sermon_id',  # S07 nombró la entrada del catálogo distinto al ejemplo
        'items': 'sermons',
        'fields': {'title': 'title', 'watermark_id': 'watermark_id', 'language': 'language',
                   'audience': 'audience', 'text_base': 'text_base'},
        'numeric': {'duration_min': 'duration_min'},
        'collection': 'series',
        'owner_key': 'series_id',
        'fav_dom_attr': 'data-sermon-id',
        'fav_key': 'RFC_PREACHING_FAVORITES',
    },
    'ritmo-meditation': {
        'glob': 'docs/examples/EXAMPLE-MEDITATION-*APPROVED.md',
        'id_key': 'meditation_id',
        'items': 'meditations',
        'fields': {'title': 'title', 'watermark_id': 'watermark_id', 'language': 'language',
                   'audience': 'audience', 'text_base': 'text_base'},
        'numeric': {'duration_min': 'duration_min'},
        'collection': 'series',
        'owner_key': 'series_id',
        'fav_dom_attr': 'data-meditation-id',
        'fav_key': 'RFC_MEDITATION_FAVORITES',
    },
    # S107 (ADR 0004, F6.5): cuarta vertical. Los ejemplos study repiten
    # track_id entre idiomas (study-romans-01 en es/en/pt/zh/hi): la identidad
    # del catalogo es study_id = track_id + '-' + language (id_fields compone
    # la clave del disco; el catalogo la lleva ya compuesta en id_key).
    # El ejemplo ES canta "series": "study-romanos" y su watermark
    # "study-romans": la coleccion manda por el watermark (__owner__).
    'ritmo-study': {
        'glob': 'docs/examples/EXAMPLE-STUDY-*APPROVED.md',
        'id_key': 'study_id',
        'id_fields': ['track_id', 'language'],
        'items': 'studies',
        'fields': {'title': 'title', 'watermark_id': 'watermark_id', 'language': 'language',
                   'audience': 'audience', 'text_base': 'text_base',
                   'bible_translation_ref': 'bible_translation_ref',
                   'copyright_status': 'copyright_status'},
        'numeric': {'duration_min': 'duration_min', 'part': 'part', 'total_parts': 'total_parts'},
        'collection': 'series',
        'owner_key': 'series_id',
        'fav_dom_attr': 'data-study-id',
        'fav_key': 'RFC_STUDY_FAVORITES',
    },
}


def grep_json_field(md, key):
    m = re.search(r'"%s"\s*:\s*"([^"]*)"' % key, md)
    return m.group(1) if m else None


def grep_json_number(md, key):
    m = re.search(r'"%s"\s*:\s*(\d+)' % key, md)
    return int(m.group(1)) if m else None


def census_disk(contract):
    disk = {}
    for f in sorted(glob.glob(contract['glob'])):
        md = open(f).read()
        entry = {}
        for cat_f, disk_f in contract['fields'].items():
            entry[cat_f] = grep_json_field(md, disk_f)
        for cat_f, disk_f in contract['numeric'].items():
            entry[cat_f] = grep_json_number(md, disk_f)
        if 'id_fields' in contract:
            parts = [grep_json_field(md, k) for k in contract['id_fields']]
            mid = '-'.join(p for p in parts if p) if all(parts) else None
        else:
            mid = grep_json_field(md, contract['id_key'])
        wm = entry.get('watermark_id')
        if not mid or not wm:
            print(f'  ⚠ {f}: sin {contract["id_key"]} o watermark_id — NO AUDITADO')
            continue
        entry[contract['id_key']] = mid
        entry['__owner__'] = wm.split(':')[1]
        if mid not in disk:  # metadata duplicada en el cuerpo: un censo por archivo
            disk[mid] = entry
    return disk


def census_catalog(micro, contract):
    cat = json.load(open('micros/%s/data/index.json' % micro))
    entries = {}
    cid = contract.get('catalog_id_key', contract['id_key'])
    for owner in cat[contract['collection']]:
        for item in owner[contract['items']]:
            entries[item[cid]] = dict(item, __owner__=owner[contract['owner_key']])
    return entries


# ── Registro de favoritos (Serie S13, item 2 de la cola S12 §6.2) ──
# El corazón pide al motor expresiones con la id_key del catálogo y marca el id
# en el DOM con su attr propio. Juez PASIVO (vacuna S12 §4.3): no fabrica
# escenarios de usuario — censa del script.js contra el disco los ids que el
# micro PUEDE pedir, y contrasta la llave con el catálogo ya censado. Cero
# corazones = silencio delator (warning propio), no ceguera. Los favoritos
# guardados viven solo en el localStorage del usuario (incógnito por diseño):
# este juez audita la LLAVE de lo que puede quedar huérfano; un huérfano real
# (entrada retirada del catálogo tras el toggle) se canta como warning, no fail.
FAV_CALL_RE = re.compile(
    r"\.(?:toggle|is)Favorite\(\s*([A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*)\s*\)")
FAV_KEY_RE = re.compile(r"Engine\.FAV_KEY\s*=\s*'([A-Za-z_]+)'")
FAV_ATTR_RES = {}


def census_engine_favkeys():
    keys = {}
    for f in sorted(glob.glob('micros/*/engine.js')):
        m = FAV_KEY_RE.search(open(f).read())
        if m:
            keys[f] = m.group(1)
    return keys


def audit_favorites(micro, contract, entries):
    id_key = contract.get('catalog_id_key', contract['id_key'])
    attr_re = FAV_ATTR_RES.setdefault(
        contract['fav_dom_attr'],
        re.compile(r"setAttribute\(\s*['\"]%s['\"]\s*,\s*"
                   r"([A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*)\s*\)"
                   % re.escape(contract['fav_dom_attr'])))
    try:
        script = open('micros/%s/script.js' % micro).read()
    except FileNotFoundError as e:
        print('  ⚠ %s: sin script.js (%s) — favoritos no auditados' % (micro, e))
        return 0  # warning por contexto; la bijección sigue su juicio
    dom = {m.group(1) for m in attr_re.finditer(script)}
    calls = {m.group(1) for m in FAV_CALL_RE.finditer(script)}
    dom_ok = {e for e in dom if e.endswith('.' + id_key)}
    call_ok = {e for e in calls if e.endswith('.' + id_key)}
    stray = (dom | calls) - (dom_ok | call_ok)

    if not dom_ok and not call_ok:
        print('  ⚠ %s: cero corazones con %s/Favorite(*.%s) en script.js — '
              'un favorito huérfano pasaría ciego'
              % (micro, contract['fav_dom_attr'], id_key))
    if dom_ok and not call_ok:
        print('  ⚠ %s: %s fijado en el DOM pero sin llamada toggle/isFavorite — '
              'el corazón no cantaría al motor' % (micro, contract['fav_dom_attr']))
    if call_ok and not dom_ok:
        print('  ⚠ %s: Favorite() llamado pero sin setAttribute(%s) — el id no queda marcado'
              % (micro, contract['fav_dom_attr']))
    if stray:
        print('  ⚠ %s: expresiones de favorito fuera del contrato (sufijo != .%s): %s'
              % (micro, id_key, ', '.join(sorted(stray))))

    # Storage propio: el motor canta la FAV_KEY del contrato, y dos micros jamás
    # comparten storage — colisiones entre engines se cantan aqui.
    engine_keys = census_engine_favkeys()
    mine = engine_keys.get('micros/%s/engine.js' % micro)
    if not mine:
        print('  ⚠ %s: engine.js no canta Engine.FAV_KEY — storage propio sin definir' % micro)
    elif mine != contract['fav_key']:
        print('  ⚠ %s: FAV_KEY %r != contrato %r' % (micro, mine, contract['fav_key']))
    dupes = [k for k in set(engine_keys.values()) if list(engine_keys.values()).count(k) > 1]
    if dupes:
        print('  ⚠ micros compartiendo storage: FAV_KEY duplicada %s' % ', '.join(sorted(dupes)))

    print('  favoritos: %s ↔ %d ids del catálogo · %d corazón(es) DOM + %d llamada(s) al motor · llave %s'
          % (contract['fav_dom_attr'], len(entries), len(dom_ok), len(call_ok),
             mine if mine else '???'))
    return 0  # huérfanos → warning por diseño (S13), no fail


def audit(micro):
    contract = CONTRACTS[micro]
    print('--- Auditoría %s ---' % micro)
    disk = census_disk(contract)
    entries = census_catalog(micro, contract)
    problems = []

    for mid, d in disk.items():
        if mid not in entries:
            problems.append('en el disco pero no en catálogo: %s' % mid)
            continue
        x = entries[mid]
        for f in contract['fields']:
            if f.endswith('_norm'):
                dv = (d[f] or '').lower() if isinstance(d[f], str) else d[f]
                xv_raw = x.get(f[:-5])
                xv = (xv_raw or '').lower() if isinstance(xv_raw, str) else xv_raw
                # Género compuesto del disco (p.ej. 'Reverente/Hino'): el catálogo
                # usa el segmento principal como slug de UI — el prefijo debe coincidir.
                if isinstance(dv, str) and '/' in dv and isinstance(xv, str):
                    dv = dv.split('/')[0]
            else:
                dv = d[f]; xv = x.get(f)
            if xv != dv:
                problems.append('%s: %s difiere (disco=%r, catálogo=%r)' % (mid, f, d[f], x.get(f)))
        for f in contract['numeric']:
            if x.get(f) != d[f]:
                problems.append('%s: %s difiere (disco=%s, catálogo=%s)' % (mid, f, d[f], x.get(f)))
        if x['__owner__'] != d['__owner__']:
            problems.append('%s: colección %s no coincide con su watermark (%s)'
                            % (mid, x['__owner__'], d['__owner__']))

    for mid in entries:
        if mid not in disk:
            problems.append('en catálogo pero no en el disco: %s — contenido inventado' % mid)
        # Patrón ADR 0002 (deuda S09 §6.2): el ejemplo también podría mentir —
        # el watermark debe cumplir el patrón de los schemas por sí mismo.
        wm_cat = entries[mid].get('watermark_id')
        if not wm_cat or not WATERMARK_RE.match(wm_cat):
            problems.append('%s: watermark_id del catálogo VIOLA el patrón ADR 0002: %r' % (mid, wm_cat))
        else:
            # Consistencia interna del patrón: micro y language del watermark
            # deben coincidir con los campos declarados de la entrada.
            parts = wm_cat.split(':')
            if parts[0] != micro:
                problems.append('%s: watermark canta micro %r pero vive en %s' % (mid, parts[0], micro))
            declared_lang = entries[mid].get('language')
            if declared_lang and parts[3] != declared_lang:
                problems.append('%s: watermark canta lang %r pero la entrada declara %r'
                                % (mid, parts[3], declared_lang))

    # S13: el juez conoce y registra el canal de favoritos (huérfanos → warning).
    audit_favorites(micro, contract, entries)

    print('  disco: %d · catálogo: %d' % (len(disk), len(entries)))
    if problems:
        for p in problems:
            print('  ❌ %s' % p)
        return 1
    print('  ✅ BIYECCIÓN FIEL: catálogo ↔ ejemplos aprobados, campo por campo')
    return 0



# -- Orfanato en vivo (Serie S29, item 2 de la cola S28, decreto del
# mantenedor): cruce de los favoritos EXPORTADOS (canal certificado S27/S28)
# contra el catalogo vivo. Huérfano = NOTA (obsolescencia, no corrupcion --
# doctrina S13 aplicada a datos reales); schema deshonesto = FAIL (el canal
# denuncia, no decora). Default del repo + --exports DIR por decreto (Ambos).
EXPORT_DEFAULT_DIR = 'shared/audit/exports'


def audit_exports(micro, contract, exports_dir):
    import datetime
    prefix = 'rfc-%s-storage-' % micro.split('-', 1)[1]
    files = sorted(glob.glob(exports_dir + '/' + prefix + '*.json'))
    if not files:
        print('  WARN sin canal de exports (%s) -- orfanato no juzgado esta ronda' % exports_dir)
        return 0  # canal vacio: denuncia, no ceguera (juez pasivo por decreto)
    entries = census_catalog(micro, contract)
    rc = 0
    for f in files:
        short = f.split('/')[-1]
        try:
            data = json.load(open(f))
        except ValueError as e:
            print('  FAIL %s: JSON ilegible (%s) -- el paquete no miente' % (short, e))
            rc |= 1
            continue
        if not isinstance(data, dict):
            print('  FAIL %s: el paquete no es un objeto JSON' % short)
            rc |= 1
            continue
        lies = []
        pm = data.get('micro')
        if not isinstance(pm, str) or not pm:
            lies.append('micro ausente o no-string')
        elif pm != micro:
            lies.append('payload.micro %r != %s -- el archivo canta otra casa' % (pm, micro))
        ea = data.get('exported_at')
        ok_ea = False
        if isinstance(ea, str) and ea:
            try:
                datetime.datetime.fromisoformat(ea.replace('Z', '+00:00'))
                ok_ea = True
            except ValueError:
                pass
        if not ok_ea:
            lies.append('exported_at %r no es ISO legitimo' % (ea,))
        favs = data.get('favorites')
        if not isinstance(favs, list):
            lies.append('favorites ausente o no-array')
        elif not all(isinstance(x, str) for x in favs):
            lies.append('favorites con items no-string -- ids simulacros')
        if lies:
            for l in lies:
                print('  FAIL %s: %s' % (short, l))
            rc |= 1
            continue
        extra = sorted(set(data) - {'micro', 'exported_at', 'favorites', 'ui_lang'})
        if extra:
            print('  WARN %s: claves extra toleradas: %s' % (short, ', '.join(extra)))
        if not favs:
            print('  OK %s: vacio denunciado -- favorites [], el canal no fabrica' % short)
            continue
        orphans = [x for x in favs if x not in entries]
        print('  OK %s: %d favorito(s): %d vivos - %d huerfano(s)'
              % (short, len(favs), len(favs) - len(orphans), len(orphans)))
        for o in orphans:
            print('  WARN %s: HUERFANO %r -- salio del catalogo (obsolescencia, no corrupcion)' % (short, o))
    return rc

def main():
    args = []
    exports_dir = EXPORT_DEFAULT_DIR
    _argv = sys.argv[1:]
    _i = 0
    while _i < len(_argv):
        _a = _argv[_i]
        if _a == '--exports':
            if _i + 1 >= len(_argv):
                print('FAIL --exports requiere un directorio')
                sys.exit(2)
            exports_dir = _argv[_i + 1]
            _i += 2
            continue
        args.append(_a)
        _i += 1
    micros = args if args else sorted(CONTRACTS)
    rc = 0
    for micro in micros:
        if micro not in CONTRACTS:
            print('❌ micro desconocido: %s (contratos: %s)' % (micro, sorted(CONTRACTS)))
            rc |= 1
            continue
        try:
            rc |= audit(micro)
            rc |= audit_exports(micro, CONTRACTS[micro], exports_dir)
        except FileNotFoundError as e:
            print('❌ %s: %s' % (micro, e))
            rc |= 1
    print('audit-catalog:', 'FALLO' if rc else 'OK')
    sys.exit(rc)


if __name__ == '__main__':
    main()
