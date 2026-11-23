# Checklist Doctrinal — Vertical Worship (Música/Letras)
## Ritmo Fuego Celestial AI

**Versión:** v1 · **Última actualización:** 2026-11-23
**Ubicación:** `legal/checklists/worship-v1.md`
**Uso:** Lo aplica el revisor doctrinal a cada letra de canción antes de publicar. Registrado en `_meta.doctrinal_review.checklist_ref`. Complementa (no reemplaza) los filtros de contenido de `docs/prompts/LYRICS-GUIDELINES.md` (violencia, weapons, platform).

---

## 1. Fidelidad bíblica (cuando cite o aluda a la Escritura)

- [ ] Alusiones bíblicas correctas (el trono, el cordero, la roca, refugio).
- [ ] Las imágenes de la letra no contradicen su fuente bíblica.
- [ ] Sin combinar imaginería bíblica con elementos ajenos (ocultismo, cosmología New Age).

## 2. Ortodoxia en la letra

- [ ] Dirigida a Dios / acerca de Dios conforme al Credo histórico (Trinidad, Cristo Señor).
- [ ] Sin deificar elementos creados (la AI, la naturaleza, el ser humano, el artista).
- [ ] **Red flag del corpus:** frases tipo "el poder de la AI te detrona", "la IA te salvará" — la tecnología es herramienta, nunca sujeto de poder espiritual. PROHIBIDO.
- [ ] La adoración no se centra en la experiencia del oyente como fin último (consumismo espiritual); glorifica a Dios.
- [ ] Sin sincretismo (invocaciones a entidades, prácticas ocultistas).

## 3. Humildad y transparencia (VISION §9.5)

- [ ] La letra no simula testimonio personal verdadero del AI o de una persona real ("cuando pasé por eso...") — testimonios narrativos deben ser genéricos/exemplarizantes, no biografías fingidas.
- [ ] No promete resultados garantizados por fe ("danza y tus deudas desaparecen").
- [ ] No manipula con miedo (amenazas de maldición, terror escatológico gráfico).
- [ ] Respeta denominaciones cristianas legítimas y otras religiones (sin burla ni ataque).

## 4. Idioma y traducción

- [ ] Términos de alabanza equivalentes (Señor / Dios / Allah / 神 según la tradición cristiana del idioma).
- [ ] El ritmo/rima del idioma meta no deforme el sentido teológico.
- [ ] Sin coloquialismos que banalicen lo sagrado en el idioma meta.

## 5. Contenido y filtros de plataforma (交叉 LYRICS-GUIDELINES)

- [ ] Sin armas, violencia gráfica, consumo de drogas ni referencias sexuales (tablas §3 y §8 de LYRICS-GUIDELINES).
- [ ] Sin onomatopeyas de violencia ("¡Blam!").
- [ ] Género musical no arrastra estética contraria al contenido (Trap gospel sin estética narco, Metal sin imaginería infernal como veneración).
- [ ] Duración 2-5 min por track; tone coherente con la tabla §2.1 de VISION.

## 6. Registro

```json
"doctrinal_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "YYYY-MM-DD",
  "scope": ["worship"],
  "checklist_ref": "legal/checklists/worship-v1",
  "exceptions": [],
  "result": "approved"
}
```

Fallas → `result: "rejected"` + detalles + escalar.
