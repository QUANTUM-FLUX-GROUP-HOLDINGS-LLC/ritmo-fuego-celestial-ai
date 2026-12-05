# ENGLISH-APPENDIX.md — English Appendix of the Framework Review Contract (Level 1)

**Version:** 1.1.1
**Last updated:** 2026-11-23
**Reference:** contract-marco-2026-001 · anexo-en-2026-001
**Contracting party:** Ritmo Fuego Celestial AI LLC (Delaware, USA)
**Framework contract:** legal/contracts/LEVEL-1-REVIEWER-CONTRACT.md v1.1.0

> Document language convention: appendices for Level 1 languages are drafted in English for the contractor-facing parts, with the reviewed strings being in the target language. Review work itself is performed in the appendix language.

---

## 1. Language

- Code: `en`
- Name: English

---

## 2. Scope of Review

Legal keys to review (`shared/i18n-global/en.json`):
- `legal.ai_disclaimer`
- `legal.synthetic_voice_notice`
- `legal.license_summary`
- `legal.voice_protection`
- `legal.donation_policy`
- `legal.theological_disclaimer`
- `ui_global.badge_ai`
- `ui_global.maintenance_message`

Doctrinal content per assigned vertical (preaching / meditation / worship), checked against `legal/checklists/`.

---

## 3. Rate

- Per-word rate: [amount] [currency]
- (If different from the framework contract)

---

## 4. Delivery Deadline

- [days] from receipt of the AI draft.

---

## 5. Approval Signature (Linguistic Review)

The Reviewer signs each approved file in the `_meta.linguistic_review` block with:
- `reviewer_id`
- `review_date`
- `contract_ref` (reference to the framework contract)
- `anexo_ref` (reference to this appendix)
- `result`: "approved"

---

## 5bis. Doctrinal Checkpoint (mandatory)

In addition to the linguistic review, every doctrinal piece in English requires the `_meta.doctrinal_review` block:

    "doctrinal_review": {
      "reviewer_id": "reviewer-en-001",
      "review_date": "____-__-__",
      "scope": ["preaching", "meditation", "worship"],
      "checklist_ref": "legal/checklists/{preaching|meditation|worship}-v1",
      "result": "approved"
    }

**Dual-signature rule:** the linguistic review approves the language; the doctrinal review approves the content. Both signatures are a condition for publication (VISION §9.5). The doctrinal reviewer may be the same contractor if they hold theological credentials; otherwise a second paid checkpoint is contracted (separate rate, framework contract §4bis).

---

## 6. Signature Flow (PR-only)

- Signatures are delivered exclusively via **Pull Request** to the child repo `ritmo-fuego-celestial-ai-staging-en`, never by direct push to `main`.
- The maintainer's merge constitutes final approval and is traced in GitHub history.

---

## 7. Term

- Start: [date]
- Duration: [12 months, renewable]

---

## 8. Governing Law

Laws of Delaware, USA (same as framework contract §11).

---

## 9. Signatures

- Contractor (Ritmo Fuego Celestial AI LLC): ________________ Date: ______
- Reviewer: ________________ Date: ______

> Upon signing: scan to legal/contracts/signatures/level1-en-[reviewer]-YYYY-MM-DD-signed.pdf

**Changes v1.1.1:** Contracting party updated to **Ritmo Fuego Celestial AI LLC** (Delaware) prior to signature — README ownership transfer (`a84c026`), purge 2026-12-05 (`cbe14e4`). Remainder unchanged.
