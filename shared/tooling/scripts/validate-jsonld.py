#!/usr/bin/env python3
"""validate-jsonld.py — JSON-LD (schema.org) de las páginas ↔ HTML (ROADMAP F3.5).

Serie S123. El JSON-LD es derivado, no autoridad: la fuente de verdad es el
HTML de cada página (title, description, canonical, lang). Este juez comprueba,
para las 10 páginas del sitio (shell + 4 micros, es y en):

  1. Cada página declara EXACTAMENTE un <script type="application/ld+json">.
  2. El bloque es JSON válido y un objeto con "@context" schema.org y "@type".
  3. "url" del JSON-LD == <link rel="canonical"> de la página.
  4. "name" == <title> y "description" == <meta name="description">.
  5. "inLanguage" == <html lang>.
  6. "publisher" es un Organization con nombre y url.
  7. "license" apunta a la licencia del contenido (CC BY-NC-ND 4.0).
  8. 404.html NO lleva JSON-LD (no se indexa).
  9. El sitio declara la divulgación de contenido sintético (Art. 50 EU AI Act):
     "isFamilyFriendly" booleano y "creativeWorkStatus" no vacío en las 10.

Exit != 0 si algo no cuadra. Uso: python3 shared/tooling/scripts/validate-jsonld.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LICENSE = 'https://creativecommons.org/licenses/by-nc-nd/4.0/'
MICROS = ('ritmo-worship', 'ritmo-preaching', 'ritmo-meditation', 'ritmo-study')


def page_files():
    out = [ROOT / 'index.html', ROOT / 'en' / 'index.html',
           ROOT / 'pt' / 'index.html', ROOT / 'zh' / 'index.html', ROOT / 'hi' / 'index.html']
    for m in MICROS:
        out.append(ROOT / 'micros' / m / 'index.html')
        out.append(ROOT / 'micros' / m / 'index-en.html')
        out.append(ROOT / 'micros' / m / 'index-pt.html')
        out.append(ROOT / 'micros' / m / 'index-zh.html')
        out.append(ROOT / 'micros' / m / 'index-hi.html')
    return out


def ldjson_blocks(html: str):
    return re.findall(
        r'<script type="application/ld\+json">\s*(.*?)\s*</script>', html, flags=re.S)


def html_meta(html: str):
    title = re.search(r'<title>([^<]*)</title>', html)
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    canon = re.search(r'<link rel="canonical" href="([^"]*)"', html)
    lang = re.search(r'<html lang="([^"]*)"', html)
    return {
        'title': title.group(1) if title else None,
        'description': desc.group(1) if desc else None,
        'canonical': canon.group(1) if canon else None,
        'lang': lang.group(1) if lang else None,
    }


def main() -> int:
    fails = 0
    for f in page_files():
        rel = f.relative_to(ROOT)
        if not f.exists():
            print('FAIL: falta la página esperada: %s' % rel)
            fails += 1
            continue
        html = f.read_text(encoding='utf-8')
        blocks = ldjson_blocks(html)
        if len(blocks) != 1:
            print('FAIL: %s declara %d <script type="application/ld+json"> (debe ser 1)' % (rel, len(blocks)))
            fails += 1
            continue
        try:
            data = json.loads(blocks[0])
        except Exception as e:
            print('FAIL: %s JSON-LD no es JSON válido: %s' % (rel, e))
            fails += 1
            continue
        if not isinstance(data, dict):
            print('FAIL: %s JSON-LD no es un objeto' % rel)
            fails += 1
            continue
        ctx = str(data.get('@context', ''))
        if 'schema.org' not in ctx:
            print('FAIL: %s JSON-LD sin @context schema.org: %r' % (rel, ctx))
            fails += 1
        if not data.get('@type'):
            print('FAIL: %s JSON-LD sin @type' % rel)
            fails += 1

        m = html_meta(html)
        if data.get('url') != m['canonical']:
            print('FAIL: %s url del JSON-LD (%r) != canonical (%r)' % (rel, data.get('url'), m['canonical']))
            fails += 1
        if data.get('name') != m['title']:
            print('FAIL: %s name del JSON-LD (%r) != <title> (%r)' % (rel, data.get('name'), m['title']))
            fails += 1
        if data.get('description') != m['description']:
            print('FAIL: %s description del JSON-LD != <meta description>' % rel)
            fails += 1
        if data.get('inLanguage') != m['lang']:
            print('FAIL: %s inLanguage (%r) != <html lang> (%r)' % (rel, data.get('inLanguage'), m['lang']))
            fails += 1
        pub = data.get('publisher') or {}
        if not (isinstance(pub, dict) and pub.get('@type') == 'Organization' and pub.get('name') and pub.get('url')):
            print('FAIL: %s publisher debe ser Organization con name y url' % rel)
            fails += 1
        if data.get('license') != LICENSE:
            print('FAIL: %s license del JSON-LD inesperada: %r' % (rel, data.get('license')))
            fails += 1
        if not isinstance(data.get('isFamilyFriendly'), bool):
            print('FAIL: %s isFamilyFriendly debe ser booleano' % rel)
            fails += 1
        if not data.get('creativeWorkStatus'):
            print('FAIL: %s creativeWorkStatus vacío' % rel)
            fails += 1

    p404 = ROOT / '404.html'
    if p404.exists():
        if ldjson_blocks(p404.read_text(encoding='utf-8')):
            print('FAIL: 404.html no debe llevar JSON-LD (no se indexa)')
            fails += 1

    if fails:
        print('validate-jsonld: FALLO (%d)' % fails)
        return 1
    print('validate-jsonld: OK (%d páginas con JSON-LD, 404 sin JSON-LD)' % len(page_files()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
