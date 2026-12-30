# LEVEL-1-REVIEWER-CONTRACT.md — Contrato Marco de Revisión (Nivel 1)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-11-23
**Referencia:** contract-marco-2026-001
**Contratante:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)
**Estado:** 🔴 Pendiente de firma (contrato marco; 5 anexos por idioma)

> Este contrato marco aplica a los 5 anexos por idioma (es, en, pt, zh, hi — `legal/contracts/annexes/`). Sin anexo firmado, el contrato no cubre ese idioma.

---

## 1. Partes

- **Contratante:** Ritmo Fuego Celestial AI LLC, LLC de Delaware, EE. UU., operadora del proyecto Ritmo Fuego Celestial AI.
- **Revisor:** ______________, profesional de traducción, domicilio ______________, identificación ______________.

## 2. Objeto

Revisión lingüística **y checkpoint doctrinal** de textos legales globales y contenido del proyecto, en el idioma del Anexo correspondiente.

## 3. Alcance de la Revisión

Claves legales a revisar (`shared/i18n-global/`):
- `legal.ai_disclaimer` · `legal.synthetic_voice_notice` · `legal.license_summary`
- `legal.voice_protection` · `legal.donation_policy` · `legal.theological_disclaimer`
- `ui_global.badge_ai` · `ui_global.maintenance_message`

Contenido doctrinal según vertical asignada (preaching / meditation / worship), contra los checklists de `legal/checklists/`.

## 4. Dos Aprobaciones para Publicar (Doble Firma)

| Checkpoint | Aprueba | Firmante | Registro |
|---|---|---|---|
| **Lingüístico** | El idioma (fidelidad al es.json fuente, naturalidad) | Revisor contratado | `_meta.linguistic_review` |
| **Doctrinal** | El contenido (sin errores de matiz teológico) | Revisor doctrinal (puede ser el mismo si tiene perfil teológico; si no, segundo checkpoint contratado) | `_meta.doctrinal_review` |

Ambas firmas son **condición de publicación**. La revisión lingüística NO autoriza publicar contenido con error doctrinal, y viceversa. Registro estructurado:

```json
"linguistic_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "____-__-__",
  "contract_ref": "contract-marco-2026-001",
  "anexo_ref": "anexo-{lang}-2026-001",
  "result": "approved"
},
"doctrinal_review": {
  "reviewer_id": "reviewer-{lang}-001",
  "review_date": "____-__-__",
  "scope": ["preaching"],
  "checklist_ref": "legal/checklists/preaching-v1",
  "result": "approved"
}
```

**Tarifa del checkpoint doctrinal adicional:** $____________ por idioma (si se contrata segundo revisor).

## 5. Flujo de Firma y Entrega (PR-only)

1. El mantenedor edita `shared/i18n-global/es.json`.
2. TMS (Locize) traduce con IA y abre borrador en el repo hijo `ritmo-fuego-celestial-ai-staging-{lang}`.
3. El Revisor revisa y entrega su firma **exclusivamente vía Pull Request** al repo hijo. Push directo a `main` está prohibido.
4. El mantenedor hace merge (queda trazado el visto bueno final).
5. Consolidación/export al repo maestro staging (fuente canónica) y sync al repo público.

El Revisor **no** hace push directo ni fusiona sus propios PRs.

## 6. Tarifa y Plazo

- Tarifa por palabra: [monto] [moneda].
- Plazo: [días] desde la recepción del borrador IA.

## 7. Confidencialidad

El Revisor no divulga borradores, traducciones preliminares, comunicaciones internas ni términos económicos antes de la publicación oficial. La prohibición sobrevive a la terminación. Acceso limitado a su repo hijo de idioma.

## 8. Propiedad Intelectual

Las revisiones fusionadas son propiedad de Ritmo Fuego Celestial AI LLC.

## 9. Vigencia

Inicio: [fecha] · Duración: [12 meses, renovable].

## 10. Relación contractual

Servicios profesionales independientes; sin vínculo laboral ni dependencia.

## 11. Ley aplicable

Leyes de **Delaware, EE. UU.**, tribunales competentes de Delaware.

## 12. Firmas

| Parte | Firma | Fecha |
|---|---|---|
| Ritmo Fuego Celestial AI LLC — mantenedor | ______________ | ______ |
| Revisor (idioma ______) | ______________ | ______ |

> Al firmar: escanear a `legal/contracts/signatures/level1-[lang]-[revisor]-YYYY-MM-DD-signed.pdf`

---

**Versión:** 1.1.1
**Cambios vs 1.0.0:** checkpoint doctrinal con doble firma y tarifa separada; flujo de firma vía PR (sin push directo); bloque `_meta` estructurado con `checklist_ref`.

**Cambios v1.1.1:** Contratante actualizada de Quantum Flux Group Holdings LLC a **Ritmo Fuego Celestial AI LLC** (Delaware) previo a firma — transferencia README (`a84c026`), purga 2026-12-05 (`cbe14e4`). Resto del contrato inalterado.
