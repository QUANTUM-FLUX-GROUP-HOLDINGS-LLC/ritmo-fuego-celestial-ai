# Checklist Doctrinal — Vertical Meditation (Meditaciones)
## Ritmo Fuego Celestial AI

**Versión:** v1 · **Última actualización:** 2026-11-23
**Ubicación:** `legal/checklists/meditation-v1.md`
**Uso:** Lo aplica el revisor doctrinal a cada meditación antes de publicar. Registrado en `_meta.doctrinal_review.checklist_ref`.

---

## 1. Fidelidad bíblica

- [ ] Citas correctas: libro, capítulo, versículo, texto razonablemente fiel a la traducción canónica en el idioma meta.
- [ ] Los versículos elegidos apoyan realmente el tema declarado (descanso, esperanza, paz).
- [ ] Sin "versículos inventados" ni citas parciales deformadas.
- [ ] Silencio/guía usan la Escritura como fuente de autoridad, no sentimientos propios.

## 2. Ortodoxia y dirección espiritual

- [ ] Compatibilidad con el Credo histórico (persona y obra de Cristo).
- [ ] La meditación dirige al usuario hacia Dios (verso/cristo), no hacia vacío autorreferencial.
- [ ] Sin elementos de otras tradiciones (visualización de entidades, mantras no bíblicos, energía cósmica).
- [ ] Sin promesas materiales garantizadas ("si descansas, Dios te dará X").

## 3. Humildad y autoridad (VISION §9.5)

- [ ] La guía no dice "yo te sostengo", "te ordeno descansar" — atribución a Dios.
- [ ] Sin revelación privada generada ("Dios me mostró que tu noche será buena").
- [ ] Disclaimer teológico incluido (no reemplaza acompañamiento pastoral, terapia ni cuidados médicos).
- [ ] **Importante:** sin promesas de curación física/mental. Sin consejos médicos/psicológicos encubiertos. En crisis evidente, la meditación remite a ayuda profesional/local.

## 4. Idioma y traducción

- [ ] Términos devocionales equivalentes (Señor/देव/神/allah según tradición cristiana del idioma).
- [ ] Metáforas de descanso naturales en el idioma meta.
- [ ] Nombres bíblicos correctos.

## 5. Público y momento

- [ ] Apto para el momento declarado (dormir / madrugar / noche / pausa).
- [ ] Ratio silencio/voz respetado (≥ 50% silencio).
- [ ] Audiencia infantil (4-8): lenguaje sencillo, sin conceptos que generen ansiedad, duración corta.
- [ ] Audiencia teen (13-18): temas de identidad/autoestima tratados con cuidado, sin prescripción espiritual simplista de problemas complejos.
- [ ] Sin contenido que aproveche estados de vulnerabilidad para persuasión doctrinal coercitiva.

## 6. Registro

```json
"doctrinal_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "YYYY-MM-DD",
  "scope": ["meditation"],
  "checklist_ref": "legal/checklists/meditation-v1",
  "exceptions": [],
  "result": "approved"
}
```

Fallas → `result: "rejected"` + detalles en `exceptions` + escalar al mantenedor.
