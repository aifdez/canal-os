---
description: Darle al sistema todo el contexto del canal (entrevista + análisis de referencias)
argument-hint: [@tu-canal o enlace, opcional]
---

# /onboarding — que el sistema entienda el canal

Objetivo: rellenar `canal/canal.md`, `canal/voz.md` y `canal/referencias.md` para que cada guion y cada
edición salgan con la identidad del canal. Tarda ~15 minutos. Hazlo como una conversación, no como un formulario:
2–3 preguntas por mensaje, y si el usuario dicta por voz y responde a varias a la vez, aprovéchalo.

## 1. Entrevista
Pregunta (adapta el orden a lo que ya te haya contado; $ARGUMENTS puede traer su canal):
1. ¿Cómo se llama el canal y cuál es su enlace? ¿Es nuevo o ya tiene vídeos?
2. ¿De qué va? Nicho y subnicho (no "historia": "historia de imperios antiguos contada como thriller").
3. ¿Para quién? Edad, país/idioma, qué busca esa persona al darle al play.
4. ¿Formato? Faceless con voz en off / él o ella a cámara / mixto. Horizontal, Shorts o ambos.
5. ¿Duración objetivo y frecuencia de publicación?
6. **Referencias:** 1–3 canales que quiere parecer, y de cada uno, qué le gusta (la edición, los guiones, las miniaturas…).
   Pide también 2–3 vídeos concretos que considere "el listón".
7. ¿Voz? Voz IA (Gemini/ElevenLabs), su voz clonada, o graba él/ella.
8. ¿Presupuesto por vídeo en IA? (orientación: solo imágenes ~1–3 $; con clips de vídeo IA ~10–40 $).
9. ¿Algo que el canal nunca hace? (palabrotas, política, música con copyright, etc.)

## 2. Datos (si hay YOUTUBE_API_KEY)
- Su canal (si ya tiene vídeos): `python3 scripts/youtube.py canal @handle --out canal/analisis/mi-canal.md`
- Cada canal de referencia: `python3 scripts/youtube.py canal @handle --out canal/analisis/ref-<nombre>.md`
Usa los vídeos con mayor multiplicador (3x+) como candidatos a referencia si el usuario no dio vídeos concretos.
Sin YOUTUBE_API_KEY, sáltalo y usa los enlaces que te haya dado.

## 3. Voz del canal
Analiza 2–3 vídeos de referencia (los del usuario si ya tiene canal y le gusta cómo habla; si no, los de referencia):
```
python3 scripts/analizar_video.py URL1 URL2 URL3 --prompt prompts/voz-del-canal.md \
    --contexto "<nicho y audiencia en una frase>" --out canal/analisis/voz-referencias.md
```
(Con URLs de YouTube no hace falta descargar nada. Vídeos de más de 30 min: añade `--baja`.)
Con ese análisis + la entrevista, escribe `canal/voz.md` adaptado a ESTE canal (no una copia del de referencia).

## 4. Escribir los archivos
- `canal/canal.md`: sustituye todo el `PENDIENTE` con lo de la entrevista y los datos.
- `canal/voz.md`: la guía de voz final.
- `canal/referencias.md`: cada referencia, su enlace, qué se copia de ella y qué no.
Enséñale un resumen de 5–6 líneas y pregúntale si algo no encaja. Corrige.

## 5. Siguiente paso
"Ahora el estilo visual: `/estilo` (o sube vídeos de referencia a la carpeta `referencias/`)."
