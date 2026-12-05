# PORTUGUESE-APPENDIX.md — Anexo Português do Contrato Marco de Revisão (Nível 1)

**Versão:** 1.1.1
**Última atualização:** 2026-11-23
**Referência:** contract-marco-2026-001 · anexo-pt-2026-001
**Contratante:** Ritmo Fuego Celestial AI LLC (Delaware, EUA)
**Contrato marco associado:** legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md v1.1.0

---

## 1. Idioma

- Código: `pt`
- Nome: Português

---

## 2. Âmbito da Revisão

Chaves legais a rever (`shared/i18n-global/pt.json`):
- `legal.ai_disclaimer`
- `legal.synthetic_voice_notice`
- `legal.license_summary`
- `legal.voice_protection`
- `legal.donation_policy`
- `legal.theological_disclaimer`
- `ui_global.badge_ai`
- `ui_global.maintenance_message`

Conteúdo doutrinário conforme a vertical atribuída (preaching / meditation / worship), verificado contra os checklists de `legal/checklists/`.

---

## 3. Taxa

- Valor por palavra: [montante] [moeda]
- (Se diferir do contrato marco)

---

## 4. Prazo de Entrega

- [dias] desde o recebimento do rascunho de IA.

---

## 5. Assinatura de Conformidade (Revisão Linguística)

O Revisor assina cada arquivo aprovado no bloco `_meta.linguistic_review` com:
- `reviewer_id`
- `review_date`
- `contract_ref` (referência ao contrato marco)
- `anexo_ref` (referência a este anexo)
- `result`: "approved"

---

## 5bis. Checkpoint Doutrinário (obrigatório)

Além da revisão linguística, cada conteúdo doutrinário em português exige o registro `_meta.doctrinal_review`:

    "doctrinal_review": {
      "reviewer_id": "reviewer-pt-001",
      "review_date": "____-__-__",
      "scope": ["preaching", "meditation", "worship"],
      "checklist_ref": "legal/checklists/{preaching|meditation|worship}-v1",
      "result": "approved"
    }

**Regra de dupla assinatura:** a revisão linguística aprova o idioma; a revisão doutrinária aprova o conteúdo. Ambas são condição para publicação (VISION §9.5). O revisor doutrinário pode ser o mesmo contratado se tiver perfil teológico; caso contrário, contrata-se um segundo checkpoint (taxa separada, contrato marco §4bis).

---

## 6. Fluxo de Assinatura (somente PR)

- A assinatura é entregue exclusivamente via **Pull Request** ao repositório filho `ritmo-fuego-celestial-ai-staging-pt`, nunca por push direto à `main`.
- O merge do mantenedor constitui a aprovação final e fica rastreado no histórico do GitHub.

---

## 7. Vigência

- Início: [data]
- Duração: [12 meses, renovável]

---

## 8. Lei aplicável

Leis de Delaware, EUA (idem contrato marco §11).

---

## 9. Assinaturas

- Contratante (Ritmo Fuego Celestial AI LLC): ________________ Data: ______
- Revisor: ________________ Data: ______

> Ao assinar: digitalizar para legal/contracts/signatures/level1-pt-[revisor]-AAAA-MM-DD-signed.pdf

**Alterações v1.1.1:** Contratante atualizada para **Ritmo Fuego Celestial AI LLC** (Delaware) antes da assinatura — transferência de titularidade do README (`a84c026`), varredura 2026-12-05 (`cbe14e4`). O restante permanece inalterado.
