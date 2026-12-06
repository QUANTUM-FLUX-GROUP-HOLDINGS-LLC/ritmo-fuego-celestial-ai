# micros/ — Placeholder de los 3 Micros
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-12-06

> ⚠️ Esta carpeta está **vacía a propósito hasta la Fase 3** (Semana 9-12, ROADMAP §F3). No crear los micros antes: sin pipeline ni content store, un micro sería una cáscara sin contenido que rompería la promesa de "funciona solo".

---

## Los 4 slots futuros

| Slot | Vertical | Estado |
|---|---|---|
| `ritmo-worship/` | Música de adoración, 52 géneros, 2-5 min, video | ⏳ F3 |
| `ritmo-preaching/` | Predicaciones 20-40 min, transcripción + capítulos | ⏳ F3 |
| `ritmo-meditation/` | Meditaciones 3-7 min, timer/loop/fade | ⏳ F3 |
| `ritmo-study/` | Estudio expositivo en series + audio bíblico PD, 15-35 min/parte | ⏳ F6.5 |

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
- Cada micro trae su propio i18n/ (30 idiomas), su `LICENSE-CONTENT.md`, su `README.md` de extracción, y su `data/index.json` liviano.
- El shell NO renderiza producto: enruta y vigila salud, nada más.

---

**Versión:** 1.0.0
