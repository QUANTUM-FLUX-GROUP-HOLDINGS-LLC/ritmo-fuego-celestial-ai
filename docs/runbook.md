# Runbook

## If R2 goes down (content store)
TODO(F1): bucket and CORS verification steps, cold-backup failover (B2).
The shell degrades gracefully: micros hidden, maintenance message shown.

## If the health check fails
1. `scheduled-healthcheck.yml` (cron) flags the outage.
2. The external monitor (F1.6) notifies the maintainer — including shell outages.
3. Check the micro's health.json in R2 and the deployment.

## Secret leak
TODO(F0): revoke token, rotate R2 credentials, purge history if needed,
security contact (SECURITY.md).

## Verify the watermark of a published audio (ADR 0002)
TODO(F2): AudioSeal detection command (Python env) with confidence >= 0.90.
Required for the pre-launch audit (ROADMAP F5.2: 10 random audios).
