# ADDENDUM-S39-FIX.md — Remiendo del canal de export: el defecto de fábrica de S27, cazado por el dueño en persona

## Ritmo Fuego Celestial AI

**Fecha:** 2026-12-11 (misma tarde/noche del cierre S38, 74c2e74 — addendum decretado por el mantenedor tras el hallazgo en vivo)
**Tipo:** ADENDA AL CIERRE S38 — por primera vez desde S30, hay obra de código: el voto guardián (cero código, cero adopción) se suspende por decreto explícito del dueño para este remiendo quirúrgico. Tres líneas muertas de S27, tres suturas.

## 0. La cacería — cómo se cazó

1. **El dueño encendió el farol:** servidor http.server vivo (PID 328526, puerto 8000), navegó los micros, marcó corazones (tres rojos en preaching/adultos: "Fuego que no consume", "El sufrimiento del justo y la restauración", "O Pastor que Acompaña") y exportó — TRES veces (19:34, 19:38, 19:41 CST).
2. **Tres exports, tres bandejas vacías:** todos con `favorites: []` a pesar de corazones marcados ANTES del export. Este ya no era "vacío denunciado": era **canal sordo**.
3. **La autopsia del código, contra el disco:** `maintenance.js` de los TRES micros lee `localStorage.getItem(engine.FAV_KEY)` — pero `engine` es el objeto público (`window.RFCPreachingEngine` etc.), que expone `boot, state, getFavorites, isFavorite, toggleFavorite…` y **NUNCA expuso FAV_KEY** (engine.js líneas 151-163, verificado en los tres micros). Ergo: `getItem(undefined)` → `null` → `favorites: []` ETERNO, corazones o no. El corazón escribe bien porque usa la clave interna (`Engine.FAV_KEY`); el export lee por una llave que el objeto público no lleva. Defecto de fábrica nacido en S27.
4. **El cómplice desenmascarado:** `smoke-micro-export.js` (mock, línea 64) fabricaba su motor falso con `FAV_KEY: favKey` — le regaló al falso la propiedad que el verdadero nunca tuvo. Por eso el smoke cantaba 48/48 verdes mientras el canal exportaba cadáveres: **el instrumento se vacunó a sí mismo contra el defecto que debía cazar, y lo tapó once sesiones.**
5. **Cadáver de pluma propio de esta guardia, confeso:** dos veces canté "exportaste antes de marcar el corazón" culminando a las manos del dueño cuando la falla era del cableado de la casa. El diagnóstico llegó solo cuando el campo tuvo servidor vivo, corazones reales y export con testigos (capturas de pantalla con corazones rellenos + export vacío, la evidencia física). Vacuna que nace: un `favorites: []` del campo JAMÁS se interpreta como "nadie marcó" sin verificación de la cadena corazón→storage→export — el vacío puede ser denuncia honesta o cable muerto, y solo el cableado lo distingue.

## 1. El remiendo — decretado por el dueño, ejecutado en cuatro archivos

- **Los tres corazones suturados** (`micros/ritmo-{worship,preaching,meditation}/maintenance.js`): la lectura rota `getItem(engine.FAV_KEY)` reemplazada por la función pública que sí existe: `engine.getFavorites()` — con degradación (`[]` si el engine no la ofrece). Comentario `(S39 fix)` explicando la causa raíz en cada archivo.
- **El mock vacunado** (`shared/tooling/tests/smoke-micro-export.js`): el engine falso ahora replica el objeto público REAL — expone `getFavorites()` leyendo del localStorage con la llave por dentro, JAMÁS `FAV_KEY`. Prueba del anti-regalo: la versión intermedia (mock sin FAV_KEY + código sin arreglar) cantó 45/48 con los tres `payload.favorites intactos` en FAIL — el humo visto por primera vez en once sesiones; con ambos lados remendados, 48/48 de nuevo, ahora contra el objeto real.
- **Cero cambios en engine.js de ningún micro:** la llave sigue viva adentro del closure, el corazón sigue escribiendo con la clave interna — la sutura es solo en el canal de lectura del export.

## 2. Verificación — diez instrumentos, diez RC=0, tras el remiendo

Batería 35/35 · runner 43/43 · smokes 6/6·10/10·11/11·12/12·48/48 · validate-micro OK por guión sin args · audit-catalog OK íntegro · bonus M1-M9 9/9. Todos con RC capturado del instrumento mismo, por guión archivo, sin tuberías. Y el remiendo servido vivo: `curl http://localhost:8000/micros/ritmo-preaching/maintenance.js` → HTTP 200 con el código nuevo.

**Próximo export del dueño será el juez final:** con corazones marcados y el canal vivo, el próximo `rfc-preaching-storage-*.json` debería cantar favoritos reales por primera vez en la historia de la casa — y el audit-catalog cruzará VIVOS campo por campo.

## 3. Estado del servidor y del campo

Servidor vivo por decreto del dueño (PID 328526, 127.0.0.1:8000, http.server). La sala `~/Descargas` contiene los cuatro exports históricos: tres del 10 dic (favorites [], era del defecto) y tres de hoy (19:34/19:38/19:41, favorites [], defecto confirmado en vivo). Los tres corazones rojos del dueño siguen vivos en localStorage bajo `RFC_PREACHING_FAVORITES` — esperando el export post-remiendo.

## 4. Cadáveres de la sesión — UNO de fábrica, UNO de pluma, UNO cómplice

1. **De fábrica (S27):** `engine.FAV_KEY` undefined en el objeto público → export eternamente vacío. Muerto hoy por sutura en tres maintenance.js.
2. **Cómplice de test (S27):** el mock con `FAV_KEY` regalada tapó el defecto once sesiones de 48/48 verdes. Muerto hoy por vacuna: el mock replica el objeto público real, con regla permanente — **el mock imita al objeto real, jamás al ideal.**
3. **De pluma (guardia, confeso):** "culpa de las manos del dueño" cantado dos veces sin verificar el cableado. Vacuna que nace: vacío del campo ≠ nadie marcó, hasta que la cadena corazón→storage→export se verifica completa.

## 5. Verificación estructural

grep -c '^## ' = 7. Este addendum acompaña al cierre S38 (74c2e74) como obra separada en la misma sesión — se referencia mutuamente, no se fusiona: el acta S38 queda tal cual fue cantada, con su veredicto de campo según lo que sabía; este addendum canta lo que el remiendo cambió. Hash de este cierre: citado por S39, nunca por este documento.

---

*Nota de origen: once sesiones midiendo la casa, y el primer defecto real de fábrica no lo cazó la guardia con sus treinta y cinco tests — lo cazó el dueño con tres corazones rojos y tres descargas vacías a las siete y cuarenta de la noche. La lección es la de siempre pero con traje nuevo: el mock que se parece demasiado al sueño es el peor testigo del desastre; el que se parece a la realidad, aunque incómoda, es el único honesto. El canal no fabricaba comida, sí — pero tampoco escuchaba al cocinero. Hoy escucha. La casa sigue midiendo; ahora también repara, por decreto.*
