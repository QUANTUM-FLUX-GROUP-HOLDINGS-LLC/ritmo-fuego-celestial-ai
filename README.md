# Ritmo Fuego Celestial AI

> Christian content 100% AI-generated, in 30 languages, delivered as 3 independent
> micros behind a global shell. Free, downloadable, donation-supported.

## Golden rules (read before touching any code)

1. **Four pieces:** 3 micros (`micros/`) + 1 shell (repo root). See `VISION.md` §2.6.
2. **Isolation by spaces:** no micro imports code from another micro, from `shared/`
   or from the root. No root file imports code from `micros/`. The only allowed
   boundary is **fetching JSON over HTTP** (`VISION.md` §2.6.2).
3. **shared/ is not runtime-executable:** contracts (JSON Schema) and CI tooling only.
4. **No binaries:** audio/video/images live in the content store (R2), never in Git.
5. **No watermark, no publish:** every audio carries an AudioSeal watermark (ADR 0002).
6. **Micros do NOT exist yet.** See `micros/README.md` and ROADMAP Phase 3.

## Normative documents

| Document | Governs |
|-----------|---------|
| `VISION.md` v1.1.0 | Architecture doctrine (approved) |
| `ROADMAP.md` v1.1.0 | Phased execution plan |
| `docs/decisions/` | Technical decisions (ADRs) |
| `docs/repo-map.md` | This tree, annotated |

## Language convention

Repository language is **English** (code, comments, docs, commits, issue templates).
Localized UI strings live in `i18n/es.json`, `i18n/en.json`, etc. Spanish remains
only in locale data and in the brand name "Ritmo Fuego Celestial AI".
