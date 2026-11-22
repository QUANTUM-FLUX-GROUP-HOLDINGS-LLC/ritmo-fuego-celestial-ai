# micros/ — do NOT create any micros yet (ROADMAP Phase 3)

Future slots:
- `ritmo-musical/`     (worship, 52 genres, dark theme + fire accents)
- `ritmo-sermon/`      (teaching, 20-40 min, warm neutrals)
- `ritmo-meditation/`  (3-7 min contemplative, cool tones)

Before creating the FIRST micro, read and comply with:
- VISION §2.2 internal structure of each micro
- VISION §2.3 prohibitions (micro space)
- VISION §2.6.2 shell↔micro isolation contract (JSON over HTTP only)
- VISION §2.6.4 acceptance criteria that CI will enforce:
  1. Deleting `micros/` does not break the shell.
  2. Deleting the root does not break any micro.
  3. Zero `../` references from a micro (ESLint no-restricted-imports).
  4. The root references a micro only via URLs declared in `index.json`.
  5. All three down -> translated maintenance message, not an error.

When building each micro: register its `health_url` in the root `index.json`.
