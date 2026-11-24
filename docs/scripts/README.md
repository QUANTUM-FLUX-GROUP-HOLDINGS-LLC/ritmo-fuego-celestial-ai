# docs/scripts/README.md — Índice de Scripts de Infraestructura
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-24
**Uso:** Scripts `gh` para la creación de repos privados F1.3-F1.5 (ROADMAP). El mantenedor los ejecuta desde su terminal autenticada; NO forman parte de CI. Idempotentes por diseño (rerun seguro).

---

## Flujo de uso

```bash
# 0) Autenticación (una vez)
gh auth login
gh auth status   # debe mostrar sesión activa en github.com

# 1) Crear los 12 repos (pipeline, staging maestro, 10 staging hijos)
./create-all-repos.sh

# 2) Verificar que existen (idempotencia — no crea duplicados)
./verify-repos.sh
```

## Inventario

| Script | Qué hace | ROADMAP |
|---|---|---|
| `create-all-repos.sh` | Orquestador: ejecuta los 3 en orden con verificación de sesión | F1.3-F1.5 |
| `create-pipeline-repo.sh` | `ritmo-fuego-celestial-ai-pipeline` (privado, org, PR-only manual) | F1.3 |
| `create-staging-master.sh` | `ritmo-fuego-celestial-ai-staging` (privado, solo mantenedor) | F1.4 |
| `create-staging-children.sh` | 10 repos `ritmo-fuego-celestial-ai-staging-{lang}` (N1 en F4: es,en,pt,zh,hi; N2 en F6: ar,fr,ru,ja,de) | F1.5 |
| `verify-repos.sh` | Lista el estado de los 12 repos esperados | Verificación |

## Decisiones de diseño (estilo ADR, sin número)

1. **Org fija:** `QUANTUM-FLUX-GROUP-HOLDINGS-LLC` (la del repo público).
2. **Privacidad:** todos los repos nuevos nacen `--private` (VISION: staging privado, PR-only).
3. **PR-only:** los scripts avisan que la branch protection se activa manualmente en Settings → Branches (la API de gh no la crea de forma confiable con un solo comando).
4. **Permisos granulares (F1.5):** el acceso de revisores por idioma se concede manualmente tras contratarlos (F4/F5) — **dos collaborators por repo hijo** (revisor lingüístico + revisor doctrinal, identidades separadas; doble firma, ADR 0005), solo en su idioma.
5. **Secrets del pipeline (F1.3):** R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET — se agregan manualmente con `gh secret set` tras crear el repo pipeline. Para la publicación hacia el repo público se usará una **GitHub App** (token de instalación: vida ~1 h, revocable, permisos acotados por repositorio) en lugar de un PAT de larga vida `PUBLIC_REPO_TOKEN` (ADR 0005); nota v1.0.0 recogía PAT, queda obsoleto.
6. **Idempotencia:** cada script verifica con `gh repo view` si el repo existe y sale 0 si ya está creado (no duplica, no falla).

---

**Versión:** 1.1.0 — doble firma 2 revisores/idioma + GitHub App en vez de PUBLIC_REPO_TOKEN (ADR 0005, dictámenes externos); anterior: 1.0.0 — nuevo en la sesión 2026-11-24-02.
