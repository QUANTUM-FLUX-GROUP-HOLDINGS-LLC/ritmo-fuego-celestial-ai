# FAQ.md — Preguntas Frecuentes
## Ritmo Fuego Celestial AI

**Versión:** 1.0.0
**Última actualización:** 2026-11-23

---

## Sobre el proyecto

**¿Esto es gratis de verdad?**
Sí. Todo el contenido es gratuito, descargable y compartible. Nos sostenemos con donaciones voluntarias que no otorgan derechos adicionales.

**¿Puedo usar el contenido en mi iglesia, grupo pequeño, podcast?**
Sí — bajo CC BY-NC-ND 4.0: atribución, uso no comercial, sin modificaciones. Perfecto para cultos, grupos, radio no comercial. Detalles en LICENSE-CONTENT.md.

**¿Puedo venderlo o ponerlo con anuncios?**
No. La licencia es No Comercial, explícitamente.

## Sobre la IA

**¿Por qué usan IA para contenido cristiano?**
Por escala y idiomas: una voz cedida por un humano + IA permite llevar predicaciones y meditaciones a 30 idiomas con revisión teológica humana en cada uno. "La AI trabajando para el Reino de Dios" — con transparencia radical: badge "AI" en cada pieza, metadatos que lo declaran, y revisión humana doble (lingüística + doctrinal) por idioma.

**¿La voz es de una persona real?**
La voz original es humana (cedida por contrato a Quantum Flux Group Holdings LLC); todo el audio final es sintético. Cada archivo lleva watermark forense (AudioSeal) y Content Credentials (C2PA) para probar el origen y proteger la voz contra extracción o deepfakes.

**¿Cómo sé que la doctrina no está torcida?**
Cada idioma Nivel 1-2 pasa por DOS firmas humanas: revisión lingüística + checkpoint teológico independiente con checklist por vertical (ver THEOLOGICAL-REVIEW.md). El nivel 3 se muestrea ≥5%. Aun así: el disclaimer teológico te recuerda que esto no reemplaza la autoridad pastoral local.

## Sobre la técnica

**¿Puedo descargar un micro y usarlo aparte?**
Sí — cada micro es autónomo: copia su carpeta, edita solo su `config.json` y funciona solo. Es un criterio de diseño (VISION §2.4).

**¿Dónde vive el audio?**
Fuera del repo, en Cloudflare R2. El repo tiene solo código y metadatos (< 50 MB).

**¿Cómo verifico que un audio es de este proyecto?**
Watermark AudioSeal + manifiesto C2PA verificable con herramientas públicas; `watermark_id` en el metadata.json.

## Sobre participar

**¿Puedo ser revisor voluntario?**
Sí — para árabe, francés, ruso, japonés o alemán (Nivel 2): acuerdo de voluntario, doble firma, contacto en el MANIFESTO.

**¿Aceptan donaciones de equipos/tracks?**
Contenido: solo vía el proceso del proyecto (prompts maestros + filtros + doble firma) — no uploads externos. Ideas de géneros/idiomas: issues, bienvenidas.

**Encontré un error doctrinal o un bug — ¿dónde lo reporto?**
Bug técnico: issue en GitHub. Contenido doctrinal: issue con referencia al track + idioma. Vulnerabilidad de seguridad: PRIVADO (SECURITY.md — nunca issue público).

---

**Versión:** 1.0.0
