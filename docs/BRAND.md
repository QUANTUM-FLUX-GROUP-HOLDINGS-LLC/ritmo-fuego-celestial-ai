# BRAND.md — Guía de Marca
## Ritmo Fuego Celestial AI

**Versión:** 1.6.0
**Última actualización:** 2026-12-20
**Titular de la marca:** Ritmo Fuego Celestial AI LLC (Delaware) — registro pendiente (Pendiente 2, clases 9/41/42).

---

## 1. Nombre

- Completo: **Ritmo Fuego Celestial AI** — el "AI" siempre visible (transparencia radical, no es decorativo).
- Corto: **Ritmo Fuego** (usos informales).
- Repo/productos: ritmo-worship · ritmo-preaching · ritmo-meditation · ritmo-study (minúsculas, kebab-case, SIEMPRE; jamás el término abolido).

## 2. Identidad visual por pieza

| Pieza | Identidad |
|---|---|
| Shell | Neutral, placeholder discreto — no compite con los micros |
| ritmo-worship | Dark theme, acentos fuego (naranjas/rojos), energía |
| ritmo-preaching | Neutros cálidos, lectura cómoda, sobrio |
| ritmo-meditation | Minimalista, tonos fríos, fades suaves |
| ritmo-study | Tinta fría + índigo/violeta apagado (S112, 3.4b) — registro serio, docente, lectura densa (ADR 0004) |

**Regla dura (VISION §2.3):** los micros NO comparten identidad visual. El branding del proyecto (shell, README, redes) es distinto del branding de cada micro.

## 3. Color primario del proyecto

Fuego: naranja-rojo (worship lo toma como acento principal; shell lo usa con moderación). **Valores hex FINALES decretados en S112 (3.4b)** — cada espacio tiene su paleta propia (VISION §2.3: no se comparte identidad visual):

| Token | Shell `--rfc-shl-*` | worship `--rfc-wsh-*` | preaching `--rfc-pre-*` | meditation `--rfc-med-*` | study `--rfc-stu-*` |
|---|---|---|---|---|---|
| `bg` | `#0f1113` | `#12100f` | `#14130f` | `#0d1114` | `#101218` |
| `bg-elev` | `#17191d` | `#1b1715` | `#1e1c16` | `#141b20` | `#191d26` |
| `fg` | `#e6e8eb` | `#f2ece4` | `#eae5d8` | `#e4ebef` | `#e6e8ee` |
| `fg-muted` | `#9ba1aa` | `#a89c92` | `#a59e8b` | `#93a4ae` | `#9aa3b5` |
| acento (`accent`/`fire`) | `#d98a52` | `#ff6a2b` | `#c9a227` | `#7fb8c9` | `#8b7fd4` |
| acento profundo | `#b56b3a` | `#d84a1a` | `#a5821c` | `#5b97a8` | `#6f63b8` |
| `border` | `#262a31` | `#33291f` | `#34301f` | `#22303a` | `#2a3040` |
| `radius` | `12px` | `12px` | `10px` | `16px` | `10px` |
| `on-accent` | `#14100c` | `#14100c` | `#14130f` | `#0d1114` | `#101218` |

**Contraste AA verificado** (S112): `fg/bg` ≥ 14.7 · `muted/bg` ≥ 6.9 · acento sobre `bg` ≥ 5.4 · texto `on-accent` sobre el acento ≥ 5.5 (antes era `#fff` sobre naranja = 2.9, suspendido). Toda variable CSS del repo usa prefijo por espacio (`--rfc-shl|wsh|pre|med|stu-*`, exigido por stylelint desde S109).

## 4. Tipografía

- UI: pila de sistema sin webfonts (`system-ui, -apple-system, "Segoe UI", Roboto, sans-serif` — **decretada S112**, cero dependencia de webfonts externas: CSP de lista cerrada).
- Contenido (transcripciones, README de descarga): serif legible para párrafos largos.

## 5. Voz y tono (copywriting)

- Declarativo, no evangelical-chillón: "100% AI-generated" se dice sin tapujos.
- Sin jerga de marketing ("revolucionario", "disruptivo" prohibidos).
- El manifiesto (MANIFESTO.md) es la referencia de tono: digno, claro, sin miedo a decir qué es.
- Fuego = energía, no agresividad; en meditación el "fuego" se apaga a brasas.

## 6. Uso correcto del nombre

✅ "Ritmo Fuego Celestial AI" con badge AI visible.
❌ Ocultar el "AI", abreviar a "RFCA", usar el nombre sin la transparencia.
❌ Usar la marca para contenido fuera del proyecto o comercial (licencia NC).

## 7. Assets

`docs/brand-assets/` (S112, 3.4b): `logo.svg`, `favicon.svg`, `badge-ai.svg` (SVG vectorial — VISION §4.3). S114: `og-image.png` (1200×630, 51.754 bytes); S116: una tarjeta por micro — `og-image-worship.png`, `og-image-preaching.png`, `og-image-meditation.png`, `og-image-study.png` (1200×630, 42–49 KB) en el acento y fondo de su paleta. Las 5 excepciones binarias, generadas desde HTML con Chrome headless, se sirven en `https://ritmofuegocelestialai.com/docs/brand-assets/` y cada `index.html` declara la suya en `og:image`. S117: variantes en inglés de las 5 tarjetas — `og-image-en.png`, `og-image-{worship,preaching,meditation,study}-en.png` (1200×630, 39–46 KB) — en el mismo molde con los textos en inglés. **`og-image-en.png` está cableada a `en/index.html`** (S118: página estática en inglés del shell, `og:locale` en_US, `hreflang` recíproco con la raíz). **S119: las 4 tarjetas `-en` de los micros quedan cableadas** a las páginas estáticas en inglés de cada micro (`micros/ritmo-{worship,preaching,meditation,study}/index-en.html`, junto al `index.html`), con `og:locale` en_US y `og:locale:alternate` es_ES; `hreflang` recíproco en los 9 pares de página. Ya no queda ninguna tarjeta sin cablear. El badge "AI" se diseña una vez y se reutiliza en los 4 micros + README de descargas.

---

**Versión:** 1.6.0
