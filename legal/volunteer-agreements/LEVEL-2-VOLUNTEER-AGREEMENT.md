# LEVEL-2-VOLUNTEER-AGREEMENT.md — Acuerdo de Revisor Voluntario (Nivel 2)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1 · **Última actualización:** 2026-11-23
**Aplica a:** idiomas Nivel 2 — ar, fr, ru, ja, de (VISION §6.4)
**Cierra la referencia:** `acuerdo-voluntario-nivel2-2026-001`
**Estado:** 🔴 Pendiente (sin contrato firmado; acuerdo marco Nivel 2 para 5 idiomas)

---

## 1. Partes

- **Contratante:** **Ritmo Fuego Celestial AI LLC** (Delaware, EE. UU.), operadora de Ritmo Fuego Celestial AI ("el Proyecto").
- **Voluntario:** ______________________________, hablante nativo de ______________, domicilio ______________________________.

---

## 2. Objeto

Revisión **no remunerada** de traducciones (lingüística) y checkpoint doctrinal para su idioma.

**Diferencia con Nivel 1:** sin tarifa, sin anexo individual, y la aprobación requiere además el visto bueno del mantenedor (`maintainer_approval`).

---

## 3. Alcance

3.1 **Lingüístico:** fidelidad al texto fuente en español y naturalidad en el idioma del Voluntario.

3.2 **Doctrinal (VISION §9.5):** sin errores de matiz teológico. La revisión lingüística aprueba el idioma; la doctrinal aprueba el contenido. **Ambas firmas para publicar** (doble firma, igual que Nivel 1).

3.3 **Registro en `_meta`** (bloques estructurados):

```json
"linguistic_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "____-__-__",
  "contract_ref": "acuerdo-voluntario-nivel2-2026-001"
},
"doctrinal_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "____-__-__",
  "scope": ["preaching"],
  "checklist_ref": "legal/checklists/preaching-v1",
  "result": "approved"
}
```

3.4 **Flujo de firma:** exclusivamente vía **Pull Request** al repo hijo `ritmo-fuego-celestial-ai-staging-{lang}`. Push directo a `main` prohibido. El **merge lo ejecuta el mantenedor**, registrado como `maintainer_approval: true` + fecha en el `_meta`.

3.5 **Alcance por vertical:** el Voluntario indica qué verticales revisa (preaching, worship, meditation); no está obligado a las tres.

---

## 4. Sin Vínculo Laboral

Colaboración voluntaria: sin remuneración, sin horario, sin exclusividad, sin dependencia. El Voluntario puede retirarse en cualquier momento con aviso razonable. El proyecto no distribuye donaciones a revisores.

---

## 5. Confidencialidad

5.1 No divulgar borradores, traducciones preliminares, textos fuente ni comunicaciones internas antes de la publicación oficial.

5.2 La obligación persiste para: material descartado, textos fuente no publicados y lo marcado "confidencial".

5.3 **Motivación reforzada:** filtrar material doctrinal inédito daña reputacionalmente al proyecto ante su comunidad; el Voluntario responde por daños y costos legales causados.

5.4 Excepciones: dominio público al firmar; mandato legal/judicial (con notificación previa); autorización escrita de la Compañía.

5.5 **Acceso mínimo:** solo el repo hijo de staging de **su idioma**. Nunca el repo maestro, otros idiomas ni el pipeline.

---

## 6. Propiedad Intelectual

- Las revisiones fusionadas son propiedad de **Ritmo Fuego Celestial AI LLC**.
- El Voluntario renuncia a reclamar derechos de autor sobre las traducciones revisadas, donde existan.
- **Crédito opcional:** puede optar por no ser mencionado; la mención ("revisor voluntario de {idioma}") solo con su consentimiento.
- Derechos morales irrenunciables se conservan en la medida legal mínima, sin impedir la publicación o modificación posterior del contenido.

---

## 7. Conducta del Revisor

- Aplicar honestamente los checklists de `legal/checklists/` según su vertical.
- No imponer doctrina denominacional propia fuera de los filtros del proyecto.
- Sin partidismo político ni ataques a personas o denominaciones.
- Escalar al mantenedor en lugar de rechazar sin causa documentada.

---

## 8. Duración

Inicio: ______________. Indefinida mientras ambas partes lo mantengan. Terminación por cualquiera con aviso razonable; las revisiones ya fusionadas conservan validez.

---

## 9. Ley Aplicable y Jurisdicción

Leyes del estado de **Delaware, EE. UU.** Se procura resolución amistosa antes de vía judicial con voluntarios residentes en otras jurisdicciones.

---

## 10. Firmas

| Parte | Firma | Fecha |
|---|---|---|
| **Ritmo Fuego Celestial AI LLC** (Delaware) — mantenedor | ______________________________ | ________ |
| **Voluntario** (revisor Nivel 2, idioma ________) | ______________________________ | ________ |

---

**Cambios v1.1.0:** Contrato creado a nombre de Ritmo Fuego Celestial AI LLC (Delaware). Doble firma (lingüística + doctrinal), firma vía PR con `maintainer_approval`, alcance por vertical, no vínculo laboral, confidencialidad reforzada por sensibilidad doctrinal, PI con derechos morales mínimos, código de conducta, crédito opcional, ley Delaware.

**Cambios v1.1.1:** Contratante actualizada de Quantum Flux Group Holdings LLC a **Ritmo Fuego Celestial AI LLC** (Delaware) previo a firma — transferencia README (`a84c026`), purga 2026-12-05 (`cbe14e4`). Resto del acuerdo inalterado.
