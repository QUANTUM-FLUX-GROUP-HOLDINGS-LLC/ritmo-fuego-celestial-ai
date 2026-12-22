# SESSION YYYY-MM-DD — Título corto de la sesión

**Fecha:** YYYY-MM-DD
**Rama:** main
**Rango:** <commit_inicial>..<commit_final> (N commits)
**Push:** sí/no — `<commit_inicial>..<commit_final> main -> main`
**Serie:** — (mantenimiento) | S<N> | B<N>

---

## 1. Contexto y objetivo

<Qué se viene a hacer. 2-4 líneas. Si hay handoff previo, referenciarlo.>

## 2. Hallazgos de la auditoría (entrada de la sesión)

| # | Hallazgo | Severidad |
|---|---|---|
| 1 | <hallazgo> | 🔴 crítico / 🟡 moderado / 🟢 menor / ✅ correcto |
| 2 | <hallazgo> | ... |

## 3. Acciones ejecutadas (commits)

| Commit | Acción |
|---|---|
| `<hash>` | `<tipo>(<ámbito>): <descripción>` — <detalle> |
| `<hash>` | ... |

## 4. Decisiones y su porqué

- **<Decisión 1>**: <porqué, alternativas consideradas, criterios de revisión>.
- **<Decisión 2>**: <...>.

## 5. Estado resultante

- Working tree limpio. `HEAD = origin/main = <hash>`.
- <Archivos/carpetas creadas, movidas, eliminadas>.
- <Versiones bumpeadas: ROADMAP, VISION, REPO-MAP, etc.>.
- <CI: workflows nuevos/modificados>.

## 6. Pendientes / notas para la próxima sesión

- **<Pendiente 1>**: <contexto, por qué no se hizo, qué falta>.
- **<Pendiente 2>**: <...>.

## 7. Comandos de verificación (reproducibles)

Ejecutar en la raíz del repo:

- `<comando>` → `<resultado esperado>`
- `<comando>` → `<resultado esperado>`

---

**Cierre:** N commits pusheados (`<inicio>..<fin>`). <Resumen de una línea>.
