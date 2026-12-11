---
description: Analiza vídeos de referencia y escribe la guía de edición del canal
argument-hint: [enlaces de YouTube o "referencias/"]
---

# /estilo — aprender a editar como el canal de referencia

Objetivo: `canal/estilo.md`, la guía de edición que se aplica a cada vídeo. Es lo que hace que el sistema
"replique el estilo": Gemini ve los vídeos, mide lo medible, y tú lo conviertes en reglas que HyperFrames pueda ejecutar.

## 1. Reunir referencias
Usa, por este orden: lo que venga en $ARGUMENTS, los archivos de `referencias/`, y los vídeos de `canal/referencias.md`.
Lo ideal: 2–3 vídeos del mismo canal (para separar el estilo de lo que es de un vídeo concreto).
Si no hay ninguno, pídeselos: enlaces de YouTube o archivos arrastrados a `referencias/`.

## 2. Análisis con Gemini (ve el vídeo entero, imagen y sonido)
```
python3 scripts/analizar_video.py <URL o archivo> [más…] --prompt prompts/estilo.md \
    --contexto "<nicho y formato del canal>" --out canal/analisis/estilo-<referencia>.md
```
- Vídeos muy rápidos (cortes de <1 s): añade `--fps 3`. Vídeos de más de 30 min: `--baja`.
- Si un análisis sale flojo o genérico, repítelo con un solo vídeo y `--fps 2`.

## 3. Medición (solo con archivos locales)
Si los vídeos están en `referencias/` (o puedes descargarlos con `yt-dlp -f "bv*[height<=720]+ba" -o "referencias/%(title)s.%(ext)s" URL`):
- Cortes reales: `npx hyperframes measure cuts referencias/<video>.mp4` → duración media de plano, ritmo del gancho.
- Look: `npx hyperframes measure look referencias/<video>.mp4` → brillo, contraste, saturación, temperatura.
- Fotogramas: `npx hyperframes measure frames referencias/<video>.mp4` → míralos tú para comprobar subtítulos,
  tipografías y planos. Lo que veas tú manda sobre lo que diga Gemini.

## 4. Escribir `canal/estilo.md`
Junta análisis + mediciones en una guía **accionable** para HyperFrames, con números:
- Ritmo (segundos por plano en el gancho y en el resto), tipos de plano y su %, prompt base de imagen.
- Subtítulos: fuente concreta de Google Fonts más parecida, tamaño en px a 1080p, colores hex, contorno, posición,
  palabras por línea, animación, resaltado.
- Movimiento (zoom %, duración, ease), transiciones, música (volumen en dB respecto a la voz), efectos de sonido.
- Estructura y gancho. Receta final de 10–20 reglas.
- Qué no copiar.
Sustituye el `PENDIENTE` y conserva el formato de secciones del archivo.

## 5. Prueba de estilo (recomendado)
Propón un vídeo de 20–30 s (el gancho de un tema del nicho) con `/video` para validar la guía antes de producir
vídeos largos. Cada corrección del usuario va a `canal/estilo.md`.
