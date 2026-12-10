# HANDOFF-SHELL-S01.md — Serie S01: el shell global nace — de 0 a 620 líneas con smoke 4/4
## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-10
**Versión:** 1.0 (primera sesión de la serie S — el shell global, ROADMAP F3.4 / VISION 2.6.3. Cadena propia de la serie: nace verificada contra el cierre `c2637f1` de la serie de convención de handoffs, que a su vez viajó sobre el cierre B29.)

## 0. Decreto de apertura

1. **Stage 0 triple VERDE:** cierre `c2637f1` (convención multi-serie de handoffs) en HEAD y origin/main, hash completo idéntico en ambos árboles; batería 35/35 reproducida en vivo (BRC=0); árbol limpio. Primera verificación consecutiva de la serie S.
2. **Decreto de obra (mantenedor):** «abrir la serie del shell». Convención de handoffs ya decretada y comiteada: `HANDOFF-SHELL-S##` en `docs/handoffs/`, numeración propia.
3. **Erratas de la casa:** ninguna heredada pendiente para esta serie.
4. **Cargos del mantenedor (recordamiento):** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma.

## 1. Censo de arranque

- **Los cinco archivos del shell existían VACÍOS (0 líneas) desde la era del repo unificado** — censo contra el disco con `wc -l` antes de escribir una sola cuerda. Esta sesión los llena.
- **Contratos censados:** `index.schema.json` (enum de 3 micros en el schema — el index.json real declara 4 con ritmo-study: divergencia registrada, no tocada: el schema se actualiza por decreto cuando el micro study active su health.json), `health.schema.json` (ok/degraded/down), `metadata.schema.json`.
- **i18n censado:** `i18n/es.json` + `en.json` con shell.title/tagline/badge_ai, error.load_failed/retry, maintenance.all_down/partial/recovery_note — claves completas para el shell, cero traducciones nuevas necesarias.
- **config.json censado:** health_check_interval_sec: 45, health_timeout_sec: 5, content_store_base placeholder (bucket R2 aún no existe — F1.2). El shell lee TODO de aquí; nada hardcodeado.
- **VISION §2.6.3-2.6.4 y §5.2-5.3 leídas en disco** — los criterios de aceptación del shell están en letra: borrar micros/ no rompe el shell, mensaje traducido con todos caídos, re-detección no autocuración.

## 2. Los censos que sostuvieron el decreto

- **Vanilla JS por decreto de arquitectura, no por moda:** el shell habla con los micros SOLO por fetch de JSON (regla de oro 2, README). Un framework añadiría build step y violaría el aislamiento que el CI de tooling protege. El disco ya cantaba la respuesta antes de que la sesión la ejecutara.
- **El cron scheduled-healthcheck.yml tenía un bug real:** triple ping por corrida (`ex.map` para imprimir + dos `map(ping)` de conteo redundantes heredados de una edición a ciegas). Cazado en censo de suelo, corregido en fila 2.

## 3. Obra de la serie (ledger)

| # | Hash | Obra |
|---|---|---|
| 1 | `d2ad227` | **ejemplar S01: el shell nace.** engine.js (232): ping paralelo fetch() a cada health_url de index.json, timeout de config (AbortController), boot config+index+i18n en paralelo, detectLang navigator.languages es/en con fallback es, render degradación (todos caídos → mantenimiento traducido; parcial → nota; vivos → tarjetas con link al path del micro) · maintenance.js (43): ciclo idempotente con guard de doble arranque, intervalo de config · script.js (70): boot + load_failed con botón reintento · index.html (35): header/tagline/badge-ai/footer, aria-live, tres scripts en orden · styles.css (158): dark theme neutral, acento fuego moderado (BRAND), CSS vars placeholder para hex finales F3 · smoke-shell.js (82): smoke de criterios §2.6.4 instalado en shared/tooling/tests/ |
| 2 | `e325bc5` | suelo: scheduled-healthcheck.yml — triple ping eliminado, conteo sobre results único, exit por conteo real; python del heredoc verificado con ast.parse |
| 3 | *(este commit)* | esta acta + push autoverificado |

## 4. Cadáveres de la sesión (embalsamados, todos con vacuna)

1. **El typo de dedo `ritmo-medidation` en el mapa de labels de engine.js** — cazado por relectura fría antes del commit (cuarta práctica de la vacuna B20): una clave fantasma que jamás habría matcheado, exactamente el humo de dedo que la casa embalsama. *Vacuna: la relectura de claves de mapa contra los enums del schema (`index.schema.json` enum de ids) se agrega al checklist del shell — el mapa de labels se deriva del registro, no de la memoria de nombres.*
2. **El veredicto humo del propio smoke** — `out.every(l => l.includes('PASS'))` evaluaba TODAS las líneas del log de output (incluidas las de render) y cantaba FAIL con 4/4 PASS reales. El veredicto de la herramienta de verificación era humo. *Vacuna que nace y va tatuada en la casa: el veredicto de todo test se computa contra el conteo de sus checks con regex anclado (`/^TEST \d .*PASS$/`), jamás contra un every-includes sobre output mixto — el check del check también se diseña.*
3. **Casi-cadáveres que no nacieron:** el stub de fetch del smoke con ruta mal resuelta (cazado por ENOENT en la primera corrida — el disco grita rápido); el `console.error` usado como canal de resultados en el smoke (redirigido y documentado — los resultados viven en stdout del archivo de salida); la indentación del heredoc del cron que rompía ast.parse en bruto (dedent antes de verificar — el verificador se ajusta al artefacto YAML, no al revés).

## 5. Verificaciones de cierre

- **Smoke S01: 4/4 PASS** (SMRC=0, corrida final contra el disco en `shared/tooling/tests/smoke-shell.js`): (1) todos los micros caídos → mensaje de mantenimiento traducido, jamás error crudo (§2.6.4.5) ✓; (2) ciclo de mantenimiento idempotente — un solo timer tras doble start ✓; (3) un vivo/resto caídos → lista parcial con Worship + nota de degradación, caídos ausentes (§5.2) ✓; (4) boot roto → load_failed + botón Reintentar ✓.
- **Aislamiento estático:** cero referencias a `micros/` en los cinco archivos del shell; 7 fetch de JSON en engine.js, 0 en script.js/maintenance.js (regla de oro 2 en letra). validate-micro.sh VMRC=0 (sin micros aún: «nada que validar»).
- **node --check** verde en los tres JS · **ast.parse** verde en el python del cron.
- **Criterios §2.6.4 restantes para S02:** borrar micros/ físico (hoy trivial: está vacía — el smoke lo cubre lógico), y el fetch real CORS contra R2 (bloqueado por F1.2 — bucket sin crear).
- **Batería 35/35 (BRC=0) y runner 43/43 (RRC=0)** reproducidos en apertura — el corpus no se toca en esta serie.
- **Vacuna de conteo:** grep contra esta acta — §4 lista **3** cuerpos numerados; el mensaje de commit canta 3.
- **Verificación estructural:** `grep -c '^## '` sobre esta acta: el número real se declara en la cinta del cierre del commit.

## 6. Cola S02 (propuesta, sujeta a decreto de apertura)

1. **Push dormido:** verificar la llegada de este cierre a origin/main como primer acto — primera verificación consecutiva de la cadena S.
2. **Integración del smoke al CI:** agregar `smoke-shell.js` como step del `ci-global.yml` (hoy el smoke vive como tooling manual — el CI global corre validadores pero no el smoke del shell).
3. **Schema enum de 3 vs index.json de 4 micros:** resolver por decreto — actualizar `index.schema.json` a 4 con `ritmo-study` cuando el micro study active su health.json, o dejar el enum de 3 hasta F6.5. La divergencia está registrada y no duele (el shell no valida contra el schema en runtime), pero no puede vivir sin dueño.
4. **Selector de idioma manual:** el detectLang es automático; S02 puede decretar si el shell merece un toggle es/en en el header.
5. **Primer micro (molde worship):** la sesión que el mantenedor decrete — la estructura de `micros/ritmo-worship/` con `data/index.json` + player de audio, usando el shell ya nacido como espejo de aislamiento.

## 7. Marcador final

**El shell existe: de 0 a 620 líneas, cinco archivos llenos, smoke 4/4 contra stubs reales** · vanilla JS sin build step por decreto · dark theme con acento fuego moderado · degradación elegante en letra (§5.2: todos caídos → mantenimiento traducido; parcial → nota; JAMÁS error crudo) · ciclo idempotente 45s de config, timeout 5s de config · cron healthcheck con triple-ping corregido · smoke instalado en shared/tooling/tests/ con veredicto regex-anclado · la convención S## nació usándose a sí misma · la serie B no se toca: batería 35/35, runner 43/43, índice v1.1.28, 29 actas B en su casa. Cadena citada para S02: obra S01 (ejemplar `d2ad227` · suelo *(ver acta)* · cierre = este commit) → S02 verificará el cierre contra origin/main en su primer comando.

---

*Nota de origen: sesión que abre una serie nueva con la convención recién comiteada usándola de nacimiento — el acta S01 nace en `docs/handoffs/` como toda la casa decretó dos commits atrás. El shell se escribió contra los contratos del disco (schemas, i18n, config) y se verificó con smoke de criterios reales; el veredicto del smoke mismo necesitó su propia vacuna. Registro queda: el typo cazado por relectura fría antes del commit, el cron corregido por censo de suelo, y el check del check diseñado con regex anclado — porque en esta casa hasta el humo del verificador se embalsama con vacuna.*
