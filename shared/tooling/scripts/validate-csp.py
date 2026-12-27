#!/usr/bin/env python3
"""validate-csp.py — Content-Security-Policy (meta) de las páginas ↔ HTML (SECURITY §3.5).

Serie S124. SECURITY.md §3.5 y VISION.md §9.3 prometen una CSP con lista
cerrada de orígenes; GitHub Pages no permite cabeceras HTTP propias, así que
el artefacto vive en cada página como
<meta http-equiv="Content-Security-Policy" content="…">.

El juez comprueba, para las 11 páginas del sitio (10 + 404.html):
  1. Cada página declara EXACTAMENTE un <meta http-equiv="Content-Security-Policy">
     dentro de <head>, y antes del primer <link rel="stylesheet"> y de cualquier <script>.
  2. La política no usa 'unsafe-inline', 'unsafe-eval' ni comodines ( *, https:, http: ).
  3. default-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none';
     img-src incluye 'self' y data: (favicon data-URI); font-src 'self' (sin webfonts).
  4. script-src = 'self' + EXACTAMENTE los sha256 de los <script> inline de la página
     (ninguno de sobra, ninguno de falta) — derivado del HTML, no tecleado a mano.
  5. style-src = 'self' + EXACTAMENTE los sha256 de los <style> inline de la página.
  6. connect-src y media-src = 'self' + content_store_base de config.json (y nada más).
  7. frame-ancestors no se declara (en <meta> se ignora: sería una promesa muerta).
  8. Ningún origen fuera de la lista cerrada: 'self', data: y el content store.

Exit != 0 si algo no cuadra. Uso: python3 shared/tooling/scripts/validate-csp.py
"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MICROS = ('ritmo-worship', 'ritmo-preaching', 'ritmo-meditation', 'ritmo-study')
KEYWORDS = {"'self'", "'none'", "'strict-dynamic'", "'unsafe-inline'", "'unsafe-eval'"}
HASH_RE = re.compile(r"^'sha(256|384|512)-[A-Za-z0-9+/=]+'$")


def page_files():
    out = [ROOT / 'index.html', ROOT / 'en' / 'index.html',
           ROOT / 'pt' / 'index.html', ROOT / 'zh' / 'index.html', ROOT / 'hi' / 'index.html',
           ROOT / '404.html']
    for m in MICROS:
        out.append(ROOT / 'micros' / m / 'index.html')
        out.append(ROOT / 'micros' / m / 'index-en.html')
        out.append(ROOT / 'micros' / m / 'index-pt.html')
        out.append(ROOT / 'micros' / m / 'index-zh.html')
        out.append(ROOT / 'micros' / m / 'index-hi.html')
    return out


def sha256_b64(text: str) -> str:
    return "'sha256-%s'" % base64.b64encode(hashlib.sha256(text.encode('utf-8')).digest()).decode('ascii')


def inline_digests(html: str, tag: str):
    """sha256 de cada bloque <tag>…</tag> sin atributos (inline)."""
    out = []
    for m in re.finditer(r'<%s>(.*?)</%s>' % (tag, tag), html, flags=re.S):
        out.append(sha256_b64(m.group(1)))
    return out


def meta_csp(html: str):
    """Devuelve (contenido, posición) del <meta http-equiv=Content-Security-Policy>."""
    pat = re.compile(
        r'<meta\s+http-equiv="Content-Security-Policy"\s+content="([^"]*)"\s*/?>',
        flags=re.I,
    )
    hits = list(pat.finditer(html))
    if len(hits) != 1:
        return None, len(hits)
    return hits[0].group(1), hits[0].start()


def parse(policy: str) -> dict:
    d = {}
    for part in policy.split(';'):
        part = part.strip()
        if not part:
            continue
        bits = part.split()
        d[bits[0].lower()] = bits[1:]
    return d


def main() -> int:
    fails = 0
    cfg = json.loads((ROOT / 'config.json').read_text(encoding='utf-8'))
    content = cfg.get('content_store_base', '').rstrip('/')
    if not content:
        print('FAIL: config.json sin content_store_base')
        return 1

    for f in page_files():
        rel = f.relative_to(ROOT)
        if not f.exists():
            print('FAIL: falta la página esperada: %s' % rel)
            fails += 1
            continue
        html = f.read_text(encoding='utf-8')

        policy, pos = meta_csp(html)
        if policy is None:
            print('FAIL: %s declara %d <meta http-equiv="Content-Security-Policy"> (debe ser 1)' % (rel, pos))
            fails += 1
            continue

        # 1. dentro de <head> y antes de todo recurso
        head_end = html.find('</head>')
        if head_end == -1 or pos > head_end:
            print('FAIL: %s CSP fuera de <head>' % rel)
            fails += 1
        for marker in ('<link rel="stylesheet"', '<script'):
            i = html.find(marker)
            if i != -1 and pos > i:
                print('FAIL: %s CSP después de %s (no gobernaría ese recurso)' % (rel, marker))
                fails += 1

        d = parse(policy)

        # 2. sin escape hatch ni comodines
        toks = [t for v in d.values() for t in v]
        for bad in ("'unsafe-inline'", "'unsafe-eval'", '*', 'https:', 'http:', 'data:', "'strict-dynamic'"):
            if bad in toks and not (bad == 'data:' and d.get('img-src') and 'data:' in d['img-src']):
                print('FAIL: %s CSP con %s prohibido' % (rel, bad))
                fails += 1
        if any(t.startswith('*') or t.endswith(':') for t in toks if t not in KEYWORDS and not HASH_RE.match(t) and t != 'data:'):
            print('FAIL: %s CSP con origen comodín' % rel)
            fails += 1

        # 3. higiene de directivas
        expect = {
            'default-src': ["'none'"],
            'object-src': ["'none'"],
            'base-uri': ["'self'"],
            'form-action': ["'none'"],
            'font-src': ["'self'"],
        }
        for k, v in expect.items():
            if d.get(k) != v:
                print('FAIL: %s CSP %s = %r (se esperaba %r)' % (rel, k, d.get(k), v))
                fails += 1
        img = d.get('img-src') or []
        if "'self'" not in img or 'data:' not in img:
            print('FAIL: %s CSP img-src debe incluir \'self\' y data: (favicon) — tiene %r' % (rel, img))
            fails += 1
        if 'frame-ancestors' in d:
            print('FAIL: %s CSP declara frame-ancestors (en <meta> se ignora: promesa muerta)' % rel)
            fails += 1

        # 4-5. hashes derivados del HTML: ni de sobra ni de falta
        for directive, tag in (('script-src', 'script'), ('style-src', 'style')):
            got = d.get(directive)
            if got is None:
                print('FAIL: %s CSP sin %s' % (rel, directive))
                fails += 1
                continue
            if "'self'" not in got:
                print('FAIL: %s CSP %s sin \'self\'' % (rel, directive))
                fails += 1
            want = inline_digests(html, tag)
            have = sorted(t for t in got if HASH_RE.match(t))
            if sorted(want) != have:
                print('FAIL: %s CSP %s hashes %r != inline %s del HTML %r' % (
                    rel, directive, have, tag, sorted(want)))
                fails += 1
            stray = [t for t in got if t not in ("'self'",) and not HASH_RE.match(t)]
            if stray:
                print('FAIL: %s CSP %s con tokens inesperados: %r' % (rel, directive, stray))
                fails += 1

        # 6. connect-src / media-src: 'self' + content store, y nada más
        for directive in ('connect-src', 'media-src'):
            got = d.get(directive)
            if got is None:
                print('FAIL: %s CSP sin %s' % (rel, directive))
                fails += 1
                continue
            if sorted(got) != sorted(["'self'", content]):
                print('FAIL: %s CSP %s = %r (se esperaba \'self\' + %s)' % (rel, directive, got, content))
                fails += 1

        # 7. lista cerrada: ningún origen fuera de 'self' / data: / content store
        allowed = {"'self'", "'none'", 'data:', content}
        for k, v in d.items():
            for t in v:
                if t in allowed or HASH_RE.match(t):
                    continue
                print('FAIL: %s CSP origen fuera de la lista cerrada en %s: %r' % (rel, k, t))
                fails += 1

    if fails:
        print('validate-csp: FALLO (%d)' % fails)
        return 1
    print('validate-csp: OK (%d páginas con CSP en meta, hashes derivados del HTML, lista cerrada)' % len(page_files()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
