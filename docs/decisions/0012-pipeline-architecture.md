# ADR 0012 — Arquitectura del backend (pipeline)

- **Estado:** accepted
- **Fecha:** 2026-12-31
- **Sesión:** SESSION-2026-12-31-05
- **Ámbito:** pipeline (privado) + público (ADR)

## Contexto

El backend (repo `ritmo-fuego-celestial-ai-pipeline`) tiene código y workflows funcionales (F2.1/F2.2/F2.3), pero su arquitectura no estaba documentada en un documento canónico único: estaba repartida entre `README.md`, `REPO-MAP.md`, `PIPELINE-OPS.md` y `pipeline/README-pipeline.md`. Faltaba un contrato explícito de datos, de interfaz JS↔Python, de políticas fail-closed/fail-open, de resumibilidad y de observabilidad.

## Decisión

1. **Documento canónico de arquitectura del backend:** `docs/ARCHITECTURE.md` en el pipeline. Cubre visión de conjunto, contratos de datos (`metadata.json`, `index.json`, `health.json`, `track-state`, `lyrics.json`, `timeline.json`), interfaz JS↔Python (stdin/stdout, ADR 0006), fail-closed/fail-open, resumibilidad/idempotencia, observabilidad y orquestación de publish.
2. **Documento canónico de diseño visual del pipeline:** `docs/DESIGN-VISUAL.md` en el pipeline. Paletas y medidas en `pipeline/config/brand.json` (fuente de verdad para el código); `BRAND.md` (público) sigue siendo canónico de marca. `DESIGN-VISUAL.md` es canónico de artefactos (portada, vídeo, letras, timeline).
3. **Reparto de repos:** pipeline = backend (generación, audio, C2PA, R2, workflows publish); público = frontend + ROADMAP + ADRs + BRAND + runbooks de despliegue + sync; staging = maestro (i18n-staging, `verify-signatures.py`, sync, healthcheck).
4. **Duplicación de workflows `publish-*`:** se mantiene por ahora (3 workflows casi idénticos, distinto timeout/input/artefacto). Se reevaluará si aparece un 4º micro (`study`, F2.4) o si los cambios se vuelven frecuentes. No se refactoriza en esta sesión.
5. **Paletas fuera del código:** `pipeline/config/brand.json` es la fuente de verdad de paletas, tipografía, medidas de portada y watermark. `generate-image.js` lo lee con fallback embebido (tests aislados).

## Consecuencias

- **Positivas:** arquitectura del backend en un solo documento canónico; contratos de datos explícitos; paletas configurables sin tocar código; decisión de duplicación de workflows documentada (no deuda silenciosa).
- **Negativas / coste:** dos documentos nuevos que mantener (`ARCHITECTURE.md`, `DESIGN-VISUAL.md`) y un `brand.json` que sincronizar con `BRAND.md` si cambia la marca.
- **Regla de canonicidad:** cambio de arquitectura → actualizar `ARCHITECTURE.md` + este ADR; cambio de marca → `BRAND.md` (público) + `brand.json` + `DESIGN-VISUAL.md` (pipeline) en la misma sesión.

## Alternativas consideradas

- **No documentar y seguir con README/REPO-MAP/PIPELINE-OPS:** rechazado; la información estaba dispersa y no había contrato de datos único.
- **Refactorizar los 3 `publish-*` a un reusable workflow ahora:** rechazado; coste de matrices/inputs sin ahorro real con 3 workflows poco frecuentes. Se reevalúa con `study`.
- **Dejar las paletas en `generate-image.js`:** rechazado; impedía cambiar la marca sin tocar código y rompía la coherencia con `watermark.json`/`c2pa.json`/`derive.json`.
- **Unificar `BRAND.md` y `DESIGN-VISUAL.md` en un solo documento:** rechazado; marca (público) y artefactos (pipeline) son ámbitos distintos con dueños distintos.

## Referencias

- `docs/ARCHITECTURE.md` (pipeline)
- `docs/DESIGN-VISUAL.md` (pipeline)
- `pipeline/config/brand.json` (pipeline)
- ADR 0002 (AudioSeal fail-closed), ADR 0003 (C2PA fail-open), ADR 0006 (pipeline mixto JS/Python), ADR 0009 (R2)
- `BRAND.md` (público)
