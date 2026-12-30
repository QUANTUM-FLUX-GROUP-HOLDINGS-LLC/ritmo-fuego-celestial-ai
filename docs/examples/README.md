# docs/examples/ — Ejemplos aprobados

43 archivos `EXAMPLE-*-APPROVED.md`, uno por pieza aprobada de cada vertical.

## Convención de nombres

`EXAMPLE-<VERTICAL>-<DETALLE>-APPROVED.md`

| Vertical | Prefijo | Ejemplos |
|---|---|---|
| Worship | `EXAMPLE-WORSHIP-` | `EXAMPLE-WORSHIP-APPROVED.md`, `EXAMPLE-WORSHIP-ENGLISH-POP-APPROVED.md` |
| Preaching | `EXAMPLE-PREACHING-` | `EXAMPLE-PREACHING-APPROVED.md`, `EXAMPLE-PREACHING-JOB-40MIN-APPROVED.md` |
| Meditation | `EXAMPLE-MEDITATION-` | `EXAMPLE-MEDITATION-APPROVED.md`, `EXAMPLE-MEDITATION-CHILDREN-APPROVED.md` |
| Study | `EXAMPLE-STUDY-` | `EXAMPLE-STUDY-ROMANOS-01-APPROVED.md`, `EXAMPLE-STUDY-ROMANS-01-ENGLISH-APPROVED.md` |

## Detalle por vertical

### Study — convención especial (ROMANOS vs ROMANS)

La serie Romanos existe en 2 formatos de nombre:

- **Español:** `EXAMPLE-STUDY-ROMANOS-NN-APPROVED.md` (8 archivos, NN = 01-08)
- **Otros idiomas:** `EXAMPLE-STUDY-ROMANS-NN-<IDIOMA>-APPROVED.md` (15 archivos: EN, PT, ZH, HI; NN = 01-08)

**Regla:** el nombre del libro en el idioma del archivo.
- Español: `ROMANOS` (nombre en español)
- Otros idiomas: `ROMANS` (nombre en inglés, aunque el archivo sea pt/zh/hi)

Esta convención es histórica y se preserva por consistencia.

## Cobertura

| Vertical | Total |
|---|---|
| Worship | 6 |
| Preaching | 5 |
| Meditation | 9 |
| Study | 23 |
| **Total** | **43** |

## Validación

`EXAMPLES-INDEX.md` (raíz del repo) se genera con `docs/scripts/rebuild-examples-index.sh`.
El workflow `validate-examples-index.yml` comprueba en CI que el índice está sincronizado con `docs/examples/`.

**No editar `EXAMPLES-INDEX.md` a mano.** Si añades un `EXAMPLE-*.md`, ejecuta:

    ./docs/scripts/rebuild-examples-index.sh
    git add EXAMPLES-INDEX.md
    git commit -m "docs(examples): rebuild EXAMPLES-INDEX"
