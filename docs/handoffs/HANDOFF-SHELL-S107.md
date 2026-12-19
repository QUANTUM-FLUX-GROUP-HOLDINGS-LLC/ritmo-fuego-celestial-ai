# HANDOFF-SHELL-S107.md — Serie S107: la sesión del trabajo real — NACE EL CUARTO MICRO `ritmo-study` (ADR 0004, F6.5), el juez audita cuatro verticales (23/23 BIYECCIÓN FIEL), el export smoke pasa a los cuatro (64/64), y la reprise y el farol siguen cerrados por decreto de S106

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-19
**Versión:** 1.0 — primera sesión de trabajo de la cadencia nueva (S106: «solo cuando haya trabajo decretado»). Sobre el cierre S106 ab688ec, árbol limpio, HEAD == origin/main. Se ejecuta la cola S107 §3 ítem 2: la decisión sobre `ritmo-study` (ADR 0004, F6.5, `pending` en index.json) — **se construye el cascarón y el juez lo adopta**. Sin reprise, sin ábaco, sin farol: ambos cerraron por decreto en S106 y no se vuelven a cantar.

## 0. Stage 0

- fetch rc=0; HEAD == origin/main == `ab688eca3826e0169a515cee7d477614e03649cc`; `git status --porcelain` = 0 líneas (árbol limpio).
- Decretos S106 vigentes: farol enterrado (duelo), reprise Cerrada (última medida 142/77 contra e9c213d), cadencia baja, foco en trabajo real.
- CI de ab688ec: no re-medido en esta sesión (la sesión abre trabajo, no guardia); el CI de este cierre se verifica en vivo al finalizar si `gh` responde.

## 1. Lo que se construyó (ledger)

| # | Pieza | Qué |
|---|---|---|
| 1 | `micros/ritmo-study/` (12 archivos) | Nace el cuarto micro: engine, router, script, maintenance, index.html, styles.css, config.json, metadata.json, README.md, LICENSE-CONTENT.md, i18n/{es,en}.json, data/index.json |
| 2 | `micros/ritmo-study/data/index.json` | Catálogo derivado por fórmula de los 23 ejemplos aprobados en disco: 1 serie `study-romans`, 23 estudios (es×8, en×8, pt×5, hi, zh), `study_id = track_id + "-" + language`, `part`/`total_parts` 1–8, `bible_translation_ref` + `copyright_status` copiados; `sha256`/`audio_url` placeholders declarados; sin audio-bible (no se inventa) |
| 3 | `micros/ritmo-study/script.js` | Delta study: progreso por parte (`RFC_STUDY_PROGRESS`), sin loop/fade; home/series/audience; favoritos `RFC_STUDY_FAVORITES`; meta con `Part n/8` |
| 4 | `shared/tooling/tests/smoke-micro-study.js` | Juez nuevo: **13/13 PASS** (boot aislado 23, home, series multilingüe, audiencia hi, play+watermark, progreso, markListened reversible, hash desconocido, setLang en, idioma rechazado, favoritos, 4 chips de audiencia, part/total) |
| 5 | `shared/tooling/scripts/audit-catalog.py` | Contrato `ritmo-study` + `id_fields` componiendo `study_id` + `WATERMARK_RE` con `ritmo-study` → **23/23 BIYECCIÓN FIEL** |
| 6 | `shared/tooling/tests/smoke-micro-export.js` | Cuarto micro añadido: 48/48 → **64/64 PASS** |
| 7 | `.github/workflows/ci-global.yml` | Step nuevo `smoke-micro-study.js` (exit real) |
| 8 | contratos y tooling | `metadata.schema.json`, `manifest.schema.json`, `validate-manifest.sh` (patrón watermark con study), `eslint.config.mjs` (microNames), `index.json` (`ritmo-study` → `built`) |
| 9 | docs cascada | `micros/README.md` (4 de 4 vivos), `REPO-MAP.md`, `ARCHITECTURE.md` (fila ✅), `ROADMAP.md` §6.5 (micro construido), `CHANGELOG.md` (entrada S107 en cabecera) |

## 2. Verificaciones

- **Instrumentos, todos RC=0 tras el cambio:** batería 35/35 · runner 43/43 · smokes worship 10/10 · preaching 11/11 · meditation 12/12 · **study 13/13** · export **64/64** · shell 6/6 · validate-micro OK · audit-catalog OK (4/4 bijección fiel, 23/23 study) · bonus M1–M9 9/9 · validate-manifest OK · JSON de todo el repo válido.
- **Aislamiento empírico:** micro copiado a `/tmp`, servido con `python3 -m http.server 8123` desde su propia carpeta: 13/13 archivos HTTP 200; espejo retirado.
- **Sabotaje real:** título cambiado en el catálogo → `SMOKE: FAIL (11 PASS / 2 FAIL)`, repuesto → `OK 13/13`.
- **Cero reprise, cero ábaco, cero farol** por decreto S106. No hay censo de `~/Descargas` ni de sermon_id: no son trabajo de esta sesión.

## 3. Decisiones registradas

- **Se construye el cascarón ahora** (opción elegida por el mantenedor al dar «procede»): el cuarto micro nace vacío de audio pero completo de contrato, con el catálogo derivado de 23 ejemplos reales. No se fija `status: active` en el health-check del shell (`built` apenas; el ping decide la vida).
- **La divergencia del ejemplo ES** (`"series": "study-romanos"` vs watermark `study-romans`) se registra y la manda el watermark (el `album` del ADR 0002).
- **`study_id = track_id + "-" + language`**: los ejemplos study repiten `track_id` entre idiomas; sin esto la bijección sería 15 vs 23.

## 4. Cola S108 (propuesta, sujeta a decreto de apertura)

1. **`ritmo-study` con audio real:** los `sha256` son `PLACEHOLDER-UNTIL-PIPELINE-F2-1`; los llena el pipeline (F2.1) cuando publique, no la guardia.
2. **Audio bíblico (biblia) navegable por libro/capítulo:** sin entradas en disco; el micro nace con la sola serie `study-romans`. Si se abre, va por la tabla PD del ADR 0004 §4.
3. **Cargos del mantenedor (solo el dueño los mueve):** asesoría legal zh/hi (Pendiente 2), namespace GitHub, escaneo del PDF de firma, segundo clic del pantry (`rfc-preaching-*`).
4. **CI de este cierre** verificado en vivo al final si `gh` responde; si no, deuda declarada.

## 5. Marcador final

**La centésima séptima sesión no guarda: construye.** Nace `micros/ritmo-study/` — cuarto micro vivo, 12 archivos, el molde worship/preaching/meditation con delta de progreso por parte; el catálogo se deriva por fórmula de los 23 ejemplos study aprobados (es×8, en×8, pt×5, hi, zh); el juez audita cuatro verticales con 23/23 BIYECCIÓN FIEL; el smoke nuevo canta 13/13 y el export pasa a 64/64 en los cuatro micros; `index.json` queda en `built` para el cuarto slot. Cero reprise, cero ábaco, cero farol: cerrados por decreto de S106. El cascarón no inventa audio ni biblioteca bíblica: los placeholders están declarados y los llena el pipeline.

---

*Nota de origen: la sesión ciento siete abre la cadencia nueva con trabajo de verdad: la decisión que S106 dejó pendiente sobre `ritmo-study` (ADR 0004, F6.5) se ejecuta. El cuarto micro nace por réplica del molde y se somete al mismo juicio que los otros tres. Todo lo demás es cola S108.*
