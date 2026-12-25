# SESSION YYYY-MM-DD — Título corto de la sesión

**Fecha:** YYYY-MM-DD
**Rama:** main
**Rango:** `<commit_inicial>..<commit_final>` (N commits)
**Push:** sí/no — `<commit_inicial>..<commit_final> main -> main`
**Serie:** — (mantenimiento) | S<N> | B<N>
**Ámbito:** general | pipeline
**HEAD real al cierre:** <hash público> / <hash pipeline> (verificar con `git log -1 --oneline origin/main` en ambos repos)
**PRs mergeados:** #NN, #NN (squash hashes si aplica)
**Bypass admin:** no | sí — <motivo, commit>

---

## 1. Contexto y objetivo

<Qué se viene a hacer. 2-4 líneas. Si hay handoff previo, referenciarlo.>
<Si Ámbito=pipeline: indicar componente (watermark, C2PA, benchmark, R2, track-state, tests).>

## 2. Hallazgos de la auditoría (entrada de la sesión)

| # | Hallazgo | Severidad |
|---|---|---|
| 1 | <hallazgo> | 🔴 crítico / 🟡 moderado / 🟢 menor / ✅ correcto |

## 3. Acciones ejecutadas (commits)

| Commit | Acción |
|---|---|
| `<hash>` | `<tipo>(<ámbito>): <descripción>` — <detalle> |

## 4. Decisiones y su porqué

- **<Decisión 1>**: <porqué, alternativas consideradas, criterios de revisión>.

## 5. Estado resultante

- Working tree limpio. `HEAD = origin/main = <hash>`.
- <Archivos/carpetas creadas, movidas, eliminadas — pipeline: `pipeline/`, `docs/`, `.github/workflows/`>.
- <Versiones bumpeadas: ROADMAP, VISION, REPO-MAP, etc.>
- <Pipeline: tests (cuántos pasan, coverage, benchmark) y CI (runs verdes/rojos, causa raíz si fallo)>.
- <CI: workflows nuevos/modificados>.

## 6. Pendientes / notas para la próxima sesión

- **<Pendiente 1>**: <contexto, por qué no se hizo, qué falta>.

## 7. Comandos de verificación (reproducibles)

Ejecutar en la raíz del repo:

- `<comando>` → `<resultado esperado>`

---

**Cierre:** N commits pusheados (`<inicio>..<fin>`). <Resumen de una línea>.
