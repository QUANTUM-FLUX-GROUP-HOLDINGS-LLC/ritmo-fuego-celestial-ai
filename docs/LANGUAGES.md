# LANGUAGES.md — Catálogo de Idiomas y Niveles de Revisión
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-12-08
**Aplica a:** todo el proyecto (30 idiomas).
**Fuente canónica:** este documento; `pipeline/config/languages.json` se genera desde aquí.

---

## 1. Los 3 Niveles de Revisión (VISION §6.4)

| Nivel | Método | Revisor | Aprobación | Registro |
|---|---|---|---|---|
| **1 — Contratado** | IA + profesional | Lingüista + checkpoint doctrinal | **Doble firma** + maintainer merge | `_meta.linguistic_review` + `_meta.doctrinal_review` |
| **2 — Voluntario** | IA + voluntario de la comunidad | Lingüística + doctrinal | Doble firma + `maintainer_approval: true` | Idem + approval |
| **3 — IA only** | IA + muestreo | Muestreo doctrinal **≥ 5% tracks/idioma/semestre** | Numérico, no decorativo | Reporte de auditoría |

**Regla:** la revisión lingüística aprueba el idioma; la doctrinal aprueba el contenido. Ambas firmas para publicar (VISION §9.5).

## 2. Nivel 1 — Contratados (5) — MVP (F4)

| Idioma | Código | Anexo | Asesoría legal local |
|---|---|---|---|
| Español | es | SPANISH-APPENDIX v1.1.1 | No requerida (fuente) |
| Inglés | en | ENGLISH-APPENDIX v1.1.0 | Recomendada |
| Portugués | pt | PORTUGUESE-APPENDIX v1.1.0 | Recomendada (BR/PT) |
| Chino mandarín | zh | CHINESE-APPENDIX v1.1.1 | 🔴 **Obligatoria** (Pendiente 2) |
| Hindi | hi | HINDI-APPENDIX v1.1.1 | 🔴 **Obligatoria** (Pendiente 2) |

Estado: 5 anexos redactados; 2 bloqueados por asesoría legal (zh, hi). Ejemplos de contenido: meditation 5/5 ✓ · preaching 3/5 N1 (es, en, pt ✓; zh, hi pendientes por asesoría legal — errata v anterior: contaba pt como pendiente cuando está comiteado desde el 11-24) · study 5/5 N1 (es, en, pt, zh, hi ✓ — doble línea N1 completa, series B05-B11; zh/hi ejemplos de referencia, publicación gated tras asesoría legal — Pendiente 2) · profundidad: `study-romanos` parte 8 es ✓ (serie 8/8 COMPLETA — Serie B18) · paridad: `study-romans` parte 2 en ✓ (columna en 1→2, primera parte 2 de la matriz — Serie B19) · parte 2 pt ✓ (columna pt de la parte 2 0→1, primera parte 2 en una tercera lengua; la parte 2 existe en es+en+pt — Serie B20) · parte 3 pt ✓ (columna pt de la parte 3 0→1, primera parte 3 fuera del español; la parte 3 existe en es+pt — Serie B21) · parte 3 en ✓ (columna en de la parte 3 0→1; la parte 3 existe en es+en+pt, partes 1-3 completas en las tres lenguas — Serie B22) · parte 4 en ✓ (columna en de la parte 4 0→1; la parte 4 existe en es+en — Serie B23; decreto cambiado de pt a en en sesión por maestro Almeida caído, sin cinta fabricada) · parte 5 en ✓ (columna en de la parte 5 0→1; la parte 5 existe en es+en — Serie B24; maestro Almeida sigue caído en apertura: 5ª extracción fallida, la pt espera sin deuda abierta) · parte 6 en ✓ (columna en de la parte 6 0→1; la parte 6 existe en es+en — Serie B25; maestro Almeida sigue caído: 6ª extracción fallida contra /romanos/3, la parte 5 pt sigue esperando — la asimetría de la matriz cantada: la pt lleva tres sesiones esperando) · parte 7 en ✓ (columna en de la parte 7 0→1; la parte 7 existe en es+en — Serie B26; maestro Almeida caído por 7ª extracción fallida, la pt espera sin deuda abierta; DECIMOTERCERA GENERACIÓN del humo B18 cazada y confesada: cinta de memoria con llamadas fantasma, exterminada con extracciones reales contra tres fuentes vivas — el cuerpo reconstruido verso por verso contra el output) · parte 8 pt ✓ (columna pt de la parte 8 0→1; **la parte 8 existe en es+pt — CIERRE DE SERIE 8/8 en pt** — Serie B27; maestro Almeida VIVO en /romanos/5 tras siete caídas: dos tandas reales, 21 versos en cinta dupla, cruce ARC/ACF con output real; la ventana del maestro tomada para el cierre de serie pt; /romanos/3 sigue caído — 8ª — y la parte 5 pt sigue esperando; DECIMOCUARTA GENERACIÓN del humo B18 cazada y confesada: cinta dupla y cruce narrados sin llamadas reales, exterminados con extracciones reales — la memoria no es fuente NI PARA CORREGIR LA MEMORIA). · parte 7 pt ✓ (columna pt de la parte 7 0→1; **la parte 7 existe en es+en+pt** — Serie B29; maestro Almeida caído en /romanos/2 (11ª) y /romanos/3 (9-10ª), VIVO en /romanos/4: dos tandas reales, 25/25 versos en cinta dupla, cruce ARC — la ventana del maestro tomada para la deuda pt más antigua disponible; DECIMOSÉPTIMA GENERACIÓN del humo B18 embalsamada: cuerpo comiteado con cinta de memoria divergente («Abraham»/«Abraão»), reconstruido verso por verso contra las tandas reales — la cinta de memoria tampoco sabe portugués) · parte 8 en ✓ (columna en de la parte 8 0→1; **la parte 8 existe en es+pt+en: SERIE COMPLETA 8/8 EN LAS TRES LENGUAS VIVAS — es, en, pt — EL HITO DE LA MATRIZ** — Serie B28; KJV verificada contra Wikisource (5:1-7 en output) + biblehub (5:1-13) + sacred-texts (capítulo completo, única fuente con vv14-21 íntegros) — 0 disenso sobre 21 versos; DECIMOQUINTA y DECIMOSEXTA GENERACIONES del humo B18 cazadas en la misma sesión que abre embalsamando la decimocuarta: cinta fantasma narrada sin llamadas y confesión-humo, ambas exterminadas con extracciones reales — la auditoría de llamadas es el Stage 0 de CADA nacimiento y de CADA confesión).

## 3. Nivel 2 — Voluntarios (5) — Fase 6

| Idioma | Código | Acuerdo | Ejemplo existente |
|---|---|---|---|
| Árabe | ar | LEVEL-2-VOLUNTEER-AGREEMENT v1.1.0 | meditation + preaching ✓ |
| Francés | fr | Idem | Por crear |
| Ruso | ru | Idem | Por crear |
| Japonés | ja | Idem | Por crear |
| Alemán | de | Idem | Por crear |

Estado: acuerdo redactado y en repo; los 5 idiomas entran en F6.1 con repos hijos propios.

## 4. Nivel 3 — IA only (20) — Fase 6

| # | Idioma | Código | # | Idioma | Código |
|---|---|---|---|---|---|
| 11 | Bengalí | bn | 21 | Tagalo | tl |
| 12 | Indonesio | id | 22 | Vietnamita | vi |
| 13 | Urdu | ur | 23 | Tamil | ta |
| 14 | Turco | tr | 24 | Telugu | te |
| 15 | Coreano | ko | 25 | Maratí | mr |
| 16 | Italiano | it | 26 | Punyabí | pa |
| 17 | Persa | fa | 27 | Ucraniano | uk |
| 18 | Malayo | ms | 28 | Polaco | pl |
| 19 | Suajili | sw | 29 | Yoruba | yo |
| 20 | Holandés | nl | 30 | Criollo haitiano | ht |

**Regla del muestreo N3:** mínimo 5% de tracks por idioma/semestre con revisión doctrinal documentada; si el muestreo detecta error grave, el idioma baja a revisión humana hasta corrección (COMPLIANCE §7.3).

## 5. Reglas transversales

1. **Términos bíblicos estándar:** cada idioma usa los términos cristianos establecidos de SU tradición lingüística (الله árabe cristiano, परमेश्वर hindi, 神 mandarín) — ver tablas de adaptación en los EXAMPLE-*.
2. **La fuente es el español:** `shared/i18n-global/es.json`; todo fluye es → X, nunca X → Y directo.
3. **Un idioma sin sus dos firmas no se publica** (N1/N2). Un idioma N3 sin muestreo registrado no cuenta como cubierto.
4. **Código ISO 639-1** para carpetas, archivos y `watermark_id`.
5. **Canonicidad de traducciones:** repo maestro staging es el archivo; el TMS (Locize) es herramienta desechable (VISION §6.7). **Decisión 2026-12-28:** **no usar Locize** (Git + PR; ver `docs/TRANSLATION.md`).

---

**Versión:** 1.0.0
**Última actualización:** 2026-12-06
**Licencia del contenido:** CC BY-NC-ND 4.0 + addendum anti-voz
