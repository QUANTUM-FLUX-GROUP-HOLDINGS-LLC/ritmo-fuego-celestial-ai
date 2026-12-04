# PIPELINE-OPS — Procedimientos operativos del repo `ritmo-fuego-celestial-ai-pipeline`

> Documento de operaciones derivado de las sesiones 11–13 (actas SESSION-2026-12-02-11 a SESSION-2026-12-03-13).
> Estado al cierre de sesión 13: workflow punta a punta verde (run 47028297486), hash `6bf7087` en origin/main.
> Regla transversal: **primera pasada SIEMPRE en vivo** — ninguna primera corrida con redirección ni silenciamiento de errores.

---

## 1. Procedimiento estándar: descarga de logs de GitHub Actions

### El problema

`gh run view <ID> --log` y `--log-failed` **devuelven 0 bytes en este repo** — canal mudo, sin error visible. La vía confiable es la API de Actions, que entrega un zip. Pero la API también sabe mentir (ver mapa, edición 6): un 404 redirigido a `logs.zip` produce un pseudo-zip de 106 bytes que es JSON de error.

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

---

## 2. Mapa «canales que mienten» — 7 ediciones institucionalizadas

Cada edición nació de una víctima real. La lección general: **un exit code 0 no es éxito; es el exit code del último eslabón de la cadena** — verifica que el eslabón sea el que hace el trabajo.

| # | Canal que miente | Víctima | Regla institucionalizada |
|---|---|---|---|
| 1 | Placeholders `<ID>` / `...` pegados literales a bash | 4 comandos fallidos (sesión 12) | Comando completo o nada: ningún comando con placeholder sale del chat sin ejecutarse |
| 2 | `pytest \| tail` — el exit es el de `tail` (0), no el de pytest | Commit roto `e6226b4` viajó a remoto | `set -o pipefail` **también local, siempre** — no solo en el workflow |
| 3 | Parcheador que escribe sin validar sintaxis | Decorador `@pytest.mark.slow` aterrizó partido (función huérfana) | Todo parche pasa `ast.parse()` ANTES de escribir el archivo. Ningún parche aterriza sin compilar |
| 4 | Redirección `> archivo 2>&1` convierte fallo de `gh` en silencio | Runs enteros diagnosticados a ciegas | Primera corrida SIEMPRE en vivo; la redirección es para la segunda |
| 5 | `wc -l` = 0 parece «archivo vacío» | Logs juzgados vacíos cuando no lo eran | Contar **bytes** (`wc -c`), jamás líneas, para juzgar contenido |
| 6 | 404 de API redirigida = «zip» de 106 bytes de JSON | Dos rondas de diagnósticos sobre un archivo que no era zip | Validar con `file` + `wc -c` ANTES de descomprimir; sospechar de cualquier archivo pequeño con nombre inocente |
| 7 | `git add a b c` con un pathspec inexistente aborta TODO el add — y `2>/dev/null` entierra el aviso | Commit fantasma: `pytest.ini` casi no viaja (`6bf7087` casi se pierde) | `git add` solo con archivos que existen; **jamás** silenciar stderr de add/commit |

### Menores acumuladas

- `-R` siempre con `gh`: el cwd no autodetecta la base.
- El nombre del repo se deriva de `git remote get-url`, no se teclea (un typo `ritimo` costó una ronda de 404s).
- El stderr de un subproceso puede morir con el subproceso: la telemetría que debe sobrevivir se escribe **a archivo** (canal del padre), no a pipes.

---

## 3. Contrato del `watermark_id` opcional en derive (`aef3eb4`)

Resumen del diseño para docs de API — decisión pendiente de producto: **endurecer a obligatorio** es un flip de una línea (anotado en el header del módulo).

- `derive.py` es stdlib puro (sin torch, sin numpy). El re-marcado funciona por **subprocess a `watermark.py`**, igual que los tests — nada de imports cruzados de torch.
- `watermark_id` es **opcional** en el request del derive. Si viene (y `action=instrumental`), `_remark_watermark()` ejecuta embed → verify ≥ `REMARK_MIN_CONF` (0.90) → `os.replace` atómico del output.
- **Fail-closed:** si algo falla en el re-marcado, `EXIT_UNEXPECTED` con diagnóstico en el mensaje, y el output NO se reemplaza.
- **Camino legacy intacto** sin `watermark_id`: los tests de DSP corren sin torch y el derive entero no queda rehén de torch.
- Contexto técnico: el embed inyecta el delta 100% en modo común (centro); el derive instrumental con `k=1.0` cancela el centro exactamente (`inst = L − R = 0·d`) — por eso el instrumental es el único derivado que exige re-marcado. Ninguna geometría única de marca sobrevive a ambas derivaciones lineales (preview extrae centro; instrumental lo elimina).
- Cobertura honesta: probado a escala de test (3 s). A escala 40-min implica ~10 min extra por derivado — dentro del margin_factor 9.0 del benchmark, pero sin corrida real aún.

---

*Mantenido por las actas de sesión. Edición 8 del mapa se escribe con la próxima víctima — ojalá tarde.*
