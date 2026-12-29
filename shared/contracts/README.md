# shared/contracts/ — Schemas JSON

Estado de cada schema: activo (usado por un validador) o aspiracional
(describe estructura futura, aún no usada).

| Schema | Estado | Uso |
|---|---|---|
| `config.schema.json` | ✅ Activo | `validate-contracts.py` — `config.json` (shell + micros) |
| `health.schema.json` | ✅ Activo | `validate-contracts.py` — `micros/*/health.json` |
| `index.schema.json` | ✅ Activo | `validate-contracts.py` — `index.json` raíz |
| `metadata.schema.json` | 🟡 Aspiracional | Metadata de álbum (con `hashes`). Hoy `metadata.json` es de nivel build (sin `album_id` ni `hashes`). Se usará cuando el pipeline F2.1 publique audio real. |
| `manifest.schema.json` | 🟡 Aspiracional | Manifest por álbum (un archivo por álbum). Hoy `data/index.json` es un índice agregado con `series[]`/`albums[]` anidados. Se usará cuando F2.1 genere manifests individuales. |
| `timeline.schema.json` | 🟡 Aspiracional | Documenta la estructura del `timeline[]` embebido en los `EXAMPLE-*.md`. El validador `validate_timeline.py` usa regex sobre el texto, no carga este schema. Refactor pendiente. |
| `preaching-timeline.schema.json` | 🟡 Aspiracional | Ídem, específico de preaching. |

## Notas

- Los schemas **activos** se validan en CI con `validate-contracts.py`.
- Los schemas **aspiracionales** son documentación de la estructura futura.
  No se validan hoy porque la estructura que describen no existe todavía
  (o porque el validador usa otra técnica). No eliminarlos: son referencia
  para el pipeline F2.1 y para el refactor pendiente del validador de timelines.

## Acoplamiento conocido

Los schemas `health.schema.json`, `metadata.schema.json`, `manifest.schema.json`
y el regex de `validate-manifest.sh` hardcodean los 4 micros actuales
(`ritmo-worship`, `ritmo-preaching`, `ritmo-meditation`, `ritmo-study`).
Si se añade un 5º micro, hay que actualizar los 4 lugares. Mejora futura:
extraer la lista a un solo archivo (p. ej. `shared/contracts/micros.json`).
