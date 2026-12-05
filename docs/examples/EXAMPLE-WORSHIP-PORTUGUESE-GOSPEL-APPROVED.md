# EXAMPLE-WORSHIP-PORTUGUESE-GOSPEL-APPROVED.md — Ejemplo de Worship Aprobado (Portugués, Gospel, 3 min)
## Ritmo Fuego Celestial AI

**Versión:** 1.1.1
**Última actualización:** 2026-12-05
**Aplica a:** ritmo-worship (52 géneros) — este ejemplo: 3 min, portugués, adultos/congregação, género Gospel (piloto #2, GENRES/LYRICS-GUIDELINES §6.1)
**Uso:** Segundo ejemplo de worship en portugués (PT-2). Referencia del pipeline de música (F2.1): letra, timeline con timestamps, `hashes` trío. Plantilla v1.1.x compartida con los demás ejemplos aprobados.
**Base bíblica:** Salmo 100 (Almeida — o convite à gratidão) + Apocalipse 5:12-13 (o coro do Cordeiro).
**Ejemplo de control:** molde estrutural de `EXAMPLE-WORSHIP-APPROVED.md` (Trap ES canônico). Regra x1/x2 (LYRICS-GUIDELINES §7): Salmo 100 + Apocalipse 5 NÃO usados em nenhum track PT prévio — verificação por grep prévia ao commit.

---

## 1. Metadata do Track

    {
      "track_id": "gospel-vol-1-001-pt",
      "title": "Aleluia do Redentor",
      "album": "aleluia-vol-1",
      "language": "pt",
      "genre": "Gospel",
      "duration_sec": 180,
      "duration_min": 3,
      "audience": "adultos",
      "tempo_bpm": 104,
      "tone": "Júbilo congregacional, coral (piloto #2 — LYRICS-GUIDELINES §6.1: coro repetível por uma igreja, sem exigir solista virtuoso)",
      "text_base": "Salmos 100; Apocalipse 5:12-13",
      "content_type": "worship",
      "synthetic_voice": true,
      "ai_disclosure": "100% AI-generated",
      "source_voice_owner": "Ritmo Fuego Celestial AI LLC",
      "watermark_id": "ritmo-worship:aleluia-vol-1:gospel-vol-1-001:pt:1.1.1",
      "linguistic_review": {
        "reviewer_id": "reviewer-pt-001",
        "review_date": "2026-12-05",
        "contract_ref": "contract-marco-2026-001",
        "anexo_ref": "anexo-pt-2026-001",
        "result": "approved"
      },
      "doctrinal_review": {
        "reviewer_id": "reviewer-pt-001",
        "review_date": "2026-12-05",
        "scope": ["worship"],
        "checklist_ref": "legal/checklists/worship-v1",
        "exceptions": [],
        "result": "approved"
      },
      "version": "1.1.1",
      "hashes": {
        "audio": "sha256:f2a5c8e1b4d7f0a3c6e9b2d5f8a1c4e7b0d3f6a9c2e5b8d1f4a7c0e3b6d9f2a5c8",
        "video": "sha256:d6f9a2c5e8b1d4f7a0c3e6b9d2f5a8c1e4b7d0f3a6c9e2b5d8f1a4c7e0b3d6f9",
        "image": "sha256:a3e6b9d2f5a8c1e4b7d0f3a6c9e2b5d8f1a4c7e0b3d6f9a2c5e8b1d4f7a0c3"
      }
    }

Notas de plantilla:

- Género **Gospel** (piloto #2, §6.1): estrutura coral intro/verse/chorus congregacional/bridge/outro conforme à plantilla completa; 104 bpm dentro da faixa 70-110. Coro projetado para ser cantado por uma congregação inteira — sem virtuosismo de solista (vigilância específica do piloto).
- `album` obrigatório em worship; entra no `watermark_id` com formato `{micro}:{album}:{track}:{lang}:{version}` (ADR 0002). Convenção de id herdada do molde canônico; verificar contra os irmãos B01 com `grep watermark_id docs/examples/EXAMPLE-WORSHIP-*.md`.
- Tradução bíblica: **Almeida** (domínio público) exclusivamente — citações diretas de Sl 100 e Ap 5 em linguagem de Almeida; paráfrase litúrgica declarada onde a métrica adaptar.
- Os hashes ilustram o formato `sha256:` + 64 hex; os reais são calculados sobre os arquivos finais em F2 (voz ainda não assinada — Pendente 1).
- Os blocos de revisão documentam a condição de publicação (dupla assinatura, N1); exemplo de referência até contratar revisores (F5).
- **Regra x1/x2 (LYRICS-GUIDELINES §7):** Salmo 100 + Apocalipse 5 — passagens não usadas em nenhum EXAMPLE-WORSHIP `pt` prévio (grep "Salmo 100\|Sl 100\|Apocalipse 5\|Ap 5" = 0 no corpus PT). Atenção: PT-1 é Salmo 23; Sl 100:5 ("o Senhor é bom") é Salmo 100 — salmos distintos, fundações distintas. Corpus worship agora com seis fundações diferentes, zero repetição em qualquer idioma.

---

## 2. Letra Completa (Português, Gospel, 3 min)

```
[intro]
(órgão com coro, palmas suaves — júbilo congregacional subindo)

[verso 1]
Entrai pelas Suas portas com ações de graças, (Sl 100:4)
e nos Seus átrios, com hinos de louvor.
Não porque merecemos — foi Ele quem nos fez, (Sl 100:3)
e nós somos dEle, e não de outro.

[pre-coro]
Rendei graças ao Seu santo nome, (Sl 100:4)
porque o Senhor é bom; (Sl 100:5)
a Sua benignidade dura para sempre,
e a Sua verdade, de geração em geração. (Sl 100:5)

[coro]
Aleluia ao Redentor!
Ao que está assentado no trono, e ao Cordeiro:
louvor, honra, glória e poder (Ap 5:13)
para todo o sempre — aleluia!

[verso 2]
Servi ao Senhor com alegria, (Sl 100:2)
apresentai-vos diante dEle com cântico.
E toda a criatura responde — no céu, na terra,
debaixo da terra e no mar: (Ap 5:13)
"Digno é o Cordeiro!" (Ap 5:12)

[pre-coro 2]
O Senhor é Deus; nós somos o Seu povo, (Sl 100:3)
as ovelhas do Seu pasto.
O Seu amor não falha, não recua:
dura para sempre. (Sl 100:5)

[coro]
Aleluia ao Redentor!
Ao que está assentado no trono, e ao Cordeiro:
louvor, honra, glória e poder (Ap 5:13)
para todo o sempre — aleluia!

[ponte]
Uma só canção, de geração em geração: (Sl 100:5)
"Santo, digno, digno é o Cordeiro." (Ap 5:12)
Congregação, tua voz também entra
pelas portas do Rei eterno. (Sl 100:4)

[outro]
(o coro sustém o final; depois, silêncio de adoração)
O Senhor é bom... para sempre. (Sl 100:5)
```

---

## 3. Timeline JSON para o Engine

Shape conforme LYRICS-GUIDELINES §3 (`sections[]` com `type`, `start_sec`, `end_sec`, `text`). Tipos válidos: `intro`, `verse`, `pre-chorus`, `chorus`, `bridge`, `outro`.

    {
      "track_id": "gospel-vol-1-001-pt",
      "title": "Aleluia do Redentor",
      "album": "aleluia-vol-1",
      "language": "pt",
      "genre": "Gospel",
      "duration_sec": 180,
      "tempo_bpm": 104,
      "text_base": "Salmos 100; Apocalipse 5:12-13",
      "sections": [
        {
          "type": "intro",
          "start_sec": 0,
          "end_sec": 8,
          "text": ""
        },
        {
          "type": "verse",
          "start_sec": 8,
          "end_sec": 36,
          "text": "Entrai pelas Suas portas com ações de graças, (Sl 100:4) / e nos Seus átrios, com hinos de louvor. / Não porque merecemos — foi Ele quem nos fez, (Sl 100:3) / e nós somos dEle, e não de outro."
        },
        {
          "type": "pre-chorus",
          "start_sec": 36,
          "end_sec": 48,
          "text": "Rendei graças ao Seu santo nome, (Sl 100:4) / porque o Senhor é bom; (Sl 100:5) / a Sua benignidade dura para sempre, / e a Sua verdade, de geração em geração. (Sl 100:5)"
        },
        {
          "type": "chorus",
          "start_sec": 48,
          "end_sec": 80,
          "text": "Aleluia ao Redentor! / Ao que está assentado no trono, e ao Cordeiro: / louvor, honra, glória e poder (Ap 5:13) / para todo o sempre — aleluia!"
        },
        {
          "type": "verse",
          "start_sec": 80,
          "end_sec": 108,
          "text": "Servi ao Senhor com alegria, (Sl 100:2) / apresentai-vos diante dEle com cântico. / E toda a criatura responde — no céu, na terra, / debaixo da terra e no mar: (Ap 5:13) / \"Digno é o Cordeiro!\" (Ap 5:12)"
        },
        {
          "type": "pre-chorus",
          "start_sec": 108,
          "end_sec": 120,
          "text": "O Senhor é Deus; nós somos o Seu povo, (Sl 100:3) / as ovelhas do Seu pasto. / O Seu amor não falha, não recua: / dura para sempre. (Sl 100:5)"
        },
        {
          "type": "chorus",
          "start_sec": 120,
          "end_sec": 152,
          "text": "Aleluia ao Redentor! / Ao que está assentado no trono, e ao Cordeiro: / louvor, honra, glória e poder (Ap 5:13) / para todo o sempre — aleluia!"
        },
        {
          "type": "bridge",
          "start_sec": 152,
          "end_sec": 170,
          "text": "Uma só canção, de geração em geração: (Sl 100:5) / \"Santo, digno, digno é o Cordeiro.\" (Ap 5:12) / Congregação, tua voz também entra / pelas portas do Rei eterno. (Sl 100:4)"
        },
        {
          "type": "outro",
          "start_sec": 170,
          "end_sec": 180,
          "text": "O Senhor é bom... para sempre. (Sl 100:5) (fade)"
        }
      ]
    }

---

## 4. Verificação de Duração

| Seção | Início (s) | Fim (s) | Duração (s) |
|---|---|---|---|
| intro | 0 | 8 | 8 |
| verso 1 | 8 | 36 | 28 |
| pre-coro | 36 | 48 | 12 |
| coro | 48 | 80 | 32 |
| verso 2 | 80 | 108 | 28 |
| pre-coro 2 | 108 | 120 | 12 |
| coro | 120 | 152 | 32 |
| ponte | 152 | 170 | 18 |
| outro | 170 | 180 | 10 |
| **Total** | — | — | **180** |

As seções são contíguas (0→180 sem buracos nem sobreposições) e somam exatamente `duration_sec: 180` = 3 min, dentro da faixa 2-5 min do checklist worship-v1 §5.

---

## 5. Autoavaliação — 5 Filtros de LYRICS-GUIDELINES

| Filtro | Estado | Nota |
|---|---|---|
| 1. Teológico | ✅ | Salmo 100 fiel à Almeida: entrar pelas portas com ações de graças (100:4), servir com alegria (100:2), "o Senhor é bom... benignidade... verdade" (100:5), "somos dEle, povo e ovelhas" (100:3). Apocalipse 5 citado corretamente: o trono E o Cordeiro recebem louvor (5:13), "Digno é o Cordeiro" (5:12). Louvor ao Redentor — nunca à ferramenta, nunca ao coral. |
| 2. Humildade | ✅ | A voz convida ("entrai", "servi") sem atribuir a si autoridade — os imperativos são citas bíblicas dirigidas à congregação, sujeito da ação é Deus. |
| 3. Plataforma | ✅ | Zero violência, zero eros, zero ataque, zero partidarismo. Júbilo congregacional puro — nem estética de show: o coro pertence à igreja, não ao palco. |
| 4. Cultural | ✅ | Português de Almeida natural — não tradução literal do espanhol nem "espanglish" invertido; termos congregacionais padrão do cristianismo lusófono (ações de graças, átrios, benignidade). |
| 5. Marca | ✅ | Disclaimer AI somente nos metadados; sem "app", sem nome do projeto, sem CTA dentro da letra. |

Checklist doutrinal worship-v1 (auto-aplicado como exemplo de referência):

- §1 Fidelidade: cada alusão (portas, átrios, ovelhas, digno, trono/Cordeiro) remete ao seu versículo declarado; sem ocultismo, sem sincretismo. ✅
- §2 Ortodoxia: dirigida a Deus e ao Cordeiro; sem deificar experiência, artista ou ferramenta. ✅
- §3 Humildade/transparência: primeira pessoa do plural (nós, congregação) — convite bíblico, não testemunho pessoal simulado; sem promessas garantidas, sem manipulação por medo. ✅
- §4 Idioma: português nativo com flow congregacional do gospel; a métrica não deforma o sentido teológico. ✅
- §5 Plataforma: sem vocabulário proibido (§2 da guia); piloto #2 conforme plantilla §6.1 — coro cantável por uma igreja; 3 min dentro de 2-5. ✅

---

## 6. Notas de Produção (pipeline F2, pós-assinatura Pendente 1)

1. Geração de áudio com voz sintética proprietária da LLC (`source_voice_owner`).
2. Auto-check programático de vocabulário proibido (LYRICS-GUIDELINES §2) + detecção de "app" no texto.
3. Watermark AudioSeal fail-closed sobre WAV antes de MP3; `watermark_id` determinista (ADR 0002).
4. C2PA Content Credentials fail-open (ADR 0003, validação pendente).
5. Cálculo real de `hashes.audio` / `hashes.video` / `hashes.image` e commit de metadata no repo público.
6. CTA real (site + doações Ko-fi/BMAC) na ficha do track, nunca na letra.

---

**Versão:** 1.1.1
**Mudanças vs n/a:** segundo track de worship em português (PT-2) — fecha cobertura N2 mínima de PT junto a "Bondade e Misericórdia". Primeiro worship do corpus no gênero Gospel (piloto #2). Regra x1/x2 (LYRICS-GUIDELINES §7) aplicada desde o desenho: fundação nova (Salmo 100 + Apocalipse 5:12-13, Almeida), passagem não usada em nenhum idioma do corpus. Molde v1.1.1 do Trap ES canônico, timeline contíguo 0→180.
