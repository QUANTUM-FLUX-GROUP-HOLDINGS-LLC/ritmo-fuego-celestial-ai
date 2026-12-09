#!/usr/bin/env python3
# test_validate_timeline.py — Tests de contrato del validador v1.1.0 (Serie B07, item 4)
## Ritmo Fuego Celestial AI
#
# Versión: 1.0.0 · Última actualización: 2026-12-06
# Hogar: docs/scripts/test_validate_timeline.py
# Contrato bajo prueba: docs/scripts/validate_timeline.py v1.3.0
# Especificación: docs/scripts/VALIDATOR-V1.1-MEDITATION-EVIDENCE.md (criterios 1-7)
#
# Ejecutar: python3 docs/scripts/test_validate_timeline.py
#           (o: python3 -m unittest discover -s docs/scripts -p "test_*.py")
#
# Batería negativa comiteada — el validador vivía verde contra el corpus pero
# sin tests negativos que demostraran que los FAIL fallan (cola B06 §8 item 4).

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "validate_timeline.py"
REPO = Path(__file__).resolve().parents[2]
EXAMPLES = REPO / "docs" / "examples"

# ── Fixture meditation: el dialecto base (0:00→05:00, quiet=229, ratio 0.76) ──
# Derivado de EXAMPLE-MEDITATION-APPROVED.md tras los parches B07 de ratio.

TL_EVENTS = [
    ("00:00", "fade_in", None, 5),
    ("00:05", "voice", "Respira profundo.", 8),
    ("00:13", "voice", "Hoy vamos a descansar.", 5),
    ("00:18", "silence", None, 5),
    ("00:23", "scripture", "Salmo 4:8.", 15),
    ("00:38", "silence", None, 30),
    ("01:08", "reflection", "¿Qué te quita la paz?", 5),
    ("01:13", "silence", None, 10),
    ("01:23", "voice", "Suéltalo.", 5),
    ("01:28", "silence", None, 40),
    ("02:08", "scripture", "Isaías 41:10.", 15),
    ("02:23", "silence", None, 40),
    ("03:03", "reflection", "Descansa.", 5),
    ("03:08", "silence", None, 10),
    ("03:18", "voice", "No estás solo.", 3),
    ("03:21", "silence", None, 60),
    ("04:21", "voice", "Duerme en paz.", 5),
    ("04:26", "silence", None, 24),
    ("04:50", "fade_out", None, 10),
    ("05:00", "end", None, None),
]

CHAPTERS = [
    ("Intro", "00:00"),
    ("Versículo 1", "00:23"),
    ("Reflexión 1", "01:08"),
    ("Versículo 2", "02:08"),
    ("Reflexión 2", "03:03"),
    ("Cierre", "04:21"),
]


def ev_line(ts, typ, text, dur=None):
    parts = ['"timestamp": "%s"' % ts, '"type": "%s"' % typ]
    if text is not None:
        parts.append('"text": "%s"' % text)
    if dur is not None:
        parts.append('"duration_sec": %d' % dur)
    return "        { %s }" % ", ".join(parts)


def meditation_md(duration_sec=300, silence_ratio=0.76, events=None,
                  chapters=None, trailing_newline=True):
    """Documento meditation sintético conforme al dialecto del corpus."""
    evs = list(TL_EVENTS) if events is None else events
    chs = list(CHAPTERS) if chapters is None else chapters
    lines = [
        "# SYNTHETIC-MEDITATION.md",
        "## Ritmo Fuego Celestial AI",
        "",
        "    {",
        '      "meditation_id": "synthetic-001",',
        '      "duration_sec": %d,' % duration_sec,
        '      "silence_ratio": %s,' % silence_ratio,
        '      "fade_out_sec": 10,',
        '      "timeline": [',
    ]
    lines += [ev_line(*e) for e in evs]
    lines += [
        "      ],",
        '      "chapters": [',
    ]
    for title, ts in chs:
        lines.append('        { "title": "%s", "timestamp": "%s" }' % (title, ts))
    lines += ["      ]", "    }", ""]
    if not trailing_newline:
        lines = lines[:-1]
    return "\n".join(lines)


def run_validator(tmp, content, mode="meditation"):
    p = Path(tmp) / "synthetic.md"
    p.write_text(content, encoding="utf-8")
    cmd = [sys.executable, str(SCRIPT), str(p)]
    if mode:
        cmd += ["--mode", mode]
    return subprocess.run(cmd, capture_output=True, text=True)


class MeditationPositives(unittest.TestCase):

    def test_canonical_ok(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, meditation_md())
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("OK: meditation contiguo 0:00->05:00 (20 eventos, 6 capítulos)", r.stdout)

    def test_auto_detect_sin_mode(self):
        """timeline[] de reloj => meditation, sin --mode explícito (criterio 1)."""
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, meditation_md(), mode=None)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("OK: meditation", r.stdout)


class MeditationNegatives(unittest.TestCase):
    """Los tres casos de la cola B06 §8 item 4 + bordes del contrato."""

    def _fail(self, content, needle):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, content)
            self.assertEqual(r.returncode, 1, "esperaba FAIL, obtuve exit 0: %s" % r.stdout)
            self.assertIn(needle, r.stdout)

    def test_sin_terminador_end(self):
        """El último evento debe ser `end` — reemplazo por fade_out prolongado."""
        evs = [e for e in TL_EVENTS if e[1] != "end"]
        evs[-1] = ("04:50", "fade_out", None, 10)
        self._fail(meditation_md(events=evs), "el último evento no es el terminador")

    def test_hueco_de_reloj(self):
        """Reloj no contiguo: hueco entre eventos."""
        evs = []
        for e in TL_EVENTS:
            evs.append(("00:00", "fade_in", None, 5) if e[1] == "fade_in" else e)
        # desplazo el segundo evento 5 s hacia adelante: hueco en evento 1
        evs[1] = ("00:10", "voice", "Respira profundo.", 8)
        self._fail(meditation_md(events=evs), "hueco en evento 1")

    def test_solape(self):
        """Reloj no contiguo: solape entre eventos."""
        evs = list(TL_EVENTS)
        evs[1] = ("00:03", "voice", "Respira profundo.", 8)
        self._fail(meditation_md(events=evs), "solape en evento 1")

    def test_end_no_cierra_en_duration_sec(self):
        """end cierra en 305 pero duration_sec es 300."""
        evs = list(TL_EVENTS)
        evs[-1] = ("05:05", "end", None, None)
        self._fail(meditation_md(events=evs), 'el "end" cierra en 305')

    def test_silencio_menor_50_del_tiempo(self):
        """Regla dura del schema: silencio+fade_out < 50% del TIEMPO real."""
        loud = [
            ("00:00", "fade_in", None, 5),
            ("00:05", "voice", "Habla casi todo el track.", 290),
            ("04:55", "fade_out", None, 5),
            ("05:00", "end", None, None),
        ]
        self._fail(meditation_md(events=loud, silence_ratio=0.2), "< 50%")

    def test_duracion_intermedia_faltante(self):
        """Evento con text pero sin duration_sec en mitad del timeline."""
        evs = list(TL_EVENTS)
        evs[1] = ("00:05", "voice", "Sin duración.")
        self._fail(meditation_md(events=evs), "sin duration_sec y no es el terminador")

    def test_reloj_invalido(self):
        """MM:SS estricto: '00:60' no es un segundo válido."""
        evs = list(TL_EVENTS)
        evs[3] = ("00:60", "silence", None, 5)
        self._fail(meditation_md(events=evs), "timestamp de reloj inválido")

    def test_capitulo_no_coincide_con_evento(self):
        """Chapter cuyo timestamp no es inicio de ningún evento."""
        chs = list(CHAPTERS)
        chs[1] = ("Versículo 1", "00:25")
        self._fail(meditation_md(chapters=chs), "no coincide con el inicio de ningún evento")


class MeditationNotasPorDecreto(unittest.TestCase):

    def test_ratio_mentiroso_es_nota_no_fail(self):
        """Decreto B06 §1(d): ratio declarado divergente => NOTA, exit 0.

        La autoridad es el tiempo real del timeline, no la metadata declarativa.
        El validador NO debe bloquear el ejemplo por un ratio aproximado.
        """
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, meditation_md(silence_ratio=0.6))
            self.assertEqual(r.returncode, 0, "ratio mentiroso NO debe bloquear (decreto B06): %s" % r.stdout)
            self.assertIn("NOTA: silence_ratio declarado 0.6", r.stdout)

    def test_ratio_exacto_sin_nota(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, meditation_md(silence_ratio=0.76))
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertNotIn("NOTA", r.stdout)


class CorpusRealRegression(unittest.TestCase):
    """Locks de regresión: el corpus comiteado debe seguir verde.

    Lista EXPLÍCITA incluyendo al base sin sufijo — el glob
    MEDITATION-*-APPROVED lo excluye y esa trampa ya costó un "8/9" erróneo
    en el acta B06 (errata confesada en B07).
    """

    MEDITATION_FILES = [
        "EXAMPLE-MEDITATION-APPROVED.md",
        "EXAMPLE-MEDITATION-ARABIC-APPROVED.md",
        "EXAMPLE-MEDITATION-CHILDREN-APPROVED.md",
        "EXAMPLE-MEDITATION-ENGLISH-APPROVED.md",
        "EXAMPLE-MEDITATION-HINDI-APPROVED.md",
        "EXAMPLE-MEDITATION-MANDARIN-APPROVED.md",
        "EXAMPLE-MEDITATION-MORNING-APPROVED.md",
        "EXAMPLE-MEDITATION-PORTUGUESE-APPROVED.md",
        "EXAMPLE-MEDITATION-TEEN-APPROVED.md",
    ]

    def test_corpus_meditation_9_de_9_sin_nota(self):
        for name in self.MEDITATION_FILES:
            with self.subTest(name):
                r = subprocess.run(
                    [sys.executable, str(SCRIPT), str(EXAMPLES / name)],
                    capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, "%s: %s" % (name, r.stdout + r.stderr))
                self.assertIn("OK: meditation", r.stdout)
                self.assertNotIn("NOTA", r.stdout, "%s: la NOTA de ratio debía estar extinta tras B07" % name)

    def test_corpus_study_10_de_10(self):
        studies = sorted(EXAMPLES.glob("EXAMPLE-STUDY-*-APPROVED.md"))
        self.assertEqual(len(studies), 10, "corpus study esperaba 10 archivos (Serie B16: +es study-romanos-06), hay %d" % len(studies))
        for p in studies:
            with self.subTest(p.name):
                r = subprocess.run([sys.executable, str(SCRIPT), str(p)],
                                   capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, "%s: %s" % (p.name, r.stdout + r.stderr))


class StudyNegatives(unittest.TestCase):

    STUDY_MD = """# SYNTHETIC-STUDY.md
## Ritmo Fuego Celestial AI

## Secciones

| Sección | inicio | fin | duración |
|---|---|---|---|
| Intro | 0 | 60 | 60 |
| Desarrollo | 70 | 600 | 530 |
| Cierre | 600 | 900 | 300 |

## Timeline JSON

    {
      "duration_sec": 900,
      "events": [
        { "timestamp": 0, "type": "section", "text": "Intro" },
        { "timestamp": 70, "type": "section", "text": "Desarrollo" },
        { "timestamp": 600, "type": "section", "text": "Cierre" }
      ],
      "chapters": [
        { "timestamp": 0, "text": "Cap 1" },
        { "timestamp": 70, "text": "Cap 2" }
      ]
    }
"""

    def test_hueco_entre_secciones(self):
        """Tabla study con hueco 60→70: FAIL binario."""
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, self.STUDY_MD, mode="study")
            self.assertEqual(r.returncode, 1, "esperaba FAIL, obtuve exit 0: %s" % r.stdout)
            self.assertIn("hueco entre secciones 1-2", r.stdout)




# ════════════════════════════════════════════════════════════════
# Serie B08 — dialecto worship (criterios W1-W5, VALIDATOR-V1.2-WORSHIP-EVIDENCE.md)
# ════════════════════════════════════════════════════════════════

W_SECTIONS = [
    ("intro", 0, 8, ""),
    ("verse", 8, 40, "Letra del verso."),
    ("chorus", 40, 72, "Coro con texto."),
    ("outro", 72, 180, "Fade."),
]


def sec_line(typ, start, end, text):
    return ('        {\n          "type": "%s",\n          "start_sec": %d,\n'
            '          "end_sec": %d,\n          "text": "%s"\n        }'
            % (typ, start, end, text))


def worship_md(sections=None, meta_duration=180, tl_duration=180):
    """Documento worship sintético conforme al dialecto del corpus (§3 worship)."""
    secs = list(W_SECTIONS) if sections is None else sections
    lines = [
        "# SYNTHETIC-WORSHIP.md",
        "## Ritmo Fuego Celestial AI",
        "",
        "    {",
        '      "track_id": "synthetic-001",',
        '      "duration_sec": %d,' % meta_duration,
        '      "sections": [',
    ]
    lines += [sec_line(*s) for s in secs]
    lines += ["      ],", '      "duration_sec": %d' % tl_duration, "    }", ""]
    return "\n".join(lines)


class WorshipPositives(unittest.TestCase):

    def test_canonical_ok_auto_detect(self):
        """sections[] con type => worship, sin --mode explícito."""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "synthetic.md"
            p.write_text(worship_md(), encoding="utf-8")
            r = subprocess.run([sys.executable, str(SCRIPT), str(p)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("OK: worship contiguo 0->180, 4 secciones", r.stdout)

    def test_explicit_mode_ok(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, worship_md(), mode="worship")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("OK: worship contiguo 0->180", r.stdout)


class WorshipNegatives(unittest.TestCase):

    def _fail(self, content, needle):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, content, mode="worship")
            self.assertEqual(r.returncode, 1, "esperaba FAIL, obtuve exit 0: %s" % r.stdout)
            self.assertIn(needle, r.stdout)

    def test_hueco_entre_secciones(self):
        """W1: intro termina en 8, el verso arranca en 10."""
        secs = [("intro", 0, 8, ""), ("verse", 10, 40, "Letra del verso."),
                ("chorus", 40, 72, "Coro con texto."), ("outro", 72, 180, "Fade.")]
        self._fail(worship_md(sections=secs), "hueco entre secciones 1-2")

    def test_solape_entre_secciones(self):
        """W1: el verso arranca en 6 pisando al intro."""
        secs = [("intro", 0, 8, ""), ("verse", 6, 40, "Letra del verso."),
                ("chorus", 40, 72, "Coro con texto."), ("outro", 72, 180, "Fade.")]
        self._fail(worship_md(sections=secs), "solape entre secciones 1-2")

    def test_cierre_no_cierra_en_duration_sec(self):
        """W2: contiguo pero el outro termina en 170 y duration_sec es 180."""
        secs = [("intro", 0, 8, ""), ("verse", 8, 40, "Letra del verso."),
                ("chorus", 40, 72, "Coro con texto."), ("outro", 72, 170, "Fade.")]
        self._fail(worship_md(sections=secs), "la última sección cierra en 170")

    def test_type_fuera_del_enum(self):
        """W3: 'drop' no es tipo de LYRICS-GUIDELINES §3."""
        secs = [("intro", 0, 8, ""), ("drop", 8, 40, "No existe."),
                ("chorus", 40, 72, "Coro con texto."), ("outro", 72, 180, "Fade.")]
        self._fail(worship_md(sections=secs), 'fuera del enum')

    def test_rango_fuera_2_5_min(self):
        """W4: 100 s rompe el piso de 120 s del checklist worship-v1 §5."""
        secs = [("intro", 0, 8, ""), ("verse", 8, 40, "Letra del verso."),
                ("outro", 40, 100, "Fade.")]
        self._fail(worship_md(sections=secs, meta_duration=100, tl_duration=100),
                    "fuera del rango 2-5 min")

    def test_text_vacio_en_seccion_cantada(self):
        """W5: verse sin letra — sección cantada con text vacío."""
        secs = [("intro", 0, 8, ""), ("verse", 8, 40, ""),
                ("chorus", 40, 72, "Coro con texto."), ("outro", 72, 180, "Fade.")]
        self._fail(worship_md(sections=secs), "cantada pero con text vacío")

    def test_duration_sec_inconsistente(self):
        """duration_sec distinto entre metadata (180) y timeline (190)."""
        self._fail(worship_md(tl_duration=190), "inconsistente entre bloques JSON")


class CorpusWorshipRegression(unittest.TestCase):
    """Lock de regresión: el corpus worship comiteado sigue verde.

    Lista EXPLÍCITA — vacuna anti-trampa-de-glob (errata B06, lección B07):
    ningún patrón de shell cuenta el corpus de esta casa.
    """

    WORSHIP_FILES = [
        "EXAMPLE-WORSHIP-APPROVED.md",
        "EXAMPLE-WORSHIP-ENGLISH-POP-APPROVED.md",
        "EXAMPLE-WORSHIP-ENGLISH-ROCK-APPROVED.md",
        "EXAMPLE-WORSHIP-PORTUGUESE-GOSPEL-APPROVED.md",
        "EXAMPLE-WORSHIP-PORTUGUESE-REVERENTE-APPROVED.md",
        "EXAMPLE-WORSHIP-SPANISH-BALADA-APPROVED.md",
    ]

    def test_corpus_worship_6_de_6(self):
        for name in self.WORSHIP_FILES:
            with self.subTest(name):
                r = subprocess.run(
                    [sys.executable, str(SCRIPT), str(EXAMPLES / name), "--mode", "worship"],
                    capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, "%s: %s" % (name, r.stdout + r.stderr))
                self.assertIn("OK: worship contiguo", r.stdout)




# ── Fixtures y tests del dialecto preaching (v1.3.0) — Serie B09 ──

PR_EVENTS = [
    ("00:00", "voice", "intro", "Gancho y propósito."),
    ("02:00", "voice", "punto_1", "Texto base."),
    ("05:00", "illustration", "punto_1", "Ilustración."),
    ("08:00", "voice", "punto_2", "Segundo punto."),
    ("11:00", "application", "punto_2", "Aplicación."),
    ("13:00", "voice", "conclusion", "Resumen y oración."),
    ("14:30", "cta", "outro", "Disclaimers y CTA."),
]

PR_CHAPTERS = [
    ("Introducción", "00:00"),
    ("Punto 1", "02:00"),
    ("Conclusión", "13:00"),
]

def pr_ev(ts, typ, sec, txt="Texto."):
    return '{ "timestamp": "%s", "type": "%s", "section": "%s", "text": "%s" }' % (ts, typ, sec, txt)

def preaching_md(events=None, chapters=None, duration_sec=900,
                 pid="synthetic-preaching-001", language="es",
                 title="Sermón sintético", wrap_json=True):
    """Documento preaching sintético conforme al dialecto del corpus (B09)."""
    evs = list(PR_EVENTS) if events is None else events
    chs = list(PR_CHAPTERS) if chapters is None else chapters
    doc = [
        "```json",
        "{",
        '  "preaching_id": "%s",' % pid,
        '  "title": "%s",' % title,
        '  "language": "%s",' % language,
        '  "duration_sec": %d,' % duration_sec,
        '  "timeline": [',
    ]
    doc += ["    " + pr_ev(*e) + "," for e in evs[:-1]]
    doc += ["    " + pr_ev(*evs[-1])]
    doc += ["  ],", '  "chapters": [']
    doc += ['    { "title": "%s", "timestamp": "%s" },' % (t, c) for t, c in chs[:-1]]
    doc += ['    { "title": "%s", "timestamp": "%s" }' % chs[-1]]
    doc += ["  ]", "}", "```", ""]
    if not wrap_json:  # P1: documento sin bloque timeline
        return "# SYNTHETIC-PREACHING.md\n## Ritmo Fuego Celestial AI\n\nProsa sin timeline.\n"
    return "# SYNTHETIC-PREACHING.md\n## Ritmo Fuego Celestial AI\n\n" + "\n".join(doc)

class PreachingPositives(unittest.TestCase):
    """Preaching: auto-detección por preaching_id y modo explícito."""

    def test_auto_detect_preaching_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(), mode=None)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("OK: preaching", r.stdout)

    def test_mode_explicito_preaching(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(), mode="preaching")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("OK: preaching", r.stdout)

class PreachingNegatives(unittest.TestCase):
    """Preaching: un negativo por criterio P1-P6 del dialecto."""

    def test_P1_sin_bloque_timeline(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(wrap_json=False), mode="preaching")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("bloque timeline preaching no encontrado", r.stdout + r.stderr)

    def test_P2_reloj_no_creciente(self):
        evs = list(PR_EVENTS)
        evs[3] = ("01:00", "voice", "punto_2", "Regresa el reloj.")
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(events=evs), mode="preaching")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("no creciente", r.stdout + r.stderr)

    def test_P3_section_fuera_de_enum(self):
        evs = list(PR_EVENTS)
        evs[3] = ("08:00", "voice", "ponto_1", "La lesión portuguesa como centinela.")
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(events=evs), mode="preaching")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn('section "ponto_1" fuera del enum', r.stdout + r.stderr)

    def test_P4_duracion_fuera_de_rango(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(duration_sec=500), mode="preaching")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("fuera del rango 600-2700", r.stdout + r.stderr)

    def test_P5_capitulo_desalineado(self):
        chs = [("Introducción", "00:00"), ("Punto 1", "02:30")]
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(chapters=chs), mode="preaching")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("no coincide con el inicio de ningún evento", r.stdout + r.stderr)

    def test_P6_id_viola_pattern(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = run_validator(tmp, preaching_md(pid="Synthetic_001"), mode="preaching")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("preaching_id", r.stdout + r.stderr)
            self.assertIn("pattern", r.stdout + r.stderr)

class PreachingCorpusLock(unittest.TestCase):
    """Lock de regresión: censo 5/5 (ARABIC dentro: expediente B09 cerrado en B10, reloj hallado en su propia prosa)."""

    PR_FILES = [
        "EXAMPLE-PREACHING-JOB-40MIN-APPROVED.md",
        "EXAMPLE-PREACHING-PORTUGUESE-APPROVED.md",
        "EXAMPLE-PREACHING-APPROVED.md",
        "EXAMPLE-PREACHING-CHILDREN-ENGLISH-APPROVED.md",
        "EXAMPLE-PREACHING-ARABIC-APPROVED.md",
    ]

    def test_corpus_preaching_5_de_5(self):
        for name in self.PR_FILES:
            with self.subTest(name):
                r = subprocess.run(
                    [sys.executable, str(SCRIPT), str(EXAMPLES / name), "--mode", "preaching"],
                    capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, "%s: %s" % (name, r.stdout + r.stderr))
                self.assertIn("OK: preaching", r.stdout)

    def test_arabic_expediente_cerrado(self):
        """ARABIC con reloj propio (recenso B10): expediente cerrado, censo 5/5."""
        r = subprocess.run(
            [sys.executable, str(SCRIPT),
             str(EXAMPLES / "EXAMPLE-PREACHING-ARABIC-APPROVED.md"), "--mode", "preaching"],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, "ARABIC con timeline invalido: reabrir el expediente")
        self.assertIn("OK: preaching", r.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
