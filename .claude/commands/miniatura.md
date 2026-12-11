---
description: Miniatura para un vídeo del canal
argument-hint: [proyecto o tema]
---

# /miniatura

Miniatura para: $ARGUMENTS (si no se indica, el último proyecto de `proyectos/`).

1. Lee el guion/título del proyecto y la sección de miniaturas de `canal/estilo.md` (si no existe, mira las
   miniaturas de las referencias: `https://i.ytimg.com/vi/<ID>/maxresdefault.jpg` → descárgalas y míralas).
2. Propón 3 conceptos en una línea cada uno: qué se ve, texto (máx. 3–4 palabras, o ninguno) y por qué genera
   curiosidad sin mentir sobre el vídeo.
3. Con el elegido, genera 2 variantes en KIE (modelo de imagen con buen texto, p. ej. `nano-banana-pro`;
   compruébalo con `python3 scripts/kie.py modelos --tipo "Text to Image"`), 16:9, 1280×720 o más:
   `python3 scripts/kie.py generar <modelo> '<input json>' proyectos/<p>/ --nombre miniatura-a`
4. Si el texto sale mal en la imagen, genera la imagen sin texto y pon el texto encima con HyperFrames
   (`npx hyperframes snapshot` de una composición de 1 fotograma) o con ffmpeg.
5. Enséñalas y guarda la elegida como `proyectos/<p>/miniatura.png`. Apunta el coste en `ESTADO.md`.
