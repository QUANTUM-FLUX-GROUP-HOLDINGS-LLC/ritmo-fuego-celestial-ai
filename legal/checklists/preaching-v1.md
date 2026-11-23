# Checklist Doctrinal — Vertical Preaching (Predicaciones)
## Ritmo Fuego Celestial AI

**Versión:** v1 · **Última actualización:** 2026-11-23
**Ubicación:** `legal/checklists/preaching-v1.md`
**Uso:** Lo aplica el revisor doctrinal (Nivel 1 contratado o Nivel 2 voluntario) a cada sermón/preaching antes de publicar. Registrado en `_meta.doctrinal_review.checklist_ref`.

---

## 1. Fidelidad bíblica

- [ ] Citas bíblicas correctas: libro, capítulo, versículo exactos.
- [ ] La interpretación del pasaje no contradice el sentido del texto.
- [ ] Contexto histórico-literario del pasaje respetado (no se aíslan versículos).
- [ ] La aplicación derivada fluye legítimamente del texto (no eiségesis).

## 2. Ortodoxia cristiana histórica

- [ ] Afirmaciones compatibles con el Credo Apostólico/Niceno (Trinidad, Encarnación, Resurrección).
- [ ] Sin negación implícita de la divinidad de Cristo o del Espíritu Santo.
- [ ] Sin sincretismo doctrinal (mezcla incompatible con prácticas ocultistas/new age).
- [ ] La salvación se presenta conforme al consenso histórico cristiano (gracia/fe, sin formula legalista que anule la gracia ni antinomismo que anule el arrepentimiento).

## 3. Humildad y autoridad (VISION §9.5)

- [ ] El contenido no atribuye autoridad espiritual al AI ni al guía.
- [ ] No presenta revelación privada ("Dios me dijo que...") fabricada por IA.
- [ ] Distingue interpretación devocional de doctrina obligatoria.
- [ ] No condena ni se burla de denominaciones cristianas legítimas ni de otras religiones; se corrige con mansedumbre, sin ataque.
- [ ] Incluye el disclaimer teológico ("reflexión basada en la Escritura, no reemplaza la autoridad pastoral local").

## 4. Idioma y traducción

- [ ] Terminología teológica equivalente al español fuente (justificación, santificación, gracia).
- [ ] Nombres bíblicos y de libros correctos en el idioma meta.
- [ ] Las metáforas no introducen sentidos ajenos al original.
- [ ] Registro respetuoso con la cultura del idioma meta (no coloquialismos inapropiados para enseñanza).

## 5. Público y momento

- [ ] Contenido apto para el público declarado (familias / niños 6-10 / adolescentes 13-18 / adultos).
- [ ] En predicaciones infantiles: sin material que pueda atemorizar innecesariamente (infierno gráfico, violencia narrativa detallada).
- [ ] Sin contenido que explote culpa emocional o manipulación (chantaje espiritual).

## 6. Registro

Firmar en `_meta.doctrinal_review`:

```json
"doctrinal_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "YYYY-MM-DD",
  "scope": ["preaching"],
  "checklist_ref": "legal/checklists/preaching-v1",
  "exceptions": [],
  "result": "approved"
}
```

Si alguna casilla falla: `result: "rejected"`, detallar en `exceptions` y escalar al mantenedor (NUNCA rechazar sin causa documentada, LEVEL-2-AGREEMENT §7).
