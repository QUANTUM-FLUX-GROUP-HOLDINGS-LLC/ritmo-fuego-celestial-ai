#!/usr/bin/env python3
"""validate-sitemap.py — biyección sitemap.xml ↔ páginas con hreflang (ROADMAP F3.5).

Serie S120. El sitemap es derivado, no autoridad: la fuente de verdad son los
<loc> y los <link rel="alternate" hreflang> de los HTML. Este juez comprueba:

  1. sitemap.xml es XML válido con namespace sitemaps + xhtml.
  2. Cada <loc> existe en disco (mapeo URL → archivo) y es una página con hreflang.
  3. Los alternates del sitemap coinciden EXACTAMENTE con los de la página.
  4. Toda página del repo con hreflang está en el sitemap (ninguna huérfana).
  5. Cada <url> publica es/en/x-default completos (el conjunto, no un subconjunto).

Exit != 0 si algo no cuadra. Uso: python3 shared/tooling/scripts/validate-sitemap.py
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = 'https://ritmofuegocelestialai.com'
NS = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9',
      'xhtml': 'http://www.w3.org/1999/xhtml'}

# Páginas del repo que declaran hreflang (shell + 4 micros, es y en).
def page_files():
    out = [ROOT / 'index.html', ROOT / 'en' / 'index.html']
    for m in ('ritmo-worship', 'ritmo-preaching', 'ritmo-meditation', 'ritmo-study'):
        out.append(ROOT / 'micros' / m / 'index.html')
        out.append(ROOT / 'micros' / m / 'index-en.html')
    return out


def url_of(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel == 'index.html':
        return BASE + '/'
    if rel == 'en/index.html':
        return BASE + '/en/'
    if rel.endswith('/index.html'):
        return BASE + '/' + rel[:-len('index.html')]
    return BASE + '/' + rel


def path_of(url: str):
    if not url.startswith(BASE + '/'):
        return None
    rest = url[len(BASE) + 1:]
    if rest == '':
        return ROOT / 'index.html'
    if rest.endswith('/'):
        return ROOT / rest / 'index.html'
    return ROOT / rest


def hreflang_of(path: Path):
    s = path.read_text(encoding='utf-8')
    out = {}
    for m in re.finditer(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', s):
        out[m.group(1)] = m.group(2)
    return out


def main() -> int:
    sm_path = ROOT / 'sitemap.xml'
    if not sm_path.exists():
        print('FAIL: falta sitemap.xml')
        return 1
    try:
        tree = ET.parse(sm_path)
    except ET.ParseError as e:
        print('FAIL: sitemap.xml no es XML válido: %s' % e)
        return 1
    root = tree.getroot()
    if root.tag != '{%s}urlset' % NS['sm']:
        print('FAIL: raíz inesperada: %s' % root.tag)
        return 1

    fails = 0
    locs = {}
    for url_el in root.findall('sm:url', NS):
        loc_el = url_el.find('sm:loc', NS)
        if loc_el is None or not (loc_el.text or '').strip():
            print('FAIL: <url> sin <loc>')
            fails += 1
            continue
        loc = loc_el.text.strip()
        alts = {}
        for l in url_el.findall('xhtml:link', NS):
            alts[l.get('hreflang')] = l.get('href')
        locs[loc] = alts

        p = path_of(loc)
        if p is None or not p.exists():
            print('FAIL: <loc> sin archivo en disco: %s' % loc)
            fails += 1
            continue
        page_alts = hreflang_of(p)
        if not page_alts:
            print('FAIL: %s no declara hreflang en el HTML' % loc)
            fails += 1
            continue
        if set(alts) != {'es', 'en', 'x-default'}:
            print('FAIL: %s no publica es/en/x-default completos: %s' % (loc, sorted(alts)))
            fails += 1
        if alts != page_alts:
            print('FAIL: alternates de %s no coinciden con la página' % loc)
            print('  sitemap: %s' % alts)
            print('  página : %s' % page_alts)
            fails += 1

    # Toda página con hreflang debe estar en el sitemap (ninguna huérfana).
    for f in page_files():
        if not f.exists():
            print('FAIL: falta la página esperada: %s' % f)
            fails += 1
            continue
        if not hreflang_of(f):
            print('FAIL: %s no declara hreflang' % f.relative_to(ROOT))
            fails += 1
            continue
        u = url_of(f)
        if u not in locs:
            print('FAIL: página con hreflang fuera del sitemap: %s' % u)
            fails += 1

    if fails:
        print('validate-sitemap: FALLO (%d)' % fails)
        return 1
    print('validate-sitemap: OK (%d URLs, %d páginas con hreflang)'
          % (len(locs), len(page_files())))
    return 0


if __name__ == '__main__':
    sys.exit(main())
