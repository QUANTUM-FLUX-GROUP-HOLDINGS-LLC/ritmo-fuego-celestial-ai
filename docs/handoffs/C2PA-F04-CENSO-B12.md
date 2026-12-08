# C2PA-F04-CENSO-B12.md — Censo del checklist F0.4 (ADR 0003 §4): repo-ejecutable vs bloqueado-por-pipeline
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-08
**Serie:** B12 — fila 4 del ledger (decreto B11 §0.4: C2PA reabierto como obra; primera fila = censo)
**Método:** censo en disco y corrida en sesión (`git ls-files`, ficheros leídos, `pytest tests/test_c2pa.py` ejecutado el 2026-12-08 en `ritmo-fuego-celestial-ai-pipeline`). Cero datos de memoria.

---

## 0. Estatuto (heredado, verificado)

- ADR 0003 §4 «Validación requerida antes de aceptar» = checklist **F0.4**, 5 casillas, todas `- [ ]` sin tocar en disco (verificado por lectura del ADR en sesión).
- El pilar 1 del congelamiento murió con la sentencia B10 (`daniel3-fuego-001-es`, cero restos verificados — acta B11 §0.4); el pilar 2 vive: manifests C2PA incrustados en MP3/MP4 **publicados**, no en repo, hasta que exista pipeline que publique.
- Firma bajo **Ritmo Fuego Celestial AI LLC**, jamás la holding (enmienda ADR 0003 2026-12-03 — leída en disco).

## 1. Censo del contrato en el repo pipeline (`ritmo-fuego-celestial-ai-pipeline`)

| Ítem | Estado en disco | Evidencia |
|---|---|---|
| `pipeline/audio/c2pa.py` | Existe; **fail-open** con `c2pa_status` en stdout | leído en sesión |
| `pipeline/config/c2pa.json` | Existe; `signer_entity: "Ritmo Fuego Celestial AI LLC"`, `claim_algorithm: "es256"`; `signing_key_path` y `signing_cert_path` **vacías por diseño** | leído en sesión |
| `pipeline/tests/test_c2pa.py` | Contrato stdin/stdout testeable SIN librería c2pa y SIN claves (fail-open determinista) | leído en sesión |
| Batería c2pa corrida en sesión | **16 passed, 1 skipped** (0.39s) | corrida 2026-12-08 |
| Claves de firma en disco | **No hay** (búsqueda `*.pem`/`*.key`/`*private*`/`secrets*`: cero resultados) — conforme ADR 0003: viven en secrets del runner | buscado en sesión |
| Runbook (`docs/runbook.md` del repo contenido) | **SIN sección de gestión de claves de firma** — las secciones de secrets cubren rotación de leaks (R2 keys, PUBLIC_REPO_TOKEN), no el ciclo de vida del par de firma C2PA | grep en sesión |

## 2. Partición del checklist F0.4 (el censo que funda la reapertura)

**Mitad REPO-EJECUTABLE (se puede avanzar en repo, sin pipeline que publique):**

- [ ] **Casilla 1 (parcial, «Incrustar C2PA en un MP3 de prueba»):** *repo-ejecutable en su preparación* — un MP3 de prueba local (no publicado) + lib oficial + par de claves de prueba permite completar la evidencia sin tocar producción. Prerrequisitos censados: lib `c2pa` instalable; par de claves de prueba self-signed (el ADR registra un par ECDSA P-256 self-signed de prueba generado 2026-12-03, actualmente no en disco — regenerable por procedimiento, jamás commiteado).
- [ ] **Casilla 4 («Documentar el procedimiento de gestión de claves»):** *repo-ejecutable de lleno* — es un documento: sección nueva en `docs/runbook.md` (generación, almacenamiento en secrets del runner, rotación, titularidad bajo RFC AI LLC, jamás la holding, compromiso = rotación inmediata). El censo halla el hueco exacto: hoy el runbook no tiene esa sección.
- [ ] **Casilla 5 («Decidir la cadena de confianza»):** *repo-ejecutable en la decisión* — ADR: ruta inicial self-signed (plumbing), CA C2PA-recognised como decisión presupuestaria posterior. Falta asentar la decisión formal con costos y fecha-objetivo, no ejecutarla.

**Mitad BLOQUEADO-POR-PIPELINE (exige activos publicados, no hay pipeline que publique):**

- [ ] **Casilla 2 («Verificar con un validator público»):** exige un manifest incrustado en un archivo real publicado/transferible conforme al pilar 2 — sobre un asset publicado, que no existe.
- [ ] **Casilla 3 («Confirmar que la marca viaja con el archivo transferido»):** idem — transferencia real de un archivo publicado con manifest; sin publicación no hay transferencia que auditar.

## 3. Veredicto del censo

**3 de 5 casillas tienen mitad repo-ejecutable; 2 de 5 bloqueadas-por-pipeline.** El checklist no puede cerrarse completo dentro del estatuto vigente (pilar 2); puede avanzar parcialmente sin violarlo: la casilla 4 (documentación de claves) es la única 100% libre de bloqueo y la más barata; la 1 en modo prueba-local; la 5 como decisión formal. Las casillas 2 y 3 quedan congeladas hasta pipeline que publique — el estatuto solo cambia por decreto del mantenedor.

**Propuesta a B13 (sujeta a decreto):** ejecutar la mitad repo-ejecutable: sección de gestión de claves en runbook + MP3 de prueba con manifest + decisión formal de cadena de confianza, con firma bajo Ritmo Fuego Celestial AI LLC. Cero manifests sobre publicados.

---

## Verificación estructural

`grep -c '^## '` = **6** (subtítulo de casa + secciones 0-3 + verificación + memo de corrección), medido en sesión antes del commit.

### Memo de corrección (B12, embalsamado en vivo)

La cifra «3» cantada en el borrador nació de contar el caparazón («secciones 0-3») en vez del texto real. Vacuna aplicada en el acto: el conteo de verificación se mide contra el fichero, no contra el plan — y el `if` lo hubiese cazado solo (lo cazó).
