# Checklist Doctrinal — Vertical Study (Estudio Teológico + Audio Bíblico)
## Ritmo Fuego Celestial AI

**Versión:** v1 · **Última actualización:** 2026-12-05
**Ubicación:** `legal/checklists/study-v1.md`
**Uso:** Lo aplica el revisor doctrinal (Nivel 1 contratado o Nivel 2 voluntario) a cada estudio/serie y a cada lectura bíblica de `ritmo-study` antes de publicar. Registrado en `_meta.doctrinal_review.checklist_ref`.
**Padre:** `legal/checklists/preaching-v1.md` (secciones 1-5 heredadas; extensiones propias: §§4b, 5b, 6).
**Fuente normativa:** ADR 0004 (`docs/decisions/0004-study-vertical.md`) — regla dura de copyright bíblico (§4), suelo niceno, N3 prohibido, consejos pastorales individualizados prohibidos, disclaimer extendido.

---

## 1. Fidelidad bíblica

- [ ] Citas bíblicas correctas: libro, capítulo, versículo exactos.
- [ ] La interpretación del pasaje no contradice el sentido del texto.
- [ ] Contexto histórico-literario del pasaje respetado (no se aíslan versículos).
- [ ] La aplicación derivada fluye legítimamente del texto (no eiségesis).
- [ ] En series multi-parte: cada parte es fiel a su pasaje Y a la arquitectura del libro completo (una serie no puede torcer un libro para que diga lo que la serie quiere).

## 2. Ortodoxia cristiana histórica — suelo niceno (ADR 0004 §5)

- [ ] Afirmaciones compatibles con el Credo Niceno (Trinidad, Encarnación, Resurrección). `ritmo-study` fija explícitamente el suelo en Niceno: es el piso, no el techo del debate.
- [ ] Sin negación implícita de la divinidad de Cristo o del Espíritu Santo.
- [ ] Sin sincretismo doctrinal (mezcla incompatible con prácticas ocultistas/new age).
- [ ] La salvación conforme al consenso histórico cristiano (gracia/fe, sin fórmula legalista ni antinomismo).

## 3. Humildad y autoridad (VISION §9.5 + extensiones ADR 0004)

- [ ] El contenido no atribuye autoridad espiritual al AI ni al guía.
- [ ] No presenta revelación privada ("Dios me dijo que...") fabricada por IA.
- [ ] Distingue interpretación devocional de doctrina obligatoria.
- [ ] No condena ni se burla de denominaciones cristianas legítimas ni de otras religiones.
- [ ] **DISPUTAS ETIQUETADAS:** todo tema disputado entre denominaciones (bautismo, escatología, gobierno eclesiástico, dones, etc.) se presenta como "postura que existe en el cristianismo", con su familia de posiciones — NUNCA como dogma único de la plataforma. Si el estudio toca una disputa, el episodio debe mostrar al menos la existencia del desacuerdo.
- [ ] **SIN CONSEJOS PASTORALES INDIVIDUALIZADOS:** el estudio enseña el texto; no prescribe ("debes casarte con...", "sal de tu iglesia", "toma esta decisión") — la aplicación es del tipo "el texto confronta al lector así", nunca un consejo personal dirigido a la situación íntima de alguien.
- [ ] **Disclaimer extendido SIEMPRE al cierre:** "Este estudio reflexiona desde la Escritura; no reemplaza a tu pastor ni a tu comunidad local." (La versión preaching del disclaimer queda corta para study: aquí se enseña denso durante series enteras.)

## 4. Idioma y traducción

- [ ] Terminología teológica equivalente al español fuente (justificación, santificación, gracia).
- [ ] Nombres bíblicos y de libros correctos en el idioma meta.
- [ ] Las metáforas no introducen sentidos ajenos al original.
- [ ] Registro respetuoso con la cultura del idioma meta.

## 4b. Copyright bíblico — REGLA DURA, BLOQUEANTE (ADR 0004 §4)

- [ ] Toda cita bíblica leída en audio usa EXCLUSIVAMENTE traducción de dominio público conforme a la tabla del ADR 0004 (es: RV 1909 · en: KJV · pt: Almeida · zh: CUV 1919 · ar: Van Dyck · fr: Segond 1874; hi: SIN traducción PD consolidada — bloqueado hasta asesoría legal).
- [ ] Toda traducción fuera de esa tabla requiere verificación documentada de copyright ANTES de generar audio.
- [ ] Metadata registra la fuente: `bible_translation_ref` (ej. "Reina-Valera 1909") + `copyright_status: "public_domain"`.
- [ ] Una casilla fallada aquí no produce "rejected": produce **NO GENERACIÓN** — el audio ni se produce.

## 5. Público y nivel de revisión

- [ ] Contenido apto para el público declarado (adultos; study no contempla variantes infantiles en v1 — un estudio para niños es preaching-infantil, no study).
- [ ] Sin manipulación emocional (chantaje espiritual, culpa).
- [ ] **N3 PROHIBIDO para `ritmo-study`** (ADR 0004 §5): el contenido denso exige revisión humana mínima **N2** — cualquier metadata de study con revisión N3 es error de clase no presentable.

## 6. Navegación de serie (exigencias estructurales del modo de consumo)

- [ ] Numeración determinista conforme al ADR: `study-{libro}-{nn}` (ej. `study-romanos-01`), estable entre partes y pronunciable en audio.
- [ ] Cada parte se sostiene sola (un oyente puede entrar por la parte 3) Y remite a la serie (quien entra por la 1 no recibe spoilers-violentos de la 5).
- [ ] Referencias cruzadas entre partes correctas ("en la parte anterior vimos...").

## 7. Registro

Firmar en `_meta.doctrinal_review`:

```json
"doctrinal_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "YYYY-MM-DD",
  "scope": ["study"],
  "checklist_ref": "legal/checklists/study-v1",
  "exceptions": [],
  "result": "approved"
}
```

Si alguna casilla falla: `result: "rejected"`, detallar en `exceptions` y escalar al mantenedor (NUNCA rechazar sin causa documentada, LEVEL-2-AGREEMENT §7). Si falla §4b (copyright): no hay `result` que registrar — el contenido no se genera.
