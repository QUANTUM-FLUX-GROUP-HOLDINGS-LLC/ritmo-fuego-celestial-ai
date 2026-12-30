# SESSION 2026-12-28 — i18n parity bug (hi/pt/zh vs es/en)

**Fecha:** 2026-12-28
**Tipo:** bugfix + validación
**Severidad:** media (funcional en UI de hi/pt/zh para 3 micros)

## Hallazgo

Los micros `ritmo-meditation`, `ritmo-preaching` y `ritmo-study` tienen
desbalance de claves i18n entre `es/en` y `hi/pt/zh`:

- `es/en` tienen las claves específicas de cada vertical (p.ej. `ui.meditations_unit_*`,
  `header.audience_nav` en meditation).
- `hi/pt/zh` tienen las claves del molde worship (`ui.albums`, `ui.genre_label`,
  `ui.tracks_unit_*`, `header.genre_nav`), que son incorrectas para esos micros.

## Causa raíz

PR #90 (commit `356e43e`, 2026-12-27) añadió `hi/pt/zh` a los 4 micros
traduciendo contra la plantilla de worship en lugar de la plantilla específica
de cada vertical. `en/es` se habían actualizado el 2026-12-20 (S119) con las
claves correctas de cada vertical.

## Impacto

En los micros meditation, preaching y study, los usuarios de hi/pt/zh ven
textos de worship (etiquetas genéricas) o claves sin traducir. El motor i18n
hace fallback a es o muestra la clave literal.

`ritmo-worship` está OK (su plantilla es la de worship).

## Solución

1. Validación: `shared/tooling/scripts/validate-i18n-parity.py` detecta el desbalance.
2. CI: `validate-legal-i18n.yml` llama al validador con `--allow-missing hi,pt,zh`
   como excepción temporal.
3. Pendiente: re-traducir `hi/pt/zh` de meditation, preaching y study contra
   `es.json` de cada micro. Requiere traductor Nivel 1 (ver docs/TRANSLATION.md).

## Archivos afectados

- `micros/ritmo-meditation/i18n/{hi,pt,zh}.json`
- `micros/ritmo-preaching/i18n/{hi,pt,zh}.json`
- `micros/ritmo-study/i18n/{hi,pt,zh}.json`

## Referencias

- Commit `6c4ad57` (S119, 2026-12-20): en/es actualizados con claves correctas.
- Commit `356e43e` (PR #90, 2026-12-27): hi/pt/zh añadidos con plantilla worship.
- `docs/TRANSLATION.md` §3: el español es la única puerta de entrada.
