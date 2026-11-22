# repo-map — Ritmo Fuego Celestial AI (annotated tree)

> Bootstrap state: aligned with VISION.md v1.1.0 and ROADMAP v1.1.0.
> **No micros yet** (Phase 3). Repository language: **English**
> (Spanish only in `i18n/*` locale data and the brand name).

```
ritmo-fuego-celestial-ai/
│
├── README.md                        ← Entry point: what it is, how to clone, golden rules
├── VISION.md                        ← v1.1.0 (approved): 4 pieces — 3 micros + shell
├── LICENSE                          ← MIT (code only)
├── LICENSE-CONTENT.md               ← CC BY-NC-ND 4.0 + anti-voice-cloning addendum
├── SECURITY.md                      ← Private vulnerability reporting + marked-voice note
│                                      + CSP closed origin allowlist (repo, R2, i18n CDN) [V§9.3, R-F0.3]
├── COMPLIANCE.md                    ← AI transparency: EU AI Act Art. 50, archived TTS ToS [R-F0.4]
├── CONTRIBUTING.md                  ← Contributor rules (isolation first, English convention)
├── .gitignore                       ← Blocks binaries, audio, node_modules, .env
├── .editorconfig                    ← Cross-editor consistency
│
│ ══ SHELL SPACE (V§2.6) — closed list of responsibilities ══
│    Loads index.json, routes, pings health_url, hides down micros.
│    Not a product. NEVER imports code from micros/ (boundary: JSON over HTTP only).
│    Modern, unambiguous file names: shell.*, health.* — they declare their space.
│
├── config.json                      ← Shell config ONLY: repo_base + content_store_base [V§2.6.3]
├── index.json                       ← Global registry of micros + health_url per micro
│                                      (empty for now; populated in Phase 3)
├── health.js                        ← GLOBAL health layer: parallel pings, 5s timeout,
│                                      hide down micros [V§2.6.1, V§5.4]
├── health-monitor.js                ← Periodic health cycle 30-60s + recovery detection [V§2.6.1]
│
├── index.html                       ← Minimal shell: loads index.json and routes (neutral placeholder)
├── shell.css                        ← SHELL-only styles (micros ship their own)
├── shell.js                         ← SHELL-only logic (routing + list rendering)
│
├── micros/                          ← PLACEHOLDER — Phase 3. Do NOT create any micro yet.
│   └── README.md                    ← Explains the 3 future slots (ritmo-musical/ ·
│                                      ritmo-sermon/ · ritmo-meditation/), the §2.6.2 contract
│                                      (nothing here imports micro code and vice versa) and the
│                                      §2.6.4 acceptance criteria CI will enforce
│
├── legal/                           ← Contracts and signed copies [V§6.5, R-F0.1]
│   ├── contracts/                   ← Framework contract (PDF) + 5 annexes (es,en,pt,zhi,hi)
│   └── signed/                      ← Signed PDFs (archived, append-only)
│
├── shared/                          ← Contracts + tooling. NOTHING executable here runs in
│                                      the user's browser [V§2.7]
│   ├── contracts/                   ← Non-executable JSON Schema. Zero .js here.
│   │   ├── health.schema.json       ← health.json contract (status, last_check, version…)
│   │   ├── micro-meta.schema.json   ← metadata.json contract per micro
│   │   ├── manifest.schema.json     ← manifest.json contract per album
│   │   │                               (audio_url, sha256, watermark_id…) [ADR 0002]
│   │   ├── index.schema.json        ← Global index.json contract
│   │   └── legal/                   ← Versioned legal text contracts (v1/ empty)
│   │       └── v1/.gitkeep
│   ├── i18n-global/                 ← Global legal texts. CANONICAL SOURCE: staging master
│   │                                   repo; this folder receives approved content via sync [V§6.2, V§6.7]
│   └── tooling/                     ← Build/lint/CI tooling (the only executable code in shared/)
│       ├── validate-micro.sh        ← Folder isolation + shell↔micro boundary [R-F3.5]
│       ├── validate-manifest.sh     ← JSON Schema validation of manifests
│       │                               (incl. watermark_id format [ADR 0002])
│       ├── eslint.config.mjs        ← no-restricted-imports: blocks ../, shared/, root,
│       │                               sibling micros — IN BOTH DIRECTIONS [V§2.6.2, R-F3.5]
│       ├── stylelint.config.mjs     ← Modern config format; Phase 3 blocks external @import
│       │                               and cross-micro CSS variables [V§2.3]
│       └── .dependency-cruiser.cjs  ← Inter-space isolation rules (shell/micros/shared)
│
├── .github/
│   ├── workflows/
│   │   ├── ci-global.yml            ← ALWAYS runs on push/PR: lint, contract validation,
│   │   │                               shell↔micro isolation, shell health
│   │   ├── scheduled-healthcheck.yml← CRON every 30-60 min: pings micro health_urls and the
│   │   │                               shell. Monitoring ≠ CI — CI failing on network is
│   │   │                               useless CI [R-F1.7]
│   │   └── security.yml             ← Secret scanning, Dependabot checks, Scorecard (optional)
│   ├── dependabot.yml               ← Weekly SCA
│   └── CODEOWNERS                   ← Human approval: LICENSE*, SECURITY.md, COMPLIANCE.md,
│                                       legal/, shared/contracts/ → @QUANTUM-FLUX-GROUP-HOLDINGS-LLC
│
├── docs/
│   ├── repo-map.md                  ← This annotated tree
│   ├── decisions/                   ← ADRs (Architecture Decision Records)
│   │   ├── 0001-micros-by-vertical.md   ← Why micros per vertical (formal write-up pending)
│   │   └── 0002-audioseal-python.md  ← Watermark: Python step, fail-closed, WAV→mark→MP3,
│   │                                   deterministic watermark_id, 0.90 threshold
│   └── runbook.md                   ← If R2 goes down / health fails / secret leak
│                                       + "Verify the watermark of a published audio"
│                                       (detection command for audits) [ADR 0002]
│
└── i18n/                            ← SHELL ONLY (micros ship their own i18n/) [V§2.6.3]
    ├── es.json                      ← Minimum: title, global error, maintenance message
    └── en.json
```

## Naming conventions (locked)

| Space | Files | Rule |
|--------|-------|------|
| Shell (root) | `shell.js`, `shell.css`, `health.js`, `health-monitor.js` | Prefixed by responsibility; never collide with micro internals |
| Micros (future) | `script.js`, `styles.css`, `engine.js`, … | Free to reuse generic names INSIDE their space — isolation is spatial, not nominal [V§2.3] |
| Tooling | `stylelint.config.mjs`, `.dependency-cruiser.cjs`, `eslint.config.mjs` | Modern dotfile/config formats, no legacy JSON rc files |

## Elements OUTSIDE this tree (other repos — context only)

New pieces approved in ADR 0002 live in the private pipeline repo, NOT here:

```
ritmo-fuego-celestial-ai-pipeline/          (private)
├── pipeline/
│   ├── music/ · sermon/ · meditation/      ← 3 resumable pipelines
│   ├── audio/
│   │   └── watermark.py                    ← AudioSeal (stdin/stdout contract, ADR 0002)
│   └── shared/
│       ├── compute-hashes.js · upload-r2.js
│       ├── generate-metadata.js            ← writes watermark_id into metadata.json
│       ├── validate-text.js                ← 10,000-char limit
│       └── trim-changelog.js               ← trims manifest changelogs to 10 entries
├── config/
│   └── watermark.json                      ← detection threshold (>= 0.90), not hardcoded
└── .github/workflows/
    ├── publish-music.yml (60 min) · publish-sermon.yml (90 min) · publish-meditation.yml (30 min)
    │   └── each: setup-python + pip cache for torch [ADR 0002]
    └── validate-pipeline.yml
```

**Content store (Cloudflare R2)** — not a repo: bucket structured as
`{micro}/{category}/{album}/{language}/{track_id}/`, `health.json` per micro,
and **CORS configured as a Phase 1.2 requirement** (acceptance test: a real
fetch from the shell resolves without CORS errors).

## What does NOT exist yet (and when it is born)

| Element | Phase | Note |
|----------|-------|------|
| `micros/ritmo-musical\|sermon\|meditation/` | Phase 3 | Placeholder delimited above |
| Entries in `index.json` (health_url per micro) | Phase 3 | Registered when each micro is built |
| `shared/i18n-global/*.json` (content) | Phase 4 | Arrives via sync from staging master |
| `legal/contracts/` with signed PDFs | Phase 0 | First roadmap task |
| `docs/decisions/0002-audioseal-python.md` (full text) | Phase 0.2 | Accepted; paste into the stub |
| `VISION.md` (full text) | Phase 0 | Paste the approved v1.1.0 (English) |

## Invariants this tree preserves from day one

1. **Isolation by spaces** (V§2.3 + V§2.6): the prohibitions already apply with only
   shell files existing — they do not "activate" when micros arrive.
2. **Repeated names allowed:** `health.js` in root and (future) per-micro engines
   share zero lines; the boundary is JSON fetched over HTTP.
3. **shared/ is not runtime** (V§2.7): contracts and CI tooling only.
4. **Monitoring ≠ CI:** `ci-global.yml` validates code; `scheduled-healthcheck.yml`
   validates availability.
5. **Fail-closed watermark:** the manifest schema already reserves `watermark_id` —
   no future manifest can exist without it (ADR 0002).
6. **English everywhere** except locale data and the brand name.
