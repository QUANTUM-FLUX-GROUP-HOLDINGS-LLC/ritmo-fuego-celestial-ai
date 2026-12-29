# ADR 0005 — Gobernanza multi-repo de i18n: fronteras por repositorio y doble firma técnica

- **Estado:** Aceptado (validado por dos dictámenes externos independientes)
- **Fecha:** 2026-11-24
- **Decisores:** Mantenedor + Quantum Flux Group Holdings LLC
- **Relación:** concreta la decisión de VISION §6.7/§7 (staging privado, PR-only, canonicidad) y complementa a ADR 0001 (micros por vertical, plano de producto); este ADR es el plano de gobernanza de traducciones.

---

## 1. Contexto

30 idiomas en 3 niveles de revisión (N1 contratados ×5, N2 voluntarios ×5, N3 IA-only ×20 — docs/LANGUAGES.md). Requisitos simultáneos:

1. **Aislamiento por idioma:** el revisor de un idioma no puede leer borradores de otros idiomas, el consolidado maestro ni el pipeline — ante compromiso real de credenciales externas.
2. **Doble firma:** N1/N2 exigen firma lingüística + doctrinal de identidades distintas (VISION §9.5, anexos legales).
3. **Canonicidad:** lo aprobado vive en Git (staging maestro); el TMS (Locize) es herramienta desechable.
4. **Pipeline aislado:** TTS/AudioSeal/claves R2 jamás comparten permisos con revisores.
5. **Escalado:** promover un N3 a revisión humana no debe rediseñar nada.

## 2. Decisión

**Frontera de seguridad = repositorio, no rama ni carpeta.** GitHub no ofrece lectura granular por carpeta/rama; cualquier lector de un repo clona todo. 13 repos del proyecto:

- 1 público (distribución; 30 idiomas como archivos en `main`).
- 1 pipeline privado (generación; solo mantenedor + GitHub App).
- 1 staging maestro privado (fuente canónica; solo mantenedor).
- 10 staging hijos privados (uno por idioma N1/N2).

**3 ajustes adoptados por los dictámenes externos (2026-11-24):**

1. **Doble firma técnica:** cada hijo tiene DOS collaborators (revisor lingüístico + revisor doctrinal, identidades distintas). Branch protection de la rama `approved`: requerir 2 aprobaciones + descartar aprobaciones obsoletas ante nuevos commits. La firma no depende de buena voluntad.
2. **Anti-drift:** cada lote lleva `source_hash` del texto canónico es del que deriva; check de CI bloquea la consolidación de lotes revisados sobre una versión obsoleta del español.
3. **GitHub App en vez de PAT:** la publicación al repo público usa token de instalación de GitHub App (vida ~1 h, revocable, permisos acotados), no un PAT de larga vida. El pipeline no accede a repos hijos.

## 3. Alternativas consideradas

| Alternativa | Por qué se descartó |
|---|---|
| Monorepo privado con ramas/carpetas por idioma + CODEOWNERS | CODEOWNERS es restricción de proceso, no aislamiento de seguridad: cualquier collaborator clona todo el historial y lee todos los borradores. Ante compromiso de credenciales de un revisor, radio de impacto = repo completo. Ambos dictámenes externos la descartaron de forma independiente. |
| Un repo hijo por revisor (~20 repos) | La doble firma se implementa como 2 identidades dentro del MISMO repo hijo + regla de 2 aprobaciones; separar por revisor duplica superficie de sync sin ganancia de aislamiento. |
| TMS (Locize) como fuente de verdad con sync directo a público | Convierte herramienta desechable en canónica; acopla la gobernanza doctrinal a los permisos y terms del proveedor SaaS. Canonicidad solo en Git. |
| Ramas por idioma en el repo público | Los 30 idiomas publicados conviven como archivos en `main` del público; no hay revisores externos con acceso de escritura allí, así que no se necesita frontera de repo para publicación. |

## 4. Consecuencias

**Positivas:**
- Radio de breach de un revisor = borradores de su idioma únicamente.
- Doble firma verificable criptográficamente vía historial Git de aprobaciones.
- Escalado N3→humano lineal (crear repo hijo + invitar 2 revisores; mismo patrón, sin rediseño).

**Negativas / riesgos asumidos:**
- 13 repos = más superficie de config (branch protection ×13, sync). Mitigación: scripts idempotentes en docs/scripts + (futuro) IaC si escala a 33.
- Drift de sincronización hijo↔maestro. Mitigación: `source_hash` + check CI pre-consolidación (ajuste 2).
- El mantenedor es punto de congestión en merges finales a gran escala. Mitigación futura: auto-merge por bot cuando CI + 2 firmas estén presentes; intervención solo en excepciones.

## 5. Implementación

- Scripts: `docs/scripts/create-staging-children.sh` v1.1.0 (nota doble firma), `create-pipeline-repo.sh` v1.1.0 (nota GitHub App), `docs/scripts/README.md` v1.1.0.
- El flujo detallado hijo→maestro→público se documentará en `docs/STAGING.md` (F2/F1.7).
- Los pasos manuales de branch protection "2 aprobaciones" se aplican al activar `approved` en cada hijo (F4/F5).

---

> **Enmienda (2026-12-05):** las menciones de Quantum Flux Group Holdings LLC como decisor/titular en este ADR se conservan como registro histórico. La titularidad y contraparte vigente es **Ritmo Fuego Celestial AI LLC** (Delaware) — ver ADR 0003, Enmienda 2, y CHANGELOG [2026-12-05].

## Enmienda 2026-12-28

**Token de publicación en la práctica:** `sync-to-public.yml` usa un PAT
(`SYNC_TOKEN`) en lugar de un token de instalación de GitHub App. El modelo
objetivo descrito en §3 ("GitHub App en vez de PAT") sigue siendo el diseño
canónico, pero la implementación vigente es PAT por simplicidad operativa
(evita instalar y rotar una App en el repo público).

**Pendiente — migrar a GitHub App cuando:**
- el repo público reciba contribuciones externas (necesita rotación automática), o
- se creen más de 2 repos públicos que compartan el mismo PAT.

**Referencias:** `.github/workflows/sync-to-public.yml` (usa `SYNC_TOKEN`),
`docs/handoffs/SESSION-2026-12-28-revision-coherencia.md` §5 (deuda registrada).
