---
name: editor-de-video
description: Producir o editar un vídeo de YouTube de este canal con su estilo — crear un vídeo desde un tema o guion (voz IA, imágenes y clips IA, montaje, subtítulos, música) o editar grabaciones en bruto subidas a entrada/ (quitar silencios y tomas repetidas, zooms, B-roll, subtítulos). Úsala cuando el usuario pida "hazme un vídeo", "edita esto", "monta el vídeo", "pon subtítulos", "haz un Short", o use /video o /editar.
---

# Editor de vídeo del canal

Dos modos: **crear** (de un tema a un vídeo terminado, típico de canales faceless) y **editar** (de una grabación
en bruto a un vídeo terminado). Los dos acaban igual: montaje en HyperFrames → render → revisión → entrega.

**Antes de nada**, lee: `canal/estilo.md` (cómo se edita), `canal/canal.md` (formato, duración, voz, presupuesto)
y la skill `hyperframes` (el contrato de cómo se escribe una composición; sin leerla, el render falla).
Si `canal/estilo.md` está `PENDIENTE`, avisa: sin guía de estilo el vídeo saldrá genérico. Propón `/estilo` o
continuar con un estilo limpio por defecto.

## Proyecto
Todo vive en `proyectos/AAAA-MM-DD-slug/` (estructura en `CLAUDE.md`). Crea `ESTADO.md` al empezar con:
paso actual, decisiones, coste acumulado, qué falta. Actualízalo al terminar cada paso: si la sesión se corta,
otra sesión retoma desde ahí.

---

## Modo crear

### 1. Guion
Si no hay guion aprobado, escríbelo con la skill `guionista`. Necesitas `guion.md` (con notas de plano) y
`guion-locucion.md` (solo lo que se lee). **El usuario aprueba el guion antes de gastar en voz o imágenes.**

### 2. Voz (es el reloj de todo el vídeo)
```
python3 scripts/voz.py proyectos/<p>/guion-locucion.md proyectos/<p>/voz.mp3 --voz <voz> --estilo "<notas>"
```
Voz, motor y notas de dirección: de `canal/canal.md`. Si no hay, propón 2–3 voces de Gemini con una muestra de
1 frase cada una (Kore/Aoede/Leda femeninas, Charon/Orus/Puck masculinas) y que elija.
Después, marcas de tiempo palabra a palabra:
```
npx hyperframes transcribe proyectos/<p>/voz.mp3 --language es --json > proyectos/<p>/voz.palabras.json
```
Comprueba que la duración encaja con el objetivo (±10 %). Si no, ajusta el guion, no la velocidad de la voz.

### 3. Plan de planos → `planos.md`
Parte la locución en planos siguiendo el ritmo de `canal/estilo.md` (p. ej. un plano cada 3 s; más rápido en
el gancho). Cada fila: `n · inicio–fin · frase · qué se ve · tipo · prompt/origen`. Tipos, de más barato a más caro:
- **Gráfico/texto en HTML** (cifras, mapas, listas, citas, líneas de tiempo): gratis, se hace en HyperFrames.
- **Material del usuario** en `entrada/`: gratis.
- **Imagen IA** con movimiento (zoom/paneo en HyperFrames): ~0,02–0,10 $ cada una.
- **Clip de vídeo IA** (Veo, Kling, Seedance…): ~0,30–2 $ cada uno. Solo gancho y momentos cumbre.
Los prompts de imagen empiezan por el **prompt base** de `canal/estilo.md` para que todo tenga la misma estética,
y mantienen personajes/lugares coherentes entre planos (misma descripción, o imagen de referencia con `file://`).
Calcula el coste total (`python3 scripts/kie.py precio <modelo>`) y ponlo al final de `planos.md`.
**El usuario aprueba el plan y el coste.**

### 4. Generar los recursos → `assets/`
- Comprueba modelos vigentes: `python3 scripts/kie.py modelos --tipo "Text to Image"` (y "Image to Video", "Text to Music").
- **Primero 2 planos de prueba**, enséñalos, ajusta el prompt base si hace falta. Luego el resto.
- Lanza varias generaciones a la vez (5–8 en segundo plano) para no esperar una a una:
  `python3 scripts/kie.py generar <modelo> '<json>' proyectos/<p>/assets --nombre plano-07`
- Mira cada imagen antes de usarla (texto deformado, manos, cosas que no pegan): regenera las malas.
- Música: del usuario (`entrada/`), o generada (Suno en KIE, instrumental, del género de `canal/estilo.md`).
  Efectos de sonido: skill `media-use` de HyperFrames (fuentes gratuitas).
- Apunta créditos gastados en `ESTADO.md`.

### 5. Montaje en HyperFrames → `edicion/`
Sigue la skill `hyperframes`. Lo propio de este canal:
- Lienzo según formato: 1920×1080 (horizontal) o 1080×1920 (Short).
- La voz como pista de audio principal; cada plano entra en el tiempo de su frase (`voz.palabras.json`).
- Imágenes con el movimiento de la guía (zoom/paneo: escala, dirección, duración). Nunca un plano quieto más de 2 s
  salvo que la guía lo diga.
- Subtítulos exactamente como `canal/estilo.md` (fuente, tamaño, color, contorno, palabras por línea, resaltado).
- Música bajo la voz al volumen de la guía (por defecto unos −20 dB respecto a la voz) y efectos en las transiciones.
- **Vídeos de más de ~3 min: una composición por sección del guion**, y se renderizan por separado.

### 6. Render y revisión
```
npx hyperframes check        # sin errores antes de renderizar
npx hyperframes render       # (ver skill hyperframes-cli para opciones)
```
Varias secciones → únelas: `ffmpeg -f concat -safe 0 -i lista.txt -c copy final.mp4`.
**Revisa como director** (regla 5 de `CLAUDE.md`): fotogramas cada pocos segundos del MP4 final
(`npx hyperframes measure frames final.mp4` o `ffmpeg -vf fps=1/5`), mira: planos negros o repetidos, texto cortado,
subtítulos desincronizados, música tapando la voz, saltos de estilo. Arregla y vuelve a renderizar lo afectado.

### 7. Entrega
`final.mp4` en la carpeta del proyecto, y en el chat: duración, coste total, 3 títulos y una descripción con
capítulos (de `guion.md`). Ofrece `/miniatura`. Marca `ESTADO.md` como `TERMINADO`.

---

## Modo editar (grabaciones del usuario)

### 1. Inventario
`ffprobe` de cada archivo de `entrada/`: duración, resolución, fps, audio. Identifica la grabación principal y el
resto (B-roll, música, logos). Copia la principal al proyecto (`assets/bruto.mp4`); no modifiques `entrada/`.
Si hay varias tomas o cámaras, pregunta el orden si no es evidente.

### 2. Plan de edición con Gemini (ve y escucha la grabación entera)
```
python3 scripts/analizar_video.py proyectos/<p>/assets/bruto.mp4 --prompt prompts/plan-edicion.md \
    --contexto "$(cat canal/estilo.md)" --json --out proyectos/<p>/plan-edicion.json
```
Revisa el plan: que no quite contenido bueno. Ante la duda, consúltalo con el usuario.

### 3. Cortes: silencios + tomas malas, en un paso
```
python3 scripts/cortar_silencios.py proyectos/<p>/assets/bruto.mp4 proyectos/<p>/assets/cortado.mp4 \
    --quitar proyectos/<p>/plan-edicion.json
```
Ajusta el ritmo a la guía: más rápido `--min 0.3 --margen 0.08`; más pausado `--min 0.7 --margen 0.2`.
Los tiempos de Gemini son aproximados (±1 s): si un corte cae a mitad de palabra, afínalo con la transcripción
palabra a palabra (`npx hyperframes transcribe … --json`) del bruto, edita el JSON y vuelve a cortar.

### 4. Montaje en HyperFrames
Transcribe `cortado.mp4` (palabra a palabra) y monta encima, según la guía y los `momentos` del plan:
subtítulos, zooms de énfasis (escalar el vídeo 1,1–1,3 en la frase clave), B-roll de `entrada/` o imágenes IA
(con coste aprobado), textos en pantalla, efectos y música. Mismo paso 6 y 7 que el modo crear.

- **Short desde un vídeo horizontal:** recorta a 1080×1920 siguiendo la cara (`npx hyperframes measure face`) y
  usa el `gancho_alternativo` del plan como arranque.
- Atajo de pago: `npx hyperframes auto run` pone efectos y subtítulos automáticamente sobre un vídeo a cámara
  (servicio de HeyGen, consume créditos de HyperFrames). Solo si el usuario lo pide.

---

## Lo que siempre falla (y cómo evitarlo)
- **El render no arranca o sale en negro:** casi siempre la composición incumple el contrato de HyperFrames.
  `npx hyperframes check` y relee la skill. `npx hyperframes doctor` si es el entorno.
- **Gemini lee las instrucciones en voz alta:** usa `--estilo`/`--perfil` de `scripts/voz.py`, nunca las pegues en el texto.
- **Estilo inconsistente entre planos:** falta el prompt base o la imagen de referencia del personaje.
- **Vídeo largo que tarda una eternidad:** render por secciones; prueba primero 20 s.
- **YouTube y el contenido repetitivo:** YouTube desmonetiza contenido producido en masa sin aportación propia.
  Cada vídeo necesita un guion original con valor real y variedad visual; no reutilices el mismo vídeo cambiando
  cuatro palabras.
