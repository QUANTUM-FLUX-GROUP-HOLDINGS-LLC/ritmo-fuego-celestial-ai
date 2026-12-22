# ADR 0006 — Pipeline mixto JS + Python (orquestación JS, watermark/R2 en Python)

- **Estado:** Aceptado
- **Fecha:** 2026-12-21
- **Decisores:** Mantenedor + Quantum Flux Group Holdings LLC
- **Impacto:** Repo pipeline (`ritmo-fuego-celestial-ai-pipeline`), workflows de publicación
- **Relacionado:** ADR 0002 (AudioSeal), ADR 0003 (C2PA), ROADMAP F2.4, VISION §3.3

---

## 1. Contexto

El pipeline de generación vive en el repo privado `ritmo-fuego-celestial-ai-pipeline`
(F1.3). Durante F2.0 se implementaron piezas en **dos runtimes**:

- **JS/Node**: orquestación, generación de metadata, `track-state.js` (resumibilidad),
  tests de contrato Node.
- **Python**: `audio/watermark.py` (AudioSeal/torch), `audio/c2pa.py`,
  `audio/derive.py`, `shared/r2_upload.py` (boto3), tests de audio con
  `pytest`.

La razón es técnica: **AudioSeal es runtime Python/torch** (ADR 0002) y no
existe port Node estable; `boto3` es el SDK maduro de R2. El resto del
pipeline (orquestación, manifests, estado por track) se escribió en JS
por coherencia con el repo público (sin build, sin framework).

## 2. Decisión

Se acepta el **pipeline mixto JS + Python** con las siguientes reglas:

1. **Frontera = contrato stdin/stdout** entre JS y Python. Los scripts
   Python se invocan como subproceso desde Node (`child_process.spawn`),
   reciben JSON por stdin y devuelven JSON por stdout. Nada de imports
   cruzados ni de estado compartido en memoria.
2. **Responsabilidades cerradas:**
   - **JS**: `generate*.js` (orquestación), `compute-hashes.js`,
     `generate-metadata.js`, `validate-text.js`, `trim-changelog.js`,
     `track-state.js` (SQLite/D1), tests Node.
   - **Python**: `audio/watermark.py` (fail-closed, ADR 0002),
     `audio/c2pa.py` (fail-open, ADR 0003), `audio/derive.py`
     (preview/instrumental del master marcado), `shared/r2_upload.py`,
     tests de audio (`pytest`).
3. **Fail-closed del watermark** (ADR 0002) se mantiene: si
   `watermark.py` falla, el track no se publica. El orquestador JS
   propaga el exit code y aborta el workflow.
4. **Telemetría de versiones** (torch, torchaudio, torchcodec, audioseal)
   se imprime en el workflow para trazabilidad (lección de S38: el techo
   `torch<2.16` nació de una deriva de dependencias).
5. **Benchmark de peor caso** (F2.0): `tests/audio/test_benchmark_40min.py`
   corre en el workflow activo; el timeout de 90 min de preaching se
   compromete solo tras medir.

## 3. Consecuencias

- **Positivas:** cada runtime usa su ecosistema maduro (torch para
  watermark, boto3 para R2, Node para orquestación); el contrato
  stdin/stdout es testeable y aislado; el repo público no se contamina
  (solo consume metadata).
- **Negativas:** dos toolchains en CI (Node + Python); el contrato
  stdin/stdout hay que documentarlo y testearlo en ambos lados; el
  `package.json` del pipeline (pendiente, F1.3) convivirá con
  `pytest.ini`.
- **Revisión:** si AudioSeal publica un port Node estable, o si el
  pipeline migra a un servidor propio (F6.3), revisar la frontera.

## 4. Alternativas consideradas

| Opción | Problema |
|---|---|
| Todo JS (watermark en Node) | AudioSeal no tiene port Node estable; torch es Python |
| Todo Python | El repo público es JS; duplicar tooling de manifests/estado |
| Microservicio HTTP interno | Complejidad operativa innecesaria en MVP (GitHub Actions) |

---

**Referencias:** ADR 0002, ADR 0003, ROADMAP F2.4, VISION §3.3, `pipeline/README-pipeline.md`.
