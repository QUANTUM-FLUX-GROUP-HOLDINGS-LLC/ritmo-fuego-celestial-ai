# GENRES.md — Catálogo de Géneros Musicales (Vertical Worship)
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Aplica a:** `ritmo-worship` — 52 géneros.
**Fuente canónica:** este documento; `pipeline/config/genres.json` (repo pipeline) se genera desde aquí. Toda discrepancia = drift; corregir en el mismo commit.

---

## Convenciones

- **Piloto (5):** los que se construyen primero en el MVP (ROADMAP F5.1).
- **Onomatopeyas y armas:** prohibidas en TODOS los géneros (LYRICS-GUIDELINES §2) — el género marca el flow, nunca relaja los filtros.
- Cada género define: tempo sugerido, tono, y metáforas naturales; los 5 filtros aplican igual en los 52.

---

## 1. Pilotos (MVP, Semana 17-20)

| # | Género | Origen | Tempo | Tono |
|---|---|---|---|---|
| 1 | Trap | EE. UU./global | 130-160 BPM (half-time) | Agresivo, urbano, fe que resiste |
| 2 | Gospel | EE. UU. | 70-110 BPM | Coral, esperanzador, congregacional |
| 3 | Bachata | República Dominicana | 120-135 BPM | Melódico, romántico-sacro, guitarra de 8 cuerdas |
| 4 | Meditación instrumental | — | 50-70 BPM | Ambiental, contemplativo |
| 5 | Preaching con base musical | — | Libre | Docente con colchón musical |

> El género 5 pertenece a la vertical preaching pero comparte pipeline de audio con worship para la base instrumental.

## 2. Urbano / Hip-hop (4)

| # | Género | Tono |
|---|---|---|
| 6 | Drill | Oscuro; transformado — sin glorficación de violencia (filtro 3 estricto) |
| 7 | Boom Bap | Nostálgico, letras densas, teología en 16 barras |
| 8 | Reggaetón | Perreo redimido; respeto filtre 1-4 |
| 9 | Afrobeats | Ritmos africanos, alegría congregacional |

## 3. Caribe y América Latina (12)

| # | Género | Tono |
|---|---|---|
| 10 | Salsa | Fogoso, secciones de metales, adoración festiva |
| 11 | Merengue | Veloz, alegre |
| 12 | Cumbia | Popular, sencillo |
| 13 | Vallenato | Narrativo, acordeón |
| 14 | Banda | Regional mexicana, metales |
| 15 | Norteño | Narrativo, corrido sacro |
| 16 | Ranchera | Pasional, mariachi |
| 17 | Corrido | Historia, martirio y testimonio |
| 18 | Bolero | Intimo, adoración en susurro |
| 19 | Tango | Dramático, contrición |
| 20 | Bossa Nova | Suave, contemplativo |
| 21 | Frevo / Forró | Festivo brasileño |

## 4. Rock y alternativo (8)

| # | Género | Tono |
|---|---|---|
| 22 | Rock clásico | Himno, guitarra eléctrica |
| 23 | Punk | Brusco, urgentes |
| 24 | Post-punk | Frío, visceral |
| 25 | Metal (incl. metalcore) | Pesado; "Sola Scriptura en 7/8" |
| 26 | Hard rock | Puños arriba |
| 27 | Indie folk | Guitarra, intimista |
| 28 | Shoegaze | Murmullo, nube de voces |
| 29 | Emo / Pop-punk | Vulnerabilidad, adolescencia |

## 5. Electrónica (7)

| # | Género | Tono |
|---|---|---|
| 30 | House | Congregación en el beat |
| 31 | Techno | Hipnótico, mantra |
| 32 | Synthwave | Retro, nostálgico |
| 33 | Trance | Ascendente, eufórico |
| 34 | DnB (drum & bass) | Vertiginoso |
| 35 | Ambient | Nube, silencio largo |
| 36 | Lofi | Estudio nocturno, devocional de madrugada |

## 6. Gospel derivados (6)

| # | Género | Tono |
|---|---|---|
| 37 | Contemporary Christian Music (CCM) | Balada, radio |
| 38 | Worship lento (anthem) | Puertas del templo, 6-8 min |
| 39 | Southern gospel | Cuarteto, humor santo |
| 40 | Spiritual / Traditional (negro spirituals) | Raíz, resistencia |
| 41 | Himnos (adaptación) | Liturgia viva |
| 42 | Coro infantil | Pureza, congregación pequeña |

## 7. Mundial / Tradicional (8)

| # | Género | Tono |
|---|---|---|
| 43 | Mariachi sacro | México, bodas |
| 44 | Flamenco | España, quejido a Dios |
| 45 | Fado | Portugal, nostalgia |
| 46 | Highlife | Ghana, celebración |
| 47 | Soukous | Congo, danza |
| 48 | Klezmer | Fiesta, salmodia |
| 49 | Qawwali (estilo) | Éxtasis devocional — tratar con especial cuidado doctrinal |
| 50 | Zamba / Chamamé | Argentina, tierra |

## 8. Especiales (2)

| # | Género | Tono |
|---|---|---|
| 51 | Spoken word | Poesía declamada, oración ritmada |
| 52 | Góspel trap navideño | Época adventista de adoración |

---

## Reglas transversales

1. **El género no diluye la doctrina:** drill y qawwali tienen los mismos 5 filtros que el himno.
2. **Adaptación cultural por idioma:** un trap en hindi usa metáforas del hindi, no calcos del español.
3. **Género nuevo = entrada nueva aquí + PR al pipeline config:** jamás hardcode en el generador.
4. **Serie "Fase 6 +":** los géneros restantes se priorizan por demanda del feedback de usuarios (ROADMAP F6.4).

---

**Versión:** 1.0.0
**Última actualización:** 2026-11-23
**Licencia del contenido:** CC BY-NC-ND 4.0 + addendum anti-voz
