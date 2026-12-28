# PIPELINE-OPS — Procedimientos operativos del repo `ritmo-fuego-celestial-ai-pipeline`

> **Nota (2026-12-28):** F2.1 y F0.4 cerrados; el pipeline funciona de punta a punta (Deepgram → watermark → derive → R2 → C2PA).
> Documento de operaciones derivado de las sesiones 11–19 (actas SESSION-2026-12-02-11 a SESSION-2026-12-06-18).
> Estado al cierre de sesión 19: en vuelo agrupado local `5046122` (`.gitignore`) + esta edición + acta 18; origin/main al cierre de la 18: `2c56a07`. Nocturnos firmando C2PA `embedded` real en producción desde s17, con triple testigo verificado (log del run, Reader local, validator público — 6-dic).
> Regla transversal: **primera pasada SIEMPRE en vivo** — ninguna primera corrida con redirección ni silenciamiento de errores.

---

## 1. Procedimiento estándar: descarga de logs de GitHub Actions

### El problema

`gh run view <ID> --log` y `--log-failed` **devuelven 0 bytes en este repo** — canal mudo, sin error visible (institucionalizado como edición 18 del mapa). La vía confiable es la API de Actions, que entrega un zip. Pero la API también sabe mentir (ver mapa, edición 6): un 404 redirigido a `logs.zip` produce un pseudo-zip de 106 bytes que es JSON de error.

### El procedimiento (en orden, sin atajos)

```bash
# 0. Variables — REPO se deriva del remote del clon, JAMÁS se teclea a mano:
cd ~/projects-repo/ritmo-fuego-celestial-ai-pipeline
REPO=$(git remote get-url origin | sed -E 's#.*github.com[:/]##; s#\.git$##')

# 1. Localizar el run (ejemplo: el nocturno más reciente):
gh run list -R "$REPO" --event schedule --limit 5

# 2. Descargar los logs vía API — PRIMERA CORRIDA EN VIVO, sin redirección, para ver el HTTP status real:
RID=<databaseId-del-run>
gh api "repos/$REPO/actions/runs/$RID/logs" > /tmp/run-logs.zip

# 3. Validar el archivo ANTES de descomprimir (bytes, no líneas — edición 5/6):
file /tmp/run-logs.zip        # debe decir: Zip archive data
wc -c /tmp/run-logs.zip       # 106 bytes = JSON de 404 disfrazado; un zip real pesa decenas de KB

# 4. Recién ahora descomprimir:
mkdir -p /tmp/run-logs && unzip -o /tmp/run-logs.zip -d /tmp/run-logs
grep -rn '\[MEM\]\|\[BENCH\]\|\[WM\]' /tmp/run-logs   # telemetría permanente del pipeline
```

### Notas

- `gh` **fuera del clon no autodetecta la base** (cwd no es contrato): usar `-R "$REPO"` siempre.
- La telemetría permanente (`[BENCH]` métricas de benchmark, `[MEM]` watchdog de RAM cada 5 s vía `/proc/meminfo`, `[WM]` progreso por chunk vía archivo) sobrevive a la muerte del subproceso: es el canal que consulta el padre. Coste cero, valor demostrado — no remover.

### 1.1 El nocturno: cron declarado vs hora real (veredicto s19)

- El workflow declara `schedule: cron "0 3 * * *"` — **sin mudanzas históricas**: los tres commits que tocaron el YAML (`f1a556b`, `8ee43cf`, `ed19907`) mantuvieron la hora, y los nueve disparos registrados corrieron contra YAML que decían `0 3` (probe por `git show <head_sha>` sobre cada run).
- El evento `schedule` de GitHub es **best-effort**: documentado como aplazable bajo carga alta (el minuto 0 de cada hora es el hotspot explícito), con drops posibles y sin cota superior de delay.
- Disparos reales de este repo: delays de 44 min (4-dic) a ~17 h (1-dic) sobre las 03:00; el disparo del 3-dic a las 01:20 UTC aparenta ser el schedule del 2-dic demorado ~22 h y cancelado en vuelo por la concurrencia (el 2-dic es el único día sin disparo propio: drop documentado, en vivo).
- **La hora real de disparo es `createdAt` del run** — los timestamps de las líneas de log son del paso que las imprimió, no del evento.
- Recomendación abierta (decreto del mantenedor pendiente): mover a `17 3 * * *` — fuera del minuto 0, según el consejo de la propia documentación de GitHub. La edición del YAML dispara un run de aceptación como costo.
- Referencia cruzada de presupuesto: el `paths:` del workflow (`pipeline/**` + el propio YAML) define quién paga el run — docs y `.gitignore` viajan gratis.

---

## 2. Mapa «canales que mienten» — 22 ediciones institucionalizadas

Cada edición nació de una víctima real. La lección general: **un exit code 0 no es éxito; es el exit code del último eslabón de la cadena** — verifica que el eslabón sea el que hace el trabajo. Ediciones 1–7 (s12–s13) · 8 (s13–s14) · 9–12 (s15–s16) · 13–17 (s17) · 18–21 (s18) · 22 (s19).

| # | Canal que miente | Víctima | Regla institucionalizada |
|---|---|---|---|
| 1 | Placeholders `<ID>` / `...` pegados literales a bash | 4 comandos fallidos (sesión 12) | Comando completo o nada: ningún comando con placeholder sale del chat sin ejecutarse |
| 2 | `pytest \| tail` — el exit es el de `tail` (0), no el de pytest | Commit roto `e6226b4` viajó a remoto | `set -o pipefail` **también local, siempre** — no solo en el workflow |
| 3 | Parcheador que escribe sin validar sintaxis | Decorador `@pytest.mark.slow` aterrizó partido (función huérfana) | Todo parche pasa `ast.parse()` ANTES de escribir el archivo. Ningún parche aterriza sin compilar |
| 4 | Redirección `> archivo 2>&1` convierte fallo de `gh` en silencio | Runs enteros diagnosticados a ciegas | Primera corrida SIEMPRE en vivo; la redirección es para la segunda |
| 5 | `wc -l` = 0 parece «archivo vacío» | Logs juzgados vacíos cuando no lo eran | Contar **bytes** (`wc -c`), jamás líneas, para juzgar contenido |
| 6 | 404 de API redirigida = «zip» de 106 bytes de JSON | Dos rondas de diagnósticos sobre un archivo que no era zip | Validar con `file` + `wc -c` ANTES de descomprimir; sospechar de cualquier archivo pequeño con nombre inocente |
| 7 | `git add a b c` con un pathspec inexistente aborta TODO el add — y `2>/dev/null` entierra el aviso | Commit fantasma: `pytest.ini` casi no viaja (`6bf7087` casi se pierde) | `git add` solo con archivos que existen; **jamás** silenciar stderr de add/commit |
| 8 | El portapapeles del chat renderizado mastica heredocs: fences absorbidos, EOF zombi, pastes truncados | Primera aterrizada de este documento: 2,189 bytes de ~8–9 KB (solo la sección 1 aterrizó) | Heredocs solo desde bloque de código crudo; documentos largos viajan por descarga del panel o en tandas; verificación estructural (`grep -c '^## '`), no solo bytecount |
| 9 | Un secret sin consumidor — o con contenido viejo que nadie mira | Duplicados esperando mentir; firma desactualizada sin huella que la delate (s15) | El grep al consumidor precede al provisionamiento de secrets: antes de crear, saber quién lee |
| 10 | Aserción sin diente: huella declarada, jamás verificada | 15 horas de drift silencioso en secrets, cortadas por el `exit 1` del gate (s15) | La huella esperada es checkpoint, no decorado — toda aserción que no muerde es verde de mentira |
| 11 | El ID del job copiado de memoria | Doce dígitos listados, once consultados: 404 educado (s15) | Copiar IDs completos, nunca de memoria |
| 12 | Material sensible subido sin verificación de emparejamiento | Par llave/cert desparejado habría rebotado horas en CI (s15) | `sha256sum` de emparejamiento ANTES de `gh secret set` — las verificaciones van antes de subir |
| 13 | El error críptico que decía la verdad literal | «internal error (empty string)» = el `ta_url=""` propio; siete mesas forenses quemadas (s17) | Ante mensaje críptico: buscar las cadenas vacías propias antes que causas exóticas; grep al consumidor del parámetro desde la mesa 1 |
| 14 | El ensayo local, que no conoce secrets ni la última milla del runner | Local `embedded` vs runner `failed`: secret cargaba SEC1, c2pa-rs exige PKCS#8 (s17) | `head -1` del material sensible ANTES de subirlo a un secret; el ensayo local prueba código y config, nunca secrets |
| 15 | La memoria del que escribe contra la API | `embed_manifest` inexistente; `Reader.from_file`, `is_valid()`, campo `manifest_id` inventados — reincidente: el propio asistente (s14, s18) | `dir()` + probe + doc oficial antes de escribir una línea contra cualquier API de terceros, incluida la de quien escribe los one-liners |
| 16 | Truncado silencioso en el aterrizaje de parches medianos | Placeholder `EQ-TU-WORKFLOW-EQ` del runbook cazado por `ls` antes de tocar nada (s17) | Tandas-de-nano (<1.2 KB soldadas con `cat`, transaccional + `ast.parse`); `wc -c` en cero es ABORT; los literales de guía jamás van a bash |
| 17 | La prosa del chat interpretada como comando | Tres prosas cayeron en la terminal en una sola sesión (s17) | Del chat renderizado SOLO se copian bloques de código crudo: ni títulos, ni comentarios, ni párrafos de cortesía |
| 18 | `gh run view --log` mudo: 0 bytes, sin stderr, con run verde | Nocturnos s18 leídos por workaround; pipe con grep disfraza «canal mudo» de «no encontrado» | `wc -l` antes de creerle a un pipe vacío; fallback oficial: `gh api .../actions/runs/<id>/logs` — el zip REST siempre habla |
| 19 | El `ModuleNotFoundError` que acusa al paquete equivocado | `(c2pa-check)` desapareció del prompt entre pastes y `python3` volvió al del sistema (s18) | `which python3` antes de culpar a una librería; el prompt es evidencia, no garantía |
| 20 | El 404 del dominio equivocado, que parece veredicto sobre el archivo | `/verify` en c2pa.org (la Coalición: spec, sin verificador) — dos encounters con el 404 (s18) | c2pa.org = Coalición (spec); verificadores: contentcredentials.org/verify y verify.contentauthenticity.org; distinguir spec de verificación antes de leer un 404 |
| 21 | `dir()`, que lista miembros sin distinguir propiedades de métodos | `is_valid` propiedad, `is_embedded()` método — misma clase Reader (s18) | Probe-doc antes de escribir contra cualquier API; grep solo contra campos que existen en el JSON, no recordados |
| 22 | `git log -S` cuenta ocurrencias de la cadena, no valores: una mudanza dentro de la misma línea es invisible | «Solo 3 commits tocaron el cron» — falso veredicto sobre el YAML (s19) | Cambios de valor se cazan con `git log -G`; y el presente del checkout no es testimonio del pasado: `git show <sha>:<ruta>` |

### Menores acumuladas

- `-R` siempre con `gh`: el cwd no autodetecta la base.
- El nombre del repo se deriva de `git remote get-url`, no se teclea (un typo `ritimo` costó una ronda de 404s).
- El stderr de un subproceso puede morir con el subproceso: la telemetría que debe sobrevivir se escribe **a archivo** (canal del padre), no a pipes.
- `createdAt` del run es la hora real de disparo; los timestamps de las líneas de log son del paso, no del evento (s19).
- El delay del `schedule` está documentado como best-effort por GitHub (minuto 0 = hotspot de carga): la hora declarada del cron no es hora de llegada (veredicto s19, ver §1.1).
- El `paths:` del workflow define quién paga el run: docs y `.gitignore` viajan gratis; solo `pipeline/**` y el propio YAML disparan el workflow (s19).

---

## 3. Contrato del `watermark_id` en derive (`aef3eb4`)

Resumen del diseño para docs de API. El flip a **obligatorio** fue decretado y ejecutado en la sesión 14, verificado en `9625452` — ya no es decisión pendiente.

- `derive.py` es stdlib puro (sin torch, sin numpy). El re-marcado funciona por **subprocess a `watermark.py`**, igual que los tests — nada de imports cruzados de torch.
- `watermark_id` es **obligatorio** en el request del derive (desde s14; nació opcional en `aef3eb4`). Con `action=instrumental`, `_remark_watermark()` ejecuta embed → verify ≥ `REMARK_MIN_CONF` (0.90) → `os.replace` atómico del output.
- **Fail-closed:** si algo falla en el re-marcado, `EXIT_UNEXPECTED` con diagnóstico en el mensaje, y el output NO se reemplaza.
- **Camino legacy intacto** sin `watermark_id`: los tests de DSP corren sin torch y el derive entero no queda rehén de torch.
- Contexto técnico: el embed inyecta el delta 100% en modo común (centro); el derive instrumental con `k=1.0` cancela el centro exactamente (`inst = L − R = 0·d`) — por eso el instrumental es el único derivado que exige re-marcado. Ninguna geometría única de marca sobrevive a ambas derivaciones lineales (preview extrae centro; instrumental lo elimina).
- Cobertura honesta: probado a escala de test (3 s). A escala 40-min implica ~10 min extra por derivado — dentro del margin_factor 9.0 del benchmark, pero sin corrida real aún.

---

*Mantenido por las actas de sesión. Edición 23 del mapa se escribe con la próxima víctima — ojalá tarde.*