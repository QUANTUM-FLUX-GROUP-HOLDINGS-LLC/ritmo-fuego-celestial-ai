# HANDOFF-SHELL-S108.md — Serie S108: el juez de contratos — nace `validate-contracts.py` (los JSON vivos contra sus schemas, exit real), el enum de status admite `built`, `shared_i18n_base` deja de ser fantasma, README y ROADMAP F3 puestos contra el disco, y el cron deja de mentir sobre «nada que vigilar»

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-19
**Versión:** 1.0 — sesión de decreto («procede» ×2) tras S107 (68d3fc8): el censo encontró el árbol sucio con S108 a medio andar (dos schemas tocados + el juez de contratos sin rastrear) y el hueco semántico que lo causó. Se cierra el hueco, se cablea al CI, y se responden las dos deudas de documentación: el README y el ROADMAP F3 contra el disco.

## 0. Stage 0

- HEAD == origin/main == `68d3fc89fe4ad23952cd3e389634266fab9ea5f3` (cierre S107). Árbol: 2 archivos modificados (`shared/contracts/config.schema.json`, `shared/contracts/index.schema.json`) + 1 sin rastrear (`shared/tooling/scripts/validate-contracts.py`) — S108 a medio andar heredada del turno anterior.
- Decretos S106 vigentes (farol enterrado, reprise cerrada, cadencia baja). Sin reprise, sin ábaco, sin farol.

## 1. El hueco que el juez nuevo destapó (hallazgo real)

Un juez `validate-contracts.py` que valida los JSON vivos contra `shared/contracts/*.schema.json` encontró **dos divergencias que nadie había visto** porque el CI solo validaba sintaxis JSON (`json.load`), nunca esquema (`TODO(F1/F3): ajv against schemas`):

1. **`index.json` no validaba contra su propio contrato:** los 4 micros cantaban `status: "built"` y el enum de `index.schema.json` solo admitía `pending | active | disabled`. `built` es un estado real (código hecho, sin deploy público — el ping decide la vida) que nació en S08 y nunca entró al contrato.
2. **`shared_i18n_base` era requerido y fantasma:** los 5 `config.json` (shell + 4 micros) no lo tenían, y **ningún código lo lee** (0 consumidores: ni engine.js ni ningún script). VISION §2.5 lo nombraba; el contrato lo exigía; el disco nunca lo llevó.

## 2. Lo que se hizo (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `shared/tooling/scripts/validate-contracts.py` | Juez nuevo: valida `index.json`, `config.json` (shell + 4 micros) y `health.json` (cuando exista) contra sus schemas Draft-07 con `jsonschema`; exit != 0 si falla; **6 archivos OK** |
| 2 | `shared/contracts/index.schema.json` | enum de status: `pending | built | active | disabled` + descripción de cada estado → `index.json` valida |
| 3 | `shared/contracts/config.schema.json` | `shared_i18n_base` pasa a **opcional** con descripción (0 consumidores en código; vuelve a `required` si el shell lo sirve por URL) |
| 4 | `.github/workflows/ci-global.yml` | step `validate-contracts` (pip install jsonschema + script); TODO reducido a eslint · stylelint · depcruise |
| 5 | `.github/workflows/scheduled-healthcheck.yml` | el mensaje deja de mentir: «Sin micros desplegados (active=0): 4 construidos sin deploy (…) — nada que vigilar todavía» |
| 6 | `ROADMAP.md` F3 | 12 casillas puestas contra el disco: 3.1–3.3 micros vivos, 3.4 shell (4 tareas), 3.5 micro-isolation vía `validate-micro.sh` en ci-global, 3 criterios de aceptación |
| 7 | `README.md` | 4 micros (tabla + fila `ritmo-study`), 30 idiomas = meta F4 (hoy es/en UI), C2PA CA-firmado (no self-signed; `RUNBOOK-C2PA.md`), handoffs S01–S107, y párrafo «Estado hoy» sin frontend separado |

## 3. Verificaciones

- **Sabotaje real del juez:** `status: "inventado"` en index.json → `FAIL index.json → micros/0/status: 'inventado' is not one of ['pending','built','active','disabled']`, rc=1; repuesto → `OK (6 archivos)`.
- **Instrumentos, todos RC=0 tras el cambio:** shell 6/6 · worship 10/10 · preaching 11/11 · meditation 12/12 · study 13/13 · export 64/64 · validate-contracts OK 6/6 · validate-micro OK · audit-catalog OK · runner 43/43 · batería 35/35 · M1–M9 9/9 · validate-manifest OK · YAML de los dos workflows parsea.
- **`jsonschema` disponible** en local (4.25.1); el CI lo instala con pip antes del step.

## 4. Respuesta a «¿el roadmap tiene frontend?»

**No hay un frontend aparte en el roadmap.** La interfaz es parte de la Fase 3 (cada micro nace con `index.html` + `styles.css` + `script.js` sin framework, y el shell en la raíz); no existe una fase ni tarea de framework/build de frontend, y F6.5 dice que la identidad visual propia de study se decide allí. Tras esta sesión F3 queda marcada contra lo que hay en disco: las 3.1–3.3 con interfaz viva (catálogo, player, router, i18n es/en, favoritos, export) y sin audio real (placeholders declarados hasta F2.1).

## 5. Cola S109 (propuesta, sujeta a decreto de apertura)

1. **`eslint` · `stylelint` · `depcruise` en ci-global** — el TODO que queda de F3.5; requiere `package.json` con devDeps (hoy no hay Node deps en el repo).
2. **`health.json` por micro + R2 + CORS** (F1.2) — sin bucket `content.ritmofuegocelestialai.com` no resuelve (NXDOMAIN); el cron seguirá en «nada que vigilar» hasta que haya `active`.
3. **`ritmo-study` con audio real** (F2.1): los `sha256` son `PLACEHOLDER-UNTIL-PIPELINE-F2-1`.
4. **Cargos del mantenedor:** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`), migración de org (Enmienda 2 ADR 0003).

## 6. Marcador final

**La centésima octava sesión no guarda: juzga.** Nace `validate-contracts.py` y el hueco que destapó se cierra: `built` entra al enum de `index.schema.json`, `shared_i18n_base` deja de ser requerido fantasma, el CI gana el step que valida esquemas (ajv-equivalente en Python), el cron declara `active=0` con 4 construidos sin deploy en vez de «nada que vigilar», y README + ROADMAP F3 quedan puestos contra el disco. Sabotaje cazado rc=1. Todo instrumento en verde. El frontend no es una fase aparte: es el `index.html` de cada micro, ya vivo.

---

*Nota de origen: la sesión ciento ocho recogió el árbol sucio de S108 y lo cerró. El «procede» del mantenedor tenía dos preguntas dentro: si el roadmap tiene frontend y qué sigue. La respuesta: el frontend ya está en F3 y la deuda era de contrato, no de interfaz. Todo lo demás es cola S109.*
