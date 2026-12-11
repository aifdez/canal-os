---
description: Edita el material subido a entrada/ con el estilo del canal
argument-hint: [instrucciones, opcional]
---

# /editar

Edita el material en bruto de `entrada/` siguiendo la skill `editor-de-video` (modo **editar**). $ARGUMENTS

1. Lista lo que hay en `entrada/` (con duración y resolución: `ffprobe`) y di qué entiendes que es cada cosa
   (grabación principal, B-roll, música, logo…). Si no hay nada, explícale que arrastre sus archivos a la
   carpeta `entrada/` (o que te diga la ruta donde están).
2. Pregunta solo: ¿formato de salida (horizontal / Short / ambos)? y ¿algo especial para este vídeo?
3. Sigue el proceso de la skill y entrega `proyectos/<fecha-slug>/final.mp4`.
