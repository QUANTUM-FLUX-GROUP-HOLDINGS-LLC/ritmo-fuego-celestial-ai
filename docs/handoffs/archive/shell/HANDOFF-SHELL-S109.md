# HANDOFF-SHELL-S109.md — Serie S109: el trío de linters entra al CI (F3.5) — `package.json` raíz con devDeps mínimas, stylelint ordena las vars CSS por espacio, dependency-cruiser deja de leer `node_modules`, y el TODO(F1/F3) de S108 muere

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-20
**Versión:** 1.0 — decreto «procede en orden» tras el cierre S108 (ad78166). Se ejecuta el item 1 de la cola S109: eslint · stylelint · depcruise en `ci-global.yml`. Los items 2–4 (health.json/R2, audio real F2.1, cargos del mantenedor) siguen gated por bucket, pipeline y firmas humanas.

## 0. Stage 0

- HEAD == origin/main == `ad78166` (cierre S108). Árbol limpio salvo sendos cambios heredados ya cerrados en S108… y una edición pendiente de `index.json` (`note` afinada: study sin audio hasta F2.1) + espaciado del ci-global que S108 no commiteó. Se absorben en este commit.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.

## 1. Lo que destapó el trío al correr por primera vez (hallazgos reales)

Los tres configs existían desde S06 (F3.5) pero **nunca corrieron en CI** — el TODO de S108. Al ejecutarlos contra el disco, tres divergencias que nadie había visto:

1. **Stylelint — 259 errores en 5 archivos.** El `custom-property-pattern` exigía `^rfc-(wsh|pre|med)[a-z0-9-]*$` y **ningún CSS lo cumplía**: las variables eran `--bg`, `--fg`, `--fire`… sin prefijo. Ademas: `rgba()` viejo (color-function-notation/alias), alphas decimales (`0.55` en vez de `55%`) y una línea en blanco faltante.
2. **Dependency-cruiser — 10 falsos positivos.** `shared-tooling-solo-node` marcaba como violación las importaciones de `fs`/`path` (módulos **core** de Node, legítimos en el tooling de CI). Además, sin `doNotFollow`, el grafo se metía en los 2.365 módulos de `node_modules` (5817 dependencias).
3. **ESLint — 1 warning.** Una directiva `/* eslint-disable no-eval */` muerta en `smoke-micro-export.js`.

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `package.json` (raíz, nuevo) | Solo `devDependencies`: `eslint` ^10.17.0, `stylelint` ^18.2.0, `stylelint-config-standard` ^41.1.0, `dependency-cruiser` ^18.9.1. Scripts `lint:js`, `lint:css`, `lint:arch`, `lint`. Sin build, sin deps de runtime. |
| 2 | `package-lock.json` (nuevo) | Lockfile commiteado (`npm ci` en CI). `node_modules/` ya estaba en `.gitignore`. |
| 3 | `shared/tooling/.stylelintrc.json` | Patrón `^rfc-(shl\|wsh\|pre\|med\|stu)[a-z0-9-]*$` — un prefijo por espacio: shell `shl`, worship `wsh`, preaching `pre`, meditation `med`, study `stu`. |
| 4 | `styles.css` + 4 `micros/*/styles.css` | Vars renombradas por prefijo (`--rfc-shl-bg` … `--rfc-stu-fire-deep`), `rgba()` → `rgb()` moderno con `%`, alphas a `%`, línea en blanco. `--fix` de stylelint para lo segundo; sed del perl para el prefijo. 0 errores. |
| 5 | `shared/tooling/dependency-cruiser.cjs` | `options.doNotFollow` + `exclude` de `node_modules` (grafo 2365 → 30 módulos, 5817 → 10 deps); `shared-tooling-solo-node` ignora `dependencyTypesNot: ['core']`. 0 violaciones. |
| 6 | `shared/tooling/tests/smoke-micro-export.js` | Eliminada la directiva `eslint-disable no-eval` muerta (el `eval` real queda; la regla no salta en este config). ESLint 0/0. |
| 7 | `.github/workflows/ci-global.yml` | `npm ci` + steps `eslint`, `stylelint`, `depcruise`. El TODO(F1/F3) de S108 desaparece. 18 steps. |
| 8 | `.github/dependabot.yml` | Añadido ecosistema `npm` en `/` (S109 estrena `package.json` raíz); `github-actions` se mantiene. |
| 9 | `ROADMAP.md` F3.5 | Las 5 casillas de tooling puestas contra el disco: los tres linters «en CI desde S109», `npm ci` sobre `package.json` raíz, TODO cerrado. |
| 10 | `REPO-MAP.md` 1.3.0 · `ARCHITECTURE.md` §7 | Árbol: `package.json` y `package-lock.json` en la raíz; tooling con «en CI, S109»; tabla §7 con la fila de devDeps. |

## 3. Verificaciones

- **Los tres linters, RC=0:** `eslint` 0 errores 0 warnings · `stylelint` 0 errores (5 archivos, 0 warnings) · `depcruise` 0 violaciones (30 módulos, 10 deps).
- **Sabotajes reales (cada uno rc≠0, luego restaurado):**
  - eslint: `import x from '../ritmo-preaching/engine.js'` en `micros/ritmo-worship/script.js` → rc=1, «import is restricted… no-restricted-imports».
  - stylelint: `--bg: #000` añadido en `micros/ritmo-worship/styles.css` → rc=2, «Expected "--bg" to match pattern».
  - depcruise: mismo import cruzado → rc=1, «micro-no-importa-otros-micros: micros/ritmo-worship/script.js → micros/ritmo-preaching/engine.js».
- **`npm ci` desde lockfile:** 148 paquetes en <1 s, luego los tres linters en verde.
- **Instrumentos, todos RC=0 tras el cambio:** shell 6/6 · worship 10/10 · preaching 11/11 · meditation 12/12 · study 13/13 · export 64/64 · validate-contracts OK 6/6 · validate-micro OK · audit-catalog OK · runner 43/43 · batería 35/35 · M1–M9 9/9 · los dos workflows YAML parsean.
- **`node_modules` fuera de git:** `git status` no lo lista (`.gitignore` ya lo cubría).

## 4. Cola S110 (propuesta, sujeta a decreto de apertura)

1. **`health.json` por micro + R2 + CORS** (F1.2) — sin bucket `content.ritmofuegocelestialai.com` no resuelve (NXDOMAIN); el cron sigue en «nada que vigilar» hasta que haya `active`.
2. **`ritmo-study` con audio real** (F2.1): los `sha256` son `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
3. **Cargos del mantenedor:** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`), migración de org (Enmienda 2 ADR 0003).

## 5. Marcador final

**La centésima novena sesión no estrena herramienta: estrena veredicto.** Los tres configs que dormían desde S06 despertaron en CI: stylelint ordenó las variables CSS por espacio (259 → 0), dependency-cruiser dejó de leer `node_modules` y de acusar a `fs`/`path` (10 → 0), eslint perdió su último warning. `package.json` raíz con 4 devDeps de lint, lockfile commiteado, 4 steps nuevos en `ci-global.yml`, TODO(F1/F3) difunto. Tres sabotajes, tres rc≠0. Todo instrumento en verde.

---

*Nota de origen: la sesión ciento nueve ejecutó «procede en orden» sobre la cola S109. El orden era el ítem 1 (linters) porque era el único sin dependencia externa; los ítems 2–4 esperan bucket, pipeline y firmas. El trío no se añadió al CI: se le hizo justicia — sus reglas ya existían y el disco las incumplía.*
