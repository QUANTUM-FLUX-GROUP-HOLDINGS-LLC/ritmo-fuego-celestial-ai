# CONTRIBUTING.md — Cómo Contribuir
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23

Gracias por tu interés. Este repo tiene reglas estrictas de aislamiento — leer esto ANTES de tu primer PR.

## 1. Reglas de oro

1. **Aislamiento primero:** los 4 micros (`ritmo-worship`, `ritmo-preaching`, `ritmo-meditation`, `ritmo-study`) son unidades autónomas. PROHIBIDO que un micro importe código de otro micro, de `shared/` o de la raíz. PROHIBIDO que el shell importe código de un micro y viceversa. La única frontera es fetch JSON por HTTP (VISION §2.6.2).
2. **PR-only:** `main` está protegida. Todo entra por PR con CI verde.
3. **Cero binarios:** jamás commitear audio/video/imagen (VISION §4.3). El `.gitignore` lo bloquea; no intentes bypassearlo.
4. **Naming:** nombres de archivo en inglés; la vertical de predicación es PREACHING (VISION §6.11).
5. **Canonicidad:** una sola versión vigente por documento; versiones muertas van a `docs/history/` con sufijo `-ARCHIVED`.

## 2. Qué se acepta

- ✅ Mejoras de documentación (docs, ADRs propuestas).
- ✅ Fix de bugs del shell o de tooling (`shared/tooling/`).
- ✅ Nuevos JSON Schemas o mejoras de los existentes (vía PR, versionadas).
- ✅ Reportes de typos/traducciones en textos publicados (issue primero).
- ✅ Feedback sobre géneros/idiomas (issues, no PRs).

## 3. Qué NO se acepta por PR

- ❌ Nuevos micros o carpetas dentro de `micros/` (son producto del mantenedor, F3).
- ❌ Cambios a contratos legales (`legal/`) — owned por CODEOWNERS, solo vía proceso del mantenedor.
- ❌ Cambios a las claves de i18n aprobadas sin doble firma.
- ❌ Cualquier cambio que rompa el aislamiento (el CI lo detecta y lo rechaza).
- ❌ Dependencias nuevas en runtime compartido.

## 4. Flujo de PR

1. Fork → rama descriptiva (`fix-shell-timeout`, `docs-genres-typo`).
2. Cambios pequeños y atómicos; un PR = un tema.
3. CI debe pasar: `ci-global.yml` (JSON válido, schemas ajv, aislamiento, naming).
4. Descripción clara: qué, por qué, referencia al issue si existe.
5. CODEOWNERS revisa las zonas sensibles (LICENSE*, SECURITY.md, COMPLIANCE.md, legal/, shared/contracts/).

## 5. Setup local

```bash
git clone https://github.com/QUANTUM-FLUX-GROUP-HOLDINGS-LLC/ritmo-fuego-celestial-ai
cd ritmo-fuego-celestial-ai
# validar micros (existen los 4; ver `shared/tooling/validate-micro.sh`):
./shared/tooling/validate-micro.sh
# validar manifiestos:
./shared/tooling/validate-manifest.sh
```

No hay `npm install` en este repo: no tiene runtime de Node (el pipeline vive en un repo privado aparte).

## 6. Código de conducta

Ver `CODE_OF_CONDUCT.md`. Este es un proyecto de fe: la honestidad y la gracia aplican también en los issues.

---

**Versión:** 1.0.0
