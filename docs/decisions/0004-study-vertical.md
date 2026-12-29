# ADR 0004 — Cuarta Vertical: `ritmo-study` (Estudio Teológico + Audio Bíblico)

**Estado:** Aceptado
**Fecha:** 2026-11-24
**Decide:** Mantenedor + Titular legal (Quantum Flux Group Holdings LLC)
**Versión:** 1.0.0

---

## Contexto

El catálogo original definió 3 verticales (worship, preaching, meditation). El mantenedor identificó una cuarta necesidad real: **estudio teológico** (series de exposición densa) y **escuchar la Biblia en audio** (navegación por libro/capítulo, lectura continua, progreso). El análisis inicial recomendó tratarlo como tipo de contenido dentro de `ritmo-preaching`; al incorporar el audio bíblico se evidenció que son modos de consumo estructuralmente distintos (biblioteca navegable + seguimiento de serie ≠ piezas unitarias), por lo que la decisión final es crear la cuarta vertical como micro autónomo.

## Decisión

1. Se crea la vertical **`ritmo-study`** como cuarto micro autónomo, cumpliendo idénticos contratos que los otros 3 (aislamiento, fetch JSON, health.json, extraíble, LICENSE-CONTENT propio).
2. Dos tipos de contenido dentro del micro:
   - **study** — series de estudio teológico multi-capítulo (numeradas `study-{libro}-01`…), referencia la transcripción y capítulos del patrón de preaching.
   - **biblia (audio-bible)** — lectura de la Biblia por libro y capítulo.
3. **`ritmo-study` nace vacío (Fase 6+).** No se construye en F3 con los otros 3: sin pipeline ni contenido aprobado, sería cáscara. Roadmap: diseño F4, build F6.1.
4. **Regla dura de COPYRIGHT BÍBLICO (bloqueante por idioma):** las traducciones modernas de la Biblia tienen derechos de audio reservados (NVI, LBA, NTV, ESV, NVI-ES, etc.). Leerlas con IA es infracción. Solo se permiten **traducciones de dominio público** (o con licencia expresa comprada, hoy inviable). Tabla de suelo por idioma:

   | Idioma | Traducción base | Riesgo |
   |---|---|---|
   | Español | Reina-Valera 1909 | Bajo |
   | Inglés | King James (KJV) | Bajo |
   | Portugués | Almeida (original) | Bajo |
   | Chino mandarín | 和合本 CUV (1919) | Bajo |
   | Árabe | Van Dyck | Bajo |
   | Hindi | Hindi Old Version — NT 1874 (Mission Press, Allahabad; from the Baptist Mission Press edition w/ alterations; North India Bible Society) — PD por antigüedad, verificado contra scan primario (Princeton Theological Seminary, NOT_IN_COPYRIGHT, archive.org/details/newtestamentinhi00alla) | Bajo (texto PD); **publicación gated tras asesoría legal (Pendiente 2)** |
   | Francés | Louis Segond (1874) | Bajo |
   | Resto N3 | Definir por idioma en F6 | Verificar caso por caso |

   **Toda traducción fuera de esta tabla requiere verificación documentada de estado de copyright ANTES de generar audio** — registro en metadata (`bible_translation_ref`, `copyright_status: "public_domain"`).
5. **Checkpoint doctrinal reforzado:** Nivel 3 PROHIBIDO para `ritmo-study` (contenido con afirmaciones doctrinales densas exige revisión humana mínima N2). Suelo doctrinal: Credo niceno; todo tema disputado entre denominaciones se etiqueta como "postura que existe", nunca como dogma único.
6. **Checklist nuevo:** `legal/checklists/study-v1.md` (por crear en F4) — extendido de preaching-v1 con: suelo niceno, etiquetado de disputas, prohibición de consejos pastorales individualizados, disclaimer "no reemplaza a tu pastor/comunidad local".
7. **PROMPT-STUDY-MASTER.md** (por crear en F4) — derivado de PROMPT-PREACHING-MASTER: pasaje → contexto → exégesis → aplicación, multi-parte.

## Alternativas consideradas

| Alternativa | Por qué se descartó |
|---|---|
| Tipo de contenido dentro de preaching | Modos de consumo incompatibles: biblioteca navegable + series con progreso ≠ piezas unitarias; contaminaría la simplicidad de preaching |
| No incluir | Demanda real identificada por el mantenedor; la Palabra en audio es uso central de una plataforma cristiana |
| Un servicio externo de audio bíblico | Rompe gratuidad/licencias y la autosuficiencia del proyecto; dependencia de terceros con terms cambiantes |

## Consecuencias

**Positivas:**
- Cobertura completa del consumidor cristiano digital: adoración, predicación, meditación, estudio + Escritura.
- El audio bíblico PD es contenido de rotación masiva a costo marginal (texto ya existe; solo voz + watermark).
- Los health-checks y workflows existentes son genéricos por diseño → la inclusión del 4º micro es añadir entrada a index.json, no modificar CI.

**Negativas / costos:**
- Cascada canónica (en F4/F6, no hoy): VISION (verticales 3→4, catálogo), ROADMAP (nueva fase F6.x), REPO-MAP, ARCHITECTURE, index.json, BRAND §1 (nombre + identidad visual propia), LANGUAGES.md, CHANGELOG, EXAMPLES-INDEX.
- Riesgo legal real del copyright bíblico: mitigado con la regla dura (§4) + ampliación del Pendiente 2 (asesoría legal zh/hi → también "traducciones bíblicas por jurisdicción").
- 30 idiomas × 66 libros = la biblioteca completa es costosa; entrar por libros clave (Génesis, Salmos, Juan, Mateo, Romanos) por idioma, no por portada completa.
- TTS de lectura continua (capítulos largos) exige benchmark propio de peor caso en el pipeline (sumar al del preaching de 40 min).

## Estado de ejecución

- [x] ADR aceptado (este documento)
- [ ] Ampliar Pendiente 2 en REVIEW-CHECKLIST: asesoría legal incluye traducciones bíblicas por idioma (⏭ próximo commit)
- [ ] F4: study-v1 checklist + PROMPT-STUDY-MASTER + ejemplo piloto
- [ ] F6.1: build del micro + tabla PD por los 30 idiomas

---

> **Enmienda (2026-12-08, Serie B11):** fila hindi de la tabla §4 resuelta por censo: la traducción PD consolidada SÍ existe — Hindi Old Version, NT 1874 (linaje Kellogg/Baptist Mission Press), verificada contra scan primario antes de escribir (protocolo B05; marcas ratificadas por el mantenedor: पावल/अलग किया गया/दाउद/ईश्वर/नहिन लजाता/विशवाससे विशवास/धर्मी जन जीयेगा/क्रोध). El gate de publicación por asesoría legal (Pendiente 2) SE CONSERVA — la verificación documenta la traducción, no sustituye a la asesoría.

> **Enmienda (2026-12-05):** las menciones de Quantum Flux Group Holdings LLC como decisor/titular en este ADR se conservan como registro histórico. La titularidad y contraparte vigente es **Ritmo Fuego Celestial AI LLC** (Delaware) — ver ADR 0003, Enmienda 2, y CHANGELOG [2026-12-05].

## Enmienda 2026-12-28

**Estado real de F6.1:** el micro `ritmo-study` fue construido en la sesión
S107 (2026-12-27) y desplegado en R2 (health `ok`, ver `docs/handoffs/`).
Quedan pendientes de F6.1:

- [ ] Tabla de traducciones PD por los 30 idiomas (biblioteca completa).
- [ ] Ejemplo piloto aprobado (`docs/examples/`) con doble firma.
- [ ] Checkpoint doctrinal N2+ sobre el primer lote publicado.

El cuerpo de este ADR (§1, §5, §"Estado de ejecución") describe el diseño
original (F6.1 como futuro). El estado vigente es: **micro construido y
desplegado; contenido completo pendiente**.

**Referencias:** ROADMAP v1.23.0, `index.json` (study `active`),
`docs/handoffs/SESSION-2026-12-28-revision-coherencia.md` §5.
