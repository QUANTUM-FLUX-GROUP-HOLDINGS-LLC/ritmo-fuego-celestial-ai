# ADR 0003 — Generation logic lives in the private pipeline, not inside the micros

| Field | Value |
|-------|-------|
| Status | Accepted |
| Date | 2026-11-22 |
| Related | VISION v1.1.0 §2.2, §7.1 · ADR 0002 · ROADMAP Phases 2, 3 |
| Supersedes | VISION §2.2 `generator/` clause (in the tree of each micro) |

## Context

VISION §2.2 originally placed a `generator/` folder inside each micro
(audio/video/image engines, folder-builder, manifest-updater) in pursuit of
full autonomy. At the same time, §7.1 forbids pipeline logic in the public
repo and the ROADMAP (Phase 2) builds all generation in the PRIVATE
`...-pipeline` repo, which holds the secrets (R2 credentials, TTS access).

Having generation code in BOTH places would mean duplicated, drifting logic,
public exposure of pipeline structure, and micros that cannot actually run
generation autonomously anyway (they lack secrets and runtime dependencies
like torch/Remotion).

## Decision

1. **Micros are runtime-autonomous, not generation-autonomous.** A extracted
   micro plays, catalogs, translates its UI and monitors its own health. It
   does not generate content.
2. **All generation code lives in `pipeline/{vertical}/` inside the private
   repo** (music, sermon, meditation), including the AudioSeal step (ADR 0002).
3. **VEIX §2.2 is amended:** remove `generator/` from the canonical micro
   structure. The amended structure is codified in
   `docs/design-reviews/ritmo-musical.rev2.md` (approved) and in the
   `required_files` contract of each micro's `metadata.json`.
4. **Contract, not code, is what travels:** the micro declares WHAT it consumes
   (manifests conforming to manifest.schema.json); the pipeline guarantees HOW
   it is produced. This keeps the boundary decoupled and auditable.

## Alternatives considered

| Alternative | Rejected because |
|-------------|------------------|
| generator/ inside each micro, as VISION §2.2 stated | Duplicates the private pipeline, exposes it publicly, cannot run without secrets |
| Shared generator/ in shared/ | Violates §2.7 (no runtime in shared) and micro isolation |
| Public repo holding generation + private repo holding secrets only | Public generation code invites misuse of the voice pipeline and drifts from reality |

## Consequences

Positive: single source of generation truth; public repo stays 100% static
frontend; secrets never near public code; smaller micros (extractable + lighter).
Negative: micro authors cannot regenerate content locally — acceptable: only
the maintainer generates content, via workflow_dispatch.

