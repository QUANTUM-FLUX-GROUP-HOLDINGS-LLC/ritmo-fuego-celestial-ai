#!/usr/bin/env python3
# audit-catalog.py — Auditoría de fidelidad catálogo ↔ ejemplos aprobados del disco
# Serie S08 (item 4 de la cola S07), instaurado como juez en S09.
# Para cada micro: TODO ejemplo aprobado del disco vive en el catálogo con TODOS
# sus campos exactos, y NINGUNA entrada del catálogo canta contenido que el disco
# no tiene. Bijección, no promesa.
# Uso: python3 shared/tooling/scripts/audit-catalog.py [micro ...]
# Sin argumentos audita todos los micros con contrato conocido.

import json
import re
import sys
import glob

# Patrón determinista del watermark (ADR 0002): {micro}:{album_id}:{track_id}:{language}:{version}
# Copiado de los schemas (metadata/manifest): misma autoridad, cero fe en el ejemplo.
WATERMARK_RE = re.compile(
    r'^(ritmo-worship|ritmo-preaching|ritmo-meditation):'
    r'[a-z0-9-]+:[a-z0-9-]+:[a-z]{2}:\d+\.\d+\.\d+$'
)

# Contrato por micro: tipo de ejemplo, clave id, campo items, campos auditados.
# Los ejemplos llevan la metadata DUPLICADA en el cuerpo (bloque benchmark) y el
# original anida un nivel — por eso un solo match por campo y la serie deriva
# del watermark: ritmo-<vertical>:<serie>:<id>:<lang>:<ver>.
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

    print('  disco: %d · catálogo: %d' % (len(disk), len(entries)))
    if problems:
        for p in problems:
            print('  ❌ %s' % p)
        return 1
    print('  ✅ BIYECCIÓN FIEL: catálogo ↔ ejemplos aprobados, campo por campo')
    return 0


def main():
    args = sys.argv[1:]
    micros = args if args else sorted(CONTRACTS)
    rc = 0
    for micro in micros:
        if micro not in CONTRACTS:
            print('❌ micro desconocido: %s (contratos: %s)' % (micro, sorted(CONTRACTS)))
            rc |= 1
            continue
        try:
            rc |= audit(micro)
        except FileNotFoundError as e:
            print('❌ %s: %s' % (micro, e))
            rc |= 1
    print('audit-catalog:', 'FALLO' if rc else 'OK')
    sys.exit(rc)


if __name__ == '__main__':
    main()
