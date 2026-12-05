# SPANISH-APPENDIX.md — Anexo Español del Contrato Marco de Revisión (Nivel 1)

**Versión:** 1.1.2
**Última actualización:** 2026-11-23
**Referencia:** contract-marco-2026-001 · anexo-es-2026-001
**Contratante:** Ritmo Fuego Celestial AI LLC (Delaware, EE. UU.)
**Contrato marco asociado:** `legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md` v1.1.0

---

## 1. Idioma

- Código: `es`
- Nombre: Español

---

## 2. Alcance de la Revisión

Claves legales a revisar (`shared/i18n-global/es.json`):
- `legal.ai_disclaimer`
- `legal.synthetic_voice_notice`
- `legal.license_summary`
- `legal.voice_protection`
- `legal.donation_policy`
- `legal.theological_disclaimer`
- `ui_global.badge_ai`
- `ui_global.maintenance_message`

Contenido doctrinal según vertical asignada (preaching / meditation / worship), contra los checklists de `legal/checklists/`.

---

## 3. Tarifa Específica

- Tarifa por palabra: [monto] [moneda]
- (Si difiere del contrato marco)

---

## 4. Plazo de Entrega

- [días] desde la recepción del borrador IA.

---

## 5. Firma de Conformidad (Revisión Lingüística)

El Revisor firma cada archivo aprobado en el bloque `_meta.linguistic_review` con:
- `reviewer_id`
- `review_date`
- `contract_ref` (referencia al contrato marco)
- `anexo_ref` (referencia a este anexo)
- `result`: "approved"

---

## 5bis. Checkpoint Doctrinal (obligatorio)

Además de la revisión lingüística, cada contenido doctrinal del idioma español exige el registro `_meta.doctrinal_review`:

```json
"doctrinal_review": {
  "reviewer_id": "reviewer-es-001",
  "review_date": "____-__-__",
  "scope": ["preaching", "meditation", "worship"],
  "checklist_ref": "legal/checklists/{preaching|meditation|worship}-v1",
  "result": "approved"
}
```

**Regla de doble firma:** la revisión lingüística aprueba el idioma; la revisión doctrinal aprueba el contenido. **Ambas firmas son condición de publicación** (VISION §9.5). El revisor doctrinal puede ser el mismo contratado si acredita perfil teológico; si no, se contrata un segundo checkpoint (tarifa separada en el contrato marco §4bis).

---

## 6. Flujo de Firma (PR-only)

- La firma se entrega exclusivamente mediante **Pull Request** al repo hijo `ritmo-fuego-celestial-ai-staging-es`, nunca por push directo a `main`.
- El merge del mantenedor constituye la aprobación final y queda trazado en el historial de GitHub.

---

## 7. Vigencia

- Inicio: [fecha]
- Duración: [12 meses, renovable]

---

## 8. Ley aplicable

Leyes de Delaware, EE. UU. (idem contrato marco §11).

---

## 9. Firmas

- Contratante (Ritmo Fuego Celestial AI LLC): ________________ Fecha: ______
- Revisor: ________________ Fecha: ______

> Al firmar: escanear a `legal/contracts/signatures/level1-es-[revisor]-YYYY-MM-DD-signed.pdf`

**Cambios v1.1.2:** Contratante actualizada a **Ritmo Fuego Celestial AI LLC** (Delaware) previo a firma — transferencia README (`a84c026`), purga 2026-12-05 (`cbe14e4`). Resto del anexo inalterado.
