#!/usr/bin/env python3
# test_audit_exports.py — Tests de nacimiento del orfanato en vivo (Serie S29).
# Batería del injerto audit_exports() en audit-catalog.py: escenas M1-M8 del
# espejo 4B (v3 8/8), ahora ciudadanos de la casa con fixtures propios y
# prefijos derivados del micro (lección S27: cero literales hardcodeados).
# Uso: python3 shared/tooling/tests/test_audit_exports.py

import json
import os
import subprocess
import sys
import tempfile
import unittest
import datetime

# VACUNA cadáver №8: la raíz NO se cuenta a ojo — se sube hasta hallar al juez.
REPO = os.path.abspath(__file__)
JUDGE = os.path.join('shared', 'tooling', 'scripts', 'audit-catalog.py')
while not os.path.isfile(os.path.join(REPO, JUDGE)):
    REPO = os.path.dirname(REPO)
    if REPO == '/' or len(REPO) < 4:
        raise RuntimeError('raíz del repo no hallada subiendo desde %s' % __file__)
AUDIT = os.path.join(REPO, JUDGE)


class TestAuditExports(unittest.TestCase):

    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix='s29-test-exports-')
        # VACUNA №8-b: los ids vivos se LEEN del catálogo real, nunca se recuerdan.
        import json
        with open(os.path.join(REPO, 'micros', 'ritmo-worship', 'data', 'index.json')) as fh:
            cat = json.load(fh)
        self.live = [t['track_id'] for a in cat['albums'] for t in a['tracks']][:2]
        self.assertTrue(len(self.live) == 2 and all(self.live),
                        'catálogo sin ids vivos: %r' % self.live)
        self.now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        self.assertTrue(os.path.isfile(AUDIT), 'juez no hallado en %s' % AUDIT)

    def fx(self, name, obj):
        with open(os.path.join(self.dir, name), 'w') as fh:
            json.dump(obj, fh, indent=2)

    def run_audit(self, *args):
        p = subprocess.run([sys.executable, AUDIT] + list(args),
                           capture_output=True, text=True, cwd=REPO)
        return p.returncode, p.stdout + p.stderr

    def test_m1_paqBueno_cantaVivos(self):
        self.fx('rfc-worship-storage-2026-12-11-A.json',
                {'micro': 'ritmo-worship', 'exported_at': self.now,
                 'favorites': self.live, 'ui_lang': 'es'})
        rc, out = self.run_audit('--exports', self.dir, 'ritmo-worship')
        self.assertIn('2 vivos - 0 huerfano(s)', out)

    def test_m2_huerfano_es_NOTA_y_no_mata_rc(self):
        self.fx('rfc-worship-storage-2026-12-11-B.json',
                {'micro': 'ritmo-worship', 'exported_at': self.now,
                 'favorites': [self.live[0], 'inventado-999'], 'ui_lang': None})
        rc, out = self.run_audit('--exports', self.dir, 'ritmo-worship')
        self.assertIn('HUERFANO', out)
        self.assertIn('inventado-999', out)
        self.assertEqual(rc, 0)

    def test_m3_favorites_ausente_FALLA(self):
        self.fx('rfc-worship-storage-2026-12-11-C.json',
                {'micro': 'ritmo-worship', 'exported_at': self.now, 'ui_lang': 'es'})
        rc, out = self.run_audit('--exports', self.dir, 'ritmo-worship')
        self.assertIn('favorites ausente', out)
        self.assertEqual(rc, 1)

    def test_m4_micro_ajeno_FALLA(self):
        self.fx('rfc-worship-storage-2026-12-11-D.json',
                {'micro': 'ritmo-preaching', 'exported_at': self.now,
                 'favorites': self.live, 'ui_lang': 'es'})
        rc, out = self.run_audit('--exports', self.dir, 'ritmo-worship')
        self.assertIn('otra casa', out)
        self.assertEqual(rc, 1)

    def test_m5_iso_falso_FALLA(self):
        self.fx('rfc-worship-storage-2026-12-11-E.json',
                {'micro': 'ritmo-worship', 'exported_at': 'ayer',
                 'favorites': self.live, 'ui_lang': 'es'})
        rc, out = self.run_audit('--exports', self.dir, 'ritmo-worship')
        self.assertIn('no es ISO legitimo', out)
        self.assertEqual(rc, 1)

    def test_m6_vacio_denunciado_rc_limpio(self):
        self.fx('rfc-worship-storage-2026-12-11-F.json',
                {'micro': 'ritmo-worship', 'exported_at': self.now,
                 'favorites': [], 'ui_lang': None})
        rc, out = self.run_audit('--exports', self.dir, 'ritmo-worship')
        self.assertIn('vacio denunciado', out)
        self.assertEqual(rc, 0)

    def test_m7_sin_canal_denuncia_rc_cero(self):
        rc, out = self.run_audit('--exports', os.path.join(self.dir, 'noexiste'), 'ritmo-worship')
        self.assertIn('sin canal de exports', out)
        self.assertEqual(rc, 0)

    def test_m8_tres_mentiras_paran_stage(self):
        for n, obj in (
            ('C', {'micro': 'ritmo-worship', 'exported_at': self.now, 'ui_lang': 'es'}),
            ('D', {'micro': 'ritmo-preaching', 'exported_at': self.now,
                   'favorites': self.live, 'ui_lang': 'es'}),
            ('E', {'micro': 'ritmo-worship', 'exported_at': 'ayer',
                   'favorites': self.live, 'ui_lang': 'es'})):
            self.fx('rfc-worship-storage-2026-12-11-%s.json' % n, obj)
        rc, out = self.run_audit('--exports', self.dir, 'ritmo-worship')
        self.assertEqual(rc, 1)

    def test_m9_default_del_repo_resuelto(self):
        # Tierra nueva bajo decreto (Ambos): default shared/audit/exports/.
        rc, out = self.run_audit('ritmo-worship')
        self.assertIn('favoritos', out)  # la auditoría S13 sigue viva y canta


if __name__ == '__main__':
    unittest.main()
