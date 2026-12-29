# micros/ — Los Micros (4 de 4 slots vivos)
## Ritmo Fuego Celestial AI

**Versión:** 1.3.0
**Última actualización:** 2026-12-19

> Cuatro micros viven ya (Series S06/S07/S08 y S107): **ritmo-worship**, **ritmo-preaching**, **ritmo-meditation** y **ritmo-study** (ADR 0004, F6.5) — estructura viva, catálogos derivados de los ejemplos aprobados, audio esperando al pipeline F2.1 (placeholders declarados, no fabricados).

---

## Los 4 slots

| Slot | Vertical | Estado |
|---|---|---|
| `ritmo-worship/` | Música de adoración, 52 géneros, 2-5 min, video | ✅ **vivo** (S06) — 6 tracks, i18n es/en, chips de género, smoke 9/9 |
| `ritmo-preaching/` | Predicaciones 20-40 min, transcripción + capítulos | ✅ **vivo** (S07) — 5 sermones, transcript-engine, smoke 9/9 |
| `ritmo-meditation/` | Meditaciones 3-7 min, timer/loop/fade | ✅ **vivo** (S08) — 9 meditaciones (es×4, ar, en, hi, zh, pt), loop/fade-out, smoke 10/10 |
| `ritmo-study/` | Estudio expositivo en series + audio bíblico PD, 15-35 min/parte | ✅ **vivo** (S107) — 23 estudios (es×8, en×8, pt×5, hi, zh), progreso por parte, smoke 13/13 |

## El contrato que el CI verificará (VISION §2.6.2)

```
Shell ──fetch──▶ {micro}/health.json     (leer salud)
Shell ──✕──▶ código JS/CSS de cualquier micro
Micro ──✕──▶ código del shell o de otro micro
```

- Ningún archivo de un micro referencia `../` ni la raíz (ESLint `no-restricted-imports`).
- Ningún archivo de la raíz referencia internos de un micro más allá de las URLs en `index.json`.
- Comunicación: fetch de JSON por HTTP. Nada más.

## Criterios que cada micro deberá cumplir (VISION §2.4, §2.6.4)

1. Copiar su carpeta a otro repo y que funcione solo (solo editando `config.json`).
2. `validate-micro.sh` verde: archivos obligatorios presentes + aislamiento.
3. Borrar `micros/` no rompe el shell; borrar la raíz no rompe un micro servido directo.
4. Estructura exacta: ver REPO-MAP y VISION §2.2.

## Recordatorios de construcción (F3)

- Sin dependencias npm en runtime entre micros; la duplicación de código entre micros es el **precio deliberado de la independencia**.
- Cada micro trae su propio i18n/ (5 idiomas del Nivel 1 del MVP; 30 en hoja de ruta — ver docs/LANGUAGES.md), su `LICENSE-CONTENT.md`, su `README.md` de extracción, y su `data/index.json` liviano.
- El shell NO renderiza producto: enruta y vigila salud, nada más.

---

