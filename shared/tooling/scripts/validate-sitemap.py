#!/usr/bin/env python3
"""validate-sitemap.py — biyección sitemap.xml ↔ páginas con hreflang (ROADMAP F3.5).

Serie S120. El sitemap es derivado, no autoridad: la fuente de verdad son los
<loc> y los <link rel="alternate" hreflang> de los HTML. Este juez comprueba:

  1. sitemap.xml es XML válido con namespace sitemaps + xhtml.
  2. Cada <loc> existe en disco (mapeo URL → archivo) y es una página con hreflang.
  3. Los alternates del sitemap coinciden EXACTAMENTE con los de la página.
  4. Toda página del repo con hreflang está en el sitemap (ninguna huérfana).
  5. Cada <url> publica es/en/x-default completos (el conjunto, no un subconjunto).
  6. (S122) Cada página declara EXACTAMENTE un <link rel="canonical"> y su href
     es la URL canónica de la página (= su <loc> en el sitemap = su og:url).
  7. (S122) 404.html existe en la raíz, lleva meta robots noindex, NO declara
     hreflang y NO está en el sitemap (el 404 no se indexa ni se anuncia).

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
    out = [ROOT / 'index.html', ROOT / 'en' / 'index.html',
           ROOT / 'pt' / 'index.html', ROOT / 'zh' / 'index.html', ROOT / 'hi' / 'index.html']
    for m in ('ritmo-worship', 'ritmo-preaching', 'ritmo-meditation', 'ritmo-study'):
        out.append(ROOT / 'micros' / m / 'index.html')
        out.append(ROOT / 'micros' / m / 'index-en.html')
        out.append(ROOT / 'micros' / m / 'index-pt.html')
        out.append(ROOT / 'micros' / m / 'index-zh.html')
        out.append(ROOT / 'micros' / m / 'index-hi.html')
    return out


def url_of(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel == 'index.html':
        return BASE + '/'
    if rel in ('en/index.html', 'pt/index.html', 'zh/index.html', 'hi/index.html'):
        return BASE + '/' + rel[:-len('index.html')]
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


def canonical_of(path: Path):
    """Devuelve (href_o_None, num_apariciones) del <link rel="canonical"> de la página."""
    s = path.read_text(encoding='utf-8')
    hits = re.findall(r'<link rel="canonical" href="([^"]+)">', s)
    if len(hits) == 0:
        return None, 0
    return hits[0], len(hits)


def og_url_of(path: Path):
    s = path.read_text(encoding='utf-8')
    m = re.search(r'<meta property="og:url" content="([^"]+)">', s)
    return m.group(1) if m else None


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
        if set(alts) != {'es', 'en', 'pt', 'zh', 'hi', 'x-default'}:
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

        # S122 — canonical autorreferente: exactamente uno, igual a la URL
        # canónica de la página (y a su <loc>, que ya coincidió) y a og:url.
        can, n = canonical_of(f)
        if n != 1:
            print('FAIL: %s declara %d <link rel="canonical"> (debe ser 1)' % (f.relative_to(ROOT), n))
            fails += 1
        elif can != u:
            print('FAIL: canonical de %s no es su URL canónica' % f.relative_to(ROOT))
            print('  canonical: %s' % can)
            print('  esperado : %s' % u)
            fails += 1
        og = og_url_of(f)
        if og is not None and og != u:
            print('FAIL: og:url de %s no coincide con su URL canónica: %s' % (f.relative_to(ROOT), og))
            fails += 1

    # S122 — 404.html: existe en la raíz, noindex, sin hreflang, fuera del sitemap.
    p404 = ROOT / '404.html'
    if not p404.exists():
        print('FAIL: falta 404.html en la raíz')
        fails += 1
        was = None
    else:
        was = p404.read_text(encoding='utf-8')
        if 'name="robots" content="noindex"' not in was:
            print('FAIL: 404.html no lleva meta robots noindex')
            fails += 1
        if hreflang_of(p404):
            print('FAIL: 404.html no debe declarar hreflang (no se indexa)')
            fails += 1
        if canonical_of(p404)[1]:
            print('FAIL: 404.html no debe declarar canonical')
            fails += 1
    for loc in locs:
        if loc.rstrip('/').endswith('/404.html'):
            print('FAIL: 404.html no debe estar en el sitemap: %s' % loc)
            fails += 1
            fails += 1

    if fails:
        print('validate-sitemap: FALLO (%d)' % fails)
        return 1
    print('validate-sitemap: OK (%d URLs, %d páginas con hreflang, canonical ×%d, 404.html noindex)'
          % (len(locs), len(page_files()), len(page_files())))
    return 0


if __name__ == '__main__':
    sys.exit(main())
