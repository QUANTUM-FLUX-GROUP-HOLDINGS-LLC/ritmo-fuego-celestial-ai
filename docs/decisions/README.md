# docs/decisions/ — Architecture Decision Records (ADRs)

Registro de decisiones arquitectónicas del proyecto. Cada ADR documenta
contexto, decisión, consecuencias y alternativas consideradas.

## Índice

| # | Título | Fecha | Estado |
|---|---|---|---|
| [0001](0001-micros-por-vertical.md) | Micros por vertical + Shell con régimen propio | 2026-11-23 | Aceptado |
| [0002](0002-audioseal-python.md) | Watermarking forense con AudioSeal en paso Python dedicado | 2026-11-22 | Aceptado |
| [0003](0003-c2pa-content-credentials.md) | C2PA Content Credentials como capa de transparencia operativa | 2026-11-23 | Aceptado (impl. 2026-12-28) |
| [0004](0004-study-vertical.md) | Cuarta vertical: `ritmo-study` (Estudio Teológico + Audio Bíblico) | 2026-11-24 | Aceptado |
| [0005](0005-multi-repo-i18n-governance.md) | Gobernanza multi-repo de i18n: fronteras por repositorio y doble firma técnica | 2026-11-24 | Aceptado |
| [0006](0006-pipeline-mixto-js-python.md) | Pipeline mixto JS + Python (orquestación JS, watermark/R2 en Python) | 2026-12-21 | Aceptado |
| [0007](0007-analitica-privacy-first.md) | Analítica privacy-first: Plausible (default) con escape a PostHog | 2026-12-21 | Aceptado |
| [0008](0008-no-locize-git-pr.md) | No usar Locize: Git + PR como TMS | 2026-12-28 | Aceptado |
| [0009](0009-r2-content-store.md) | Cloudflare R2 como content store | 2026-11-24 | Aceptado |
| [0010](0010-github-pages-hosting.md) | GitHub Pages como hosting de la shell y los micros | 2026-11-22 | Aceptado |
| [0011](0011-csp-lista-cerrada.md) | Content-Security-Policy de lista cerrada | 2026-12-21 | Aceptado |
| [0012](0012-pipeline-architecture.md) | Arquitectura del backend (pipeline) | 2026-12-31 | Aceptado |

## Cómo crear un ADR nuevo

1. Copiar `0000-template.md` a `NNNN-titulo-en-kebab-case.md` (NNNN = siguiente número).
2. Llenar: Contexto, Decisión, Consecuencias, Alternativas consideradas.
3. Estado inicial: `Propuesto`. Al aprobarse: `Aceptado`.
4. Actualizar este README con la nueva fila.
5. Referenciar en el ADR los ADRs relacionados.

## Convenciones

- **Estado:** `Propuesto` | `Aceptado` | `Superseded por ADR NNNN` | `Deprecado`.
- **Enmiendas:** si un ADR cambia, añadir una sección `## Enmienda YYYY-MM-DD` al final (no reescribir el ADR original). Ver ADR 0003.
- **Formato:** seguir `0000-template.md`.
