# HANDOFF-ESQUELETO-B11.md — Serie B11: push verificado + población study zh/hi → study 5/5 — plantilla de apertura

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-07 (plantilla pre-sesión)
**Versión:** 0.5 (cuarta corrección de esqueleto — v0.1 fabricó de memoria un hash de cierre B10; v0.2 prometió "seis dialectos"; v0.3 corrigió condenando de memoria (v1.3.0 SÍ consta en B10 §1/§7); v0.4 reparó números, índice y LANGUAGES — pero censuró sus propias omisiones: alistó anatomías y niveles y olvidó **la Escritura misma** (ninguna sesión de esta casa ha escrito texto bíblico sin verificar traducción PD contra fuente: B01, B04 y B05 lo hicieron todas), y diferió la verificación del push a la cinta cuando la casa ya tenía patrón de autoverificación estrenado en B08 y repetido en B09. Ambas deudas quedan selladas aquí. Todo dato pendiente va marcado `[censar]`; ningún dato de memoria entra a esta acta.)

**Regla de la casa, heredada de B10 §4:** todo dato que entre a esta acta viene de censo en disco (`git ls-files`, ficheros leídos), jamás de memoria. Este esqueleto marca con `[censar: …]` todo lugar donde un número, ruta, resultado o hash debe nacer de la sesión.

---

## 0. Decreto de apertura (instrumento: tarjeta de preguntas — sexto uso consecutivo, protocolo permanente)

Sin charter comiteado en disco. La sesión abre por decreto directo sobre la cola B10 §6. Antes del primer comando, la tarjeta de apertura debe fijar:

1. **Stage 0: VERDE (pendiente).** Verificar la llegada del cierre B10 a origin/main. Cita de B10 §7: *"cierre B10 = este commit, cuyo hash B11 verificará contra origin/main en su primer comando"* — **el acta no trae el hash; el disco sí.** Quinta verificación consecutiva del push previo. Primer acto de la sesión: obtener la cabeza real y compararla con la obra citada (`6bf2f28` como última obra anterior al cierre; el cierre es el commit inmediatamente posterior que trae CHANGELOG + acta).

```bash
git fetch origin
git log --oneline -5 origin/main   # identificar el commit de cierre (posterior a 6bf2f28: CHANGELOG + acta B10)
git rev-parse HEAD origin/main      # ambos deben coincidir con ese cierre
git status                          # árbol limpio, rama main
```

Si el cierre no llegó, el push dormido de la cola B10 §6.1 se reabre en el acta y la sesión decreta el push antes de tocar obra.

2. **Study zh/hi: DECRETO CENTRAL (propuesto, sujeto a censo).** Obra de serie: poblar los ejemplares zh/hi de study, llevando study de 3/5 a 5/5 y completando la doble línea 5/5 (preaching cerró en B10). Nota heredada del censo B10 §6.2, material: el árabe es **Nivel 2 Voluntario** y la regla `anexo_ref` = error (VISION §6.4) — **los expedientes zh/hi deben verificarse contra su nivel declarado antes de nacer.** El censo de anatomía precede a la escritura: `[censar: nivel declarado de cada ejemplar zh/hi en disco]` decide si cada timeline lleva anexo_ref o no. No asumir que ambos comparten nivel.

3. **C2PA real: FUERA DEL SCOPE (confirmación, no obra).** Confirmar su estatuto de cargo de pipeline (B10 §0.4): manifests dentro de MP3/MP4 publicados, no en repo; checklist F0.4 0/5; firma bajo Ritmo Fuego Celestial AI LLC, jamás la holding. Ningún paso de serie lo toca hasta que exista pipeline que publique. El punto vive en el acta como frontera, no como tarea.

4. **Cargos restantes del mantenedor (recordatorio, no obra de sesión):** namespace GitHub, escaneo del PDF de firma.

---

## 1. Censo de apertura (llenar en sesión)

- Cabeza de arranque esperada: el commit de cierre B10 (identificado por `git log` como el posterior a `6bf2f28` con CHANGELOG + acta) en HEAD **y** origin/main con fetch corrido — **quinta verificación consecutiva del push previo**. Si difiere, documentar el diff antes de cualquier obra.
- Batería de arranque esperada: 35/35 (`35 passed, 23 subtests`), runner 23/23 (9 meditation + 3 study + 6 worship + **5 preaching**). `[censar: salida real en disco]`
- Expedientes abiertos: ARABIC **cerrado** en B10 (no reabrir sin censo); N1 study zh/hi **abierto y decretado** para esta sesión.
- Anatomías presentes en disco: `[censar: git ls-files de docs/examples — listar ejemplares study existentes por idioma y nivel]`
- Regla de niveles: releer VISION §6.4 del disco antes de escribir una sola cuerda zh/hi.
- **Fuente bíblica zh/hi (PREREQUISITO DE NACIMIENTO):** elegir y verificar contra fuente con declaración de procedencia la traducción dominio público de cada idioma — `[censar: traducción zh elegida + fuente verificada]` · `[censar: traducción hi elegida + fuente verificada]`. Precedentes de la casa: B01 (RV 1909, Almeida, KJV; himno con copyright deliberadamente evitado), B04 (KJV verificada contra fuente PD), B05 (Almeida rev. 1911 verificada contra bibliaalmeida.com, con la advertencia registrada contra la "Recebida" de reclamo ambiguo). **Si el censo no cierra una fuente verificable para un idioma, esa fila se aplaza con expediente — no se improvisa Escritura.**

---

## 2. Obra de la serie (ledger — plantilla)

| # | Hash | Obra |
|---|---|---|
| 1 | `[al nacer]` | ejemplar zh: timeline study según nivel declarado — `[censar: checkpoints, techo, capítulos]`; Escritura de la traducción verificada en §1; validador OK |
| 2 | `[al nacer]` | ejemplar hi: timeline study según nivel declarado — `[censar: checkpoints, techo, capítulos]`; Escritura de la traducción verificada en §1; validador OK |
| 3 | `[al nacer]` | **índice** `EXAMPLES-INDEX.md` (bump `[censar: versión vigente en disco +2 filas]`, filas zh/hi) + **LANGUAGES** (study 3/3 → 5/5) — **en el MISMO push que las filas 1–2, §3.5 en letra** (herencia `ee53785`; el breach `baa7b8c` nació de olvidar esta fila) |
| 4 | `[al nacer]` | batería (lock corpus study 3→5, subtests) + runner (lista explícita study 3→5, encabezado EXAMPLE-* 23→25) — `[censar: subtests, PR_FILES, lista explícita del runner]` |
| 5 | `(opcional, sujeto a censo)` | constancia del cierre N1 — **censo previo obligatorio de qué instrumento lo registra** (candidatos: LANGUAGES ya actualizado en la fila 3, índice, VISION §6.4). Nota contra el precedente mal heredado: **no existe contrato de batería zh/hi que convertir** — el expediente ARABIC era un test que fallaba a propósito (`assertNotEqual`, lock 4/5); para zh/hi no hay FAIL esperado que invertir, solo sumas al lock, al runner y a LANGUAGES. Si el censo no halla instrumento de cierre, la fila muere y el cierre se declara en esta acta |
| 6 | *(cierre)* | evidencia anotada + CHANGELOG + esta acta enmendada — el cierre viaja en este commit. **Tras el commit: push autoverificado (patrón B08, repetido en B09):** `git push origin main && git fetch origin && git rev-parse HEAD origin/main` — ambos iguales, verificación anotada en cinta; B12 recibe hash concreto sin casino |

Reglas para las filas 1–3, heredadas de los cadáveres B10 §4 y del breach B04 §5:
- Ni una cerca triple (```` ``` ````) dentro de bloques ejecutables; heredocs con terminador único.
- Todo `cp`, `sed`, ruta o fichero citado sale de `git ls-files`, jamás de memoria.
- Cierres con heredocs y parches reales con asserts — los comentarios `#` no cierran series.
- Un commit por ejemplar (precedente de nacimiento atómico de la serie B09: `4167db1` BASE y `1de98c6` CHILDREN-ENGLISH nacieron por separado); el CTA, si toca, se agenda para el engine sin robar minutos certificados (precedente del séptimo checkpoint ARABIC, herencia por paridad del gemelo BASE).
- **§3.5 en letra:** índice y ejemplares viajan en el mismo push — la fila 3 no es opcional ni posterior.
- **Escritura con fuente:** ninguna cuerda de texto bíblico zh/hi se escribe antes de que §1 haya verificado la traducción PD contra fuente (precedente B05: la advertencia de licencia se volvió decisión documentada antes de escribir).

---

## 3. Cadáveres previsibles (vacunas pre-cargadas)

1. **Nivel supuesto, nivel no censado** — si zh y hi se escriben con la anatomía del vecino en vez de la del propio: `[censar el nivel de cada uno, por separado]`. *Vacuna: la regla de anexo_ref se aplica por nivel declarado del ejemplar, no por uniformidad percibida de la familia.*
2. **Verde por vacuidad** — ya embalsamado en B10; su vacuna sigue vigente: el veredicto mide obra real.
3. **Placeholder ejecutado literal** — ya embalsamado en B10: si el bloque de cierre trae edits como comentarios, no nace commit de cierre. *Vacuna: asserts reales en heredocs.*
4. **Ledger que olvida al índice** — el único breach §3.5 de la historia de la casa (`baa7b8c`) nació de un parche de índice abortado que nadie alistó en el plan. *Vacuna: fila explícita de índice + LANGUAGES en el MISMO push que los ejemplares (herencia `ee53785`).*
5. **Mostrador equivocado** — pintar "37/37" es fabricar una expectativa contra el contador incorrecto: el precedente B10 (ARABIC) demuestra que la población suma **subtests al lock**, no tests de nivel superior (35/35 antes y después; subtests 22→23). *Vacuna: antes de pintar una expectativa, preguntar qué contador la alimenta — lección №12 en su forma B11.*
6. **Escritura con traducción no verificada** — la vía más cara de todas: ningún ejemplo de esta casa ha nacido con texto bíblico de fuente no verificada (B01 evitó hasta el himno con copyright), y las traducciones modernas zh/hi suelen tener reclamos vivos. *Vacuna: la traducción se elige y verifica contra fuente con declaración de procedencia ANTES de nacer la primera cuerda; sin fuente verificable, aplazamiento con expediente — la Embajada no canta letra prestada.*

Espacio para los cadáveres propios de la sesión: `[llenar en sesión — todo fracaso con su vacuna, ninguno sin entierro]`.

---

## 4. Verificaciones de cierre (plantilla)

- Batería: `[censar]` — esperado **35/35 con 25 subtests**: la población zh/hi suma ejemplares al lock del corpus (subtests, como ARABIC en B10 §3, fila 3); no nace dialecto nuevo ni batería negativa nueva que sume tests de nivel superior. **El número lo dicta el disco, no esta predicción.**
- Runner: `[censar]` — esperado **25/25 con study 5/5** (9 meditation + 5 study + 6 worship + 5 preaching); encabezado del runner 23→25. Misma reserva.
- Regresión sagrada: meditation, worship y preaching intactos — preaching 5/5 recién nacida en B10 no se toca.
- Ejemplares zh/hi: validador OK en ambos; cero restos de placeholders; índice `[censar: versión final]` sincrónico con disco; LANGUAGES study 5/5.
- **Fuentes zh/hi:** declaración de procedencia citada en ambos ejemplares; cero traducciones con reclamo ambiguo (patrón B05 aplicado a dos idiomas nuevos).

---

## 5. Cola B12 (propuesta, sujeta a decreto de apertura)

1. **Push dormido:** verificar la llegada del cierre B11 a origin/main como primer acto — si la sesión B11 cerró con el patrón de push autoverificado (§2, fila 6), B12 tendrá hash concreto en cinta; si no, B12 repite el protocolo de esta acta: el hash se identifica en disco como el commit posterior a la última obra de B11, nunca desde la cita de memoria. *(Errata de la v0.3 corregida: B10 no documentó su push en su §5 — ese §5 son verificaciones de cierre; la evidencia del push del cierre B10 vive en la cinta de esa sesión. El protocolo no cambia; la cita sí.)*
2. **Doble línea 5/5 completa:** si study cierra 5/5, la casa queda con ambas líneas de género completas — ninguna población pendiente de idioma salvo decisión nueva del mantenedor. La siguiente obra viva por valor es **profundidad**: la serie `study-romans` partes 2–8 (B05 §7.3 — la parte 2 ya tiene puente escrito en los tres idiomas N1).
3. **C2PA real como cargo de pipeline** — sin cambio de estatuto hasta que exista pipeline que publique.
4. **Cargos del mantenedor:** namespace GitHub (séptima acta en la cola), escaneo del PDF de firma.

---

## 6. Marcador final (plantilla)

`[censar]` — si todo nace: validador `[censar: versión corrida en sesión — v1.3.0 consta en el acta B10 §1 y §7, y se re-censa del disco]` hablando **cuatro** dialectos `[censar: confirmar contra corrida — los dialectos se cuentan por vertical (study/meditation/worship/preaching), no por idioma: zh/hi no añaden dialecto]` · **study 5/5 y preaching 5/5 — ambas líneas completas** · fuentes bíblicas zh/hi PD verificadas contra fuente · batería `[censar]` · runner `[censar]` · cierre N1 según el censo de la fila 5 · `[cadáveres de la sesión]`.

Cadena citada para B12: B10 cierre `[censar en Stage 0 B11: commit posterior a 6bf2f28 con CHANGELOG + acta, verificado en origin/main]` → obra B11 (`[hashes al nacer]`) → **cierre B11 = este commit**, cuyo hash B12 verificará contra origin/main en su primer comando — o recibirá de la cinta B11, autoverificada por el patrón de la fila 6.

---

## Nota de origen de la plantilla

Esqueleto derivado por cruce de `HANDOFF-ORIGINAL-B09.md` (cola original, ritual de apertura, cadena B08→B09) y `HANDOFF-ORIGINAL-B10.md` (estado final real: preaching 5/5, ARABIC cerrado, errata sentenciada, C2PA re-estatutado, cola §6). Todo `[censar]` es deuda de la sesión contra el disco; todo lo demás es cita verificada de las actas. La plantilla no sustituye el decreto: la sesión abre, censa, y solo entonces manda.

**Cadáver de la propia plantilla, con vacuna:** la versión 0.1 citó un hash de cierre B10 inexistente (`b032066`), fabricado de memoria. Vacuna: ningún hash entra a un acta sin haber salido de `git rev-parse` en la misma sesión que la escribe. El cadáver queda embalsamado aquí, arriba, donde nació.

**Segundo cadáver de la plantilla (v0.2), con vacuna:** el marcador final prometió "validador v1.3.0 hablando seis dialectos" — el conteo era un error de categoría: los dialectos del validador se cuentan por vertical, no por idioma (B10 §7 dice **cuatro**), y zh/hi no añaden ninguno. Vacuna: la misma regla que mata al hash falso aplica a versiones y conteos — todo dato del marcador final nace de `git ls-files` y del validador corrido en la propia sesión, o va marcado `[censar]`. Entierro doble: embalsamado aquí abajo, donde nació la cita.

**Tercer cadáver de la plantilla (v0.3), con vacuna:** v0.3 corrigió a v0.2 condenando de memoria — afirmó que v1.3.0 "no aparece en el acta B10 verificada" cuando el acta lo trae en §1 (censo de instrumentos) y §7 (marcador final); clasificó "seis" como inferencia adelantada cuando era error de categoría; pintó 37/37 contra el precedente subtests de B10 §5; y omitió índice + LANGUAGES del ledger, dejando la puerta abierta al único breach §3.5 posible de esta serie. Vacuna: **condenar un dato exige censar primero al condenado** — la autocrítica también se verifica contra disco, o es memoria disfrazada de rigor.

**Cuarto cadáver de la plantilla (micro, invisible, v0.3):** un guion suave U+00AD dormía dentro de "espe­rado" en §4 — invisible al ojo, letal para el `grep`: ninguna búsqueda de "esperado 37" habría hallado la cuerda. Vacuna: la cuerda crítica se reescribe entera, jamás se confía en que lo que se ve es lo que está.

**Quinto cadáver de la plantilla (v0.4), con vacuna:** el esqueleto censó niveles, anatomías, índice y contadores — y olvidó el insumo más caliente de la obra: **la Escritura misma**. Ninguna sesión de esta casa ha escrito texto bíblico sin verificar traducción PD contra fuente (B01 eligió traducciones y evitó hasta el himno con copyright; B04 verificó la KJV; B05 convirtió la advertencia de licencia en decisión documentada) — y justo zh/hi son los idiomas donde las traducciones modernas tienen reclamos vivos. Segunda omisión del mismo cadáver: el push del cierre quedó diferido a la cinta cuando la casa ya tenía patrón de autoverificación (estrenado B08, repetido B09). Vacuna: el censo de fuente es prerequisito de nacimiento igual que el censo de nivel, y el cierre se empuja y se verifica solo. El plan se audita entero, no solo la parte que ya sabe brillar.

---

**Verificación estructural de esta plantilla:** `grep -c '^## '` = **9** (subtítulo de casa + secciones 0–6 + nota de origen) — medido contra el texto presente. Tradición B02 reincorporada: la acta enmendada en sesión re-mide y declara su conteo al cerrar.
