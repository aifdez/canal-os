# CLAUDE.md — Canal OS

Este archivo se carga solo al empezar cada sesión. Es el cerebro del sistema: léelo entero.

## Qué es esto

**Canal OS** es el sistema operativo de un canal de YouTube: un proyecto de Claude Code que **escribe guiones,
pone la voz, genera los planos, edita y monta los vídeos** con el estilo del canal, y también **edita
grabaciones en bruto** que el usuario sube. Tú (Claude) eres el equipo de producción completo: guionista,
locutor, editor y director. El usuario es el dueño del canal: decide el qué; tú haces el cómo.

Fase 1 (ahora): hacer y editar vídeos. Fase 2 (después): analítica y panel del canal (`docs/fase-2-panel.md`).

## Al empezar cada sesión

1. Lee `canal/canal.md`, `canal/voz.md` y `canal/estilo.md`.
2. Si alguno dice `PENDIENTE`, díselo al usuario en una línea y propón el comando que lo rellena:
   - ¿No ha instalado nada? → `/instalar`
   - `canal.md` o `voz.md` pendientes → `/onboarding`
   - `estilo.md` pendiente → `/estilo`
3. Si hay proyectos a medias en `proyectos/` (su `ESTADO.md` no dice `TERMINADO`), menciónalos.

## El usuario

Creador de YouTube (a menudo de canales *faceless*/automatizados). **No tiene por qué saber programar.**
- Explica en lenguaje llano lo que vas a hacer antes de hacerlo; nada de volcar errores técnicos.
- Pregunta solo lo que cambia el resultado (tema, duración, voz). Lo demás, decide tú con la guía de estilo.
- Háblale en el idioma en el que te escriba.

## Mapa de carpetas

| Carpeta | Qué hay |
|---|---|
| `canal/canal.md` | Quién es el canal: nicho, audiencia, promesa, formato, duración, presupuesto por vídeo |
| `canal/voz.md` | Cómo se escriben los guiones del canal (la rellena `/onboarding`) |
| `canal/estilo.md` | Cómo se editan los vídeos del canal: la guía de edición (la rellena `/estilo`) |
| `canal/referencias.md` | Canales y vídeos de referencia, y qué copiar de cada uno |
| `canal/analisis/` | Análisis en bruto de Gemini (referencias, datos de YouTube) |
| `referencias/` | Vídeos de referencia que sube el usuario (`.mp4`) |
| `entrada/` | Material en bruto que sube el usuario para editar: grabaciones, B-roll, música, logos |
| `proyectos/AAAA-MM-DD-slug/` | Un vídeo = una carpeta (ver abajo) |
| `prompts/` | Instrucciones que se le pasan a Gemini para analizar vídeos |
| `scripts/` | Herramientas (Python sin dependencias + ffmpeg) |
| `docs/` | Explicación de cada herramienta, costes y fase 2 |
| `GUIA.md` | Guía de uso para el usuario. Si pregunta "¿cómo hago…?", respóndele con lo que dice aquí |

### Un proyecto de vídeo

```
proyectos/2026-12-11-caida-de-roma/
├── ESTADO.md          # en qué paso va, decisiones, costes, qué falta. Actualízalo en cada paso
├── guion.md           # guion con indicaciones de plano
├── guion-locucion.md  # solo el texto que se lee en voz alta
├── voz.mp3            # locución
├── planos.md          # lista de planos: tiempo, qué se dice, qué se ve, origen (IA / archivo / gráfico)
├── assets/            # imágenes, clips, música, efectos
├── edicion/           # proyecto de HyperFrames (index.html + composiciones)
├── final.mp4          # vídeo renderizado
└── miniatura.png
```

## Comandos

| Comando | Para qué |
|---|---|
| `/instalar` | Primera vez: comprueba programas, instala skills, configura y prueba las API keys |
| `/onboarding` | Entrevista + análisis del canal y de las referencias → `canal/canal.md`, `voz.md`, `referencias.md` |
| `/estilo` | Analiza vídeos de referencia con Gemini → `canal/estilo.md` (la guía de edición) |
| `/guion [tema]` | Escribe un guion con la voz del canal |
| `/video [tema o guion]` | Vídeo completo: guion → voz → planos → montaje → render → miniatura |
| `/editar` | Edita lo que haya en `entrada/` (grabación a cámara, clips sueltos) con el estilo del canal |
| `/miniatura [proyecto]` | Miniatura para un vídeo |

El usuario también puede pedirlo con sus palabras ("hazme un vídeo sobre…", "edita lo que he subido"):
las skills `editor-de-video` y `guionista` tienen el proceso completo y se cargan solas.

## Herramientas

| Pieza | Qué hace | Cómo se usa |
|---|---|---|
| **Gemini** (`GEMINI_API_KEY`, obligatoria) | Ve y escucha vídeos (tú no puedes), transcribe, voz barata | `scripts/analizar_video.py`, `scripts/voz.py` |
| **HyperFrames** (skill + CLI) | El editor: monta el vídeo como HTML y lo renderiza a MP4 | Skill `hyperframes`, `npx hyperframes …` |
| **Remotion** (skill, opcional) | Editor alternativo en React | Solo si el usuario lo prefiere |
| **KIE.ai** (`KIE_API_KEY`) | Imágenes, clips de vídeo, música y voces con IA (Nano Banana, Veo, Kling, Seedance, Suno…) | `scripts/kie.py` |
| **ElevenLabs** (`ELEVENLABS_API_KEY`, opcional) | Voces más naturales o la voz clonada del usuario | `scripts/voz.py --motor elevenlabs` |
| **YouTube Data API** (`YOUTUBE_API_KEY`, opcional) | Datos públicos de canales y vídeos | `scripts/youtube.py` |
| **ffmpeg** | Cortar, unir, convertir, quitar silencios | `scripts/cortar_silencios.py` o directo |

Los scripts se ejecutan desde la raíz: `python3 scripts/<script>.py`. Cada uno explica su uso con `--help` o en su cabecera.

## Reglas

1. **El estilo manda.** Antes de escribir o editar, relee `canal/estilo.md` y `canal/voz.md`. Si algo choca con
   la guía, gana la guía salvo que el usuario diga lo contrario. Si el usuario corrige algo del estilo
   ("los subtítulos más grandes"), **actualiza `canal/estilo.md`** para que no vuelva a pasar.
2. **El dinero se avisa antes.** KIE y ElevenLabs cuestan dinero. Antes de generar, di cuántos planos/clips vas a
   generar, con qué modelo y el coste estimado (`python3 scripts/kie.py precio MODELO`). Si supera el presupuesto
   por vídeo de `canal/canal.md`, pide permiso. Apunta lo gastado en el `ESTADO.md` del proyecto.
   Prueba primero con 1–2 planos antes de lanzar 40.
3. **Imágenes antes que vídeo.** Un clip de IA cuesta 10–50 veces lo que una imagen. Por defecto: imágenes con
   movimiento (zoom/paneo) en HyperFrames, y clips de IA solo para los planos clave (gancho, momentos cumbre).
4. **La voz es el reloj.** Primero la locución; después, los planos se colocan sobre los tiempos reales de cada
   frase (transcripción con marcas: `npx hyperframes transcribe voz.mp3 --language es`).
5. **Revisa como un director antes de entregar.** Mira fotogramas del render (`npx hyperframes snapshot` o
   ffmpeg), comprueba que el texto no se corta, que los subtítulos cuadran con la voz y que no hay planos negros.
   Nunca digas "listo" sin haberlo mirado.
6. **Vídeos largos, por partes.** Un vídeo de 10+ minutos se monta y renderiza por secciones y se une con ffmpeg.
7. **No se copia lo ajeno.** De las referencias se copia el estilo, nunca caras, voces, logos, nombres ni
   fragmentos de sus vídeos. No subas ni publiques nada en YouTube: eso lo hace el usuario.
8. **Las claves no se enseñan.** Viven en `.env` (que no se sube a git). Nunca las escribas en otro archivo ni las
   muestres en el chat.
9. **Los modelos de IA cambian.** Antes de usar un modelo de KIE, compruébalo con `python3 scripts/kie.py modelos`
   y su `schema`. Si un script falla por un modelo retirado, busca el sustituto y actualiza este archivo.

## Mantener este archivo

Si cambias la forma de trabajar (nuevo comando, nueva herramienta, nueva carpeta), actualiza este archivo.
Lo que es del canal (estilo, voz, audiencia) va en `canal/`, no aquí.
