# ADR 0001 — Micros por vertical + Shell con régimen propio
## Ritmo Fuego Celestial AI

**Estado:** Aceptado
**Fecha:** 2026-11-23
**Decisor(es):** Mantenedor (Quantum Flux Group Holdings LLC)

---

## Contexto

El repositorio anterior colapsó por dos razones estructurales:

1. El generador de video creaba carpetas mezcladas (audio, video, letras, imagen, código) y el **código del generador se mezcló entre verticales** (música, predicaciones, meditaciones), haciendo imposible separarlas después.
2. Una sola SPA monolítica hacía que cada mejora de una vertical rompiera a las demás, y un fallo tiraba todo el producto.

Además, el proyecto tiene tres experiencias de usuario radicalmente distintas (música de adoración en 52 géneros, predicaciones de 20-40 min, meditaciones susurradas de 3-7 min) con identidades visuales propias, lo que desaconseja una UI unificada.

## Decisión

1. **Organizar el producto en cuatro piezas: tres micros independientes + un shell.**
   - `ritmo-worship`, `ritmo-preaching`, `ritmo-meditation`: unidades autónomas de producto, extraíbles y funcionales por sí mismas.
   - Shell (raíz del repo): capa fina de descubrimiento y salud global. **No es producto.**
2. **Aislamiento por espacios, no por nombres.** Las prohibiciones rigen el espacio `micros/{micro}/` y sus fronteras; que un archivo se llame igual en dos espacios no implica dependencia.
3. **Frontera cerrada shell↔micros:** la única comunicación es **fetch de JSON por HTTP** (health.json, index.json, manifests). Cero imports de código en ambas direcciones, verificada por ESLint, Stylelint, dependency-cruiser y CI (ROADMAP F3.5).
4. **Regla de oro del generador:** "Lo que el generador crea junto, debe poder separarse junto" — cada carpeta generada por track es autónoma (copiable a USB/Archive.org) y cada micro tiene su propio `generator/` interno, aceptando deliberadamente la duplicación de código como precio de la independencia.
5. **Solo cambia la ruta:** al extraer un micro, lo único que se edita es su `config.json`; todas las URLs se construyen desde ahí, nunca hardcodeadas.

## Consecuencias

**Positivas:**
- Cada vertical evoluciona, falla y se despliega sin arrastrar a las demás (degradación elegante).
- El shell puede caer entero y los 3 micros siguen funcionando; un micro puede caer y el shell sirve los demás.
- Extraer un micro a un repo nuevo es una copia de carpeta + cambio de config.json.
- Los criterios de aceptación son mecánicos (VISION §2.4, §2.6.4): borrar `micros/` no rompe el shell; borrar la raíz no rompe los micros.

**Negativas / costos aceptados:**
- Duplicación de código entre micros (generator/, engines): **aceptada explícitamente** — es el precio de la independencia.
- Tres i18n/ de UI separados (90 archivos JSON en escala) en vez de uno central de UI: solo los textos legales son globales (`shared/i18n-global/`).
- El tooling de enforcement es requisito, no opcional: sin ESLint+CI el aislamiento se erosiona y vuelve el colapso del repo anterior.

## Alternativas descartadas

- **Monorepo SPA unificada:** reintroduce el acoplamiento que mató al repo anterior; imposibilita la identidad visual por vertical.
- **Repos separados por micro:** complica el shell (cross-repo health registry), el staging y los permisos de revisores; el aislamiento por espacios dentro de un repo da lo mismo con menos overhead.
- **Submódulos git:** prohibidos explícitamente (VISION §6.9) — consolidación por copias reales, no punteros frágiles.

## Relacionados

- VISION §2 (arquitectura de 4 piezas), §2.6 (shell), §3 (generador)
- ROADMAP F3 (micros MVP + tooling de enforcement)
- ADR 0002 (AudioSeal), ADR 0003 (C2PA)

---

> **Enmienda (2026-12-05):** las menciones de Quantum Flux Group Holdings LLC como decisor/titular en este ADR se conservan como registro histórico. La titularidad y contraparte vigente es **Ritmo Fuego Celestial AI LLC** (Delaware) — ver ADR 0003, Enmienda 2, y CHANGELOG [2026-12-05].
