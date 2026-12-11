# Canal OS

Tu canal de YouTube con un equipo de producción de IA dentro: **guionista, locutor, editor y director**, que
trabajan con el estilo de tu canal (o del canal que quieras replicar). Le hablas a Claude Code en español
—escribiendo o por voz— y él escribe el guion, pone la voz, genera las imágenes, monta el vídeo y te lo entrega.
También edita tus grabaciones: subes el bruto y te devuelve el vídeo cortado, con subtítulos, zooms y B-roll.

## Cómo funciona (en una imagen)

```
                 TÚ  ──(hablas en español)──▶  CLAUDE CODE  (el agente: piensa, decide, ejecuta)
                                                   │
          ┌──────────────┬───────────────┬─────────┴─────┬──────────────────┐
     CONTEXTO         SKILLS            APIs            PROGRAMAS          TU MATERIAL
   canal/*.md      (manuales que     Gemini: ve vídeos   ffmpeg            referencias/
   quién es tu     Claude lee)       KIE: imágenes,      Node +            entrada/
   canal, su voz   HyperFrames       clips, música       HyperFrames
   y su estilo     guionista         ElevenLabs: voz     (renderiza)
                   editor-de-video   YouTube: datos
                                                   │
                                                   ▼
                                   proyectos/2026-12-11-mi-video/final.mp4
```

- **Contexto** = lo que hace que los vídeos sean *de tu canal* y no genéricos. Lo crea `/onboarding` y `/estilo`.
- **Skills** = manuales de cómo hacer una tarea. Claude los lee solo cuando los necesita.
- **APIs** = servicios externos a los que Claude llama con tu clave (pagas tú, directamente, lo que uses).
- **MCP** = otra forma de conectar servicios (como un enchufe). Este sistema no los necesita para empezar.

## Requisitos

- **Claude Code** (plan Pro o Max de Claude, o API). https://claude.com/claude-code
- Un ordenador Mac o Windows con ~10 GB libres.
- Una cuenta de **Google** (para la clave de Gemini, gratis para empezar).
- Para generar imágenes/vídeo con IA: cuenta de **KIE.ai** con unos dólares de saldo.

Python, ffmpeg, Node.js y las skills los instala `/instalar` contigo.

> **Guía completa de uso, paso a paso:** [`GUIA.md`](GUIA.md)

## Empezar (3 pasos)

1. **Descárgalo** (botón verde *Code* → *Download ZIP*, o `git clone https://github.com/aifdez/canal-os.git`) y **abre la carpeta en Claude Code** (app de escritorio: *Open folder*; o en la Terminal: `cd canal-os` y `claude`).
2. Escribe **`/instalar`** y sigue lo que te diga. Al acabar, cierra y vuelve a abrir Claude Code.
3. Escribe **`/onboarding`** y luego **`/estilo`**. A partir de ahí: **`/video la caída del Imperio Romano`**.

## Comandos

| Comando | Qué hace |
|---|---|
| `/instalar` | Lo deja todo listo: programas, skills y claves (y las prueba) |
| `/onboarding` | Te entrevista y analiza tu canal y tus referencias |
| `/estilo` | Analiza vídeos de referencia y escribe la guía de edición |
| `/guion tema` | Guion con la voz de tu canal |
| `/video tema` | Vídeo completo: guion → voz → imágenes → montaje → render |
| `/editar` | Edita lo que hayas puesto en la carpeta `entrada/` |
| `/miniatura` | Miniatura para un vídeo |

No hace falta memorizarlos: puedes pedir las cosas con tus palabras ("edita lo que he subido y hazme también un Short").

## Carpetas que vas a usar tú

- `referencias/` → arrastra aquí vídeos cuyo estilo quieras copiar (o pásale enlaces de YouTube).
- `entrada/` → arrastra aquí tus grabaciones, B-roll, música o logos para editar.
- `proyectos/` → aquí aparece cada vídeo terminado (`final.mp4`), con su guion y su miniatura.
- `canal/` → la "memoria" de tu canal. Léela y corrígela cuando quieras: Claude obedece lo que pone ahí.

## Cuánto cuesta (orientativo, por vídeo de 10 minutos)

| Tipo de vídeo | Coste aproximado |
|---|---|
| Edición de tu grabación (cortes, subtítulos, zooms) | ~0,10–0,50 $ (Gemini) |
| Faceless con imágenes IA animadas (~150 planos) | ~3–8 $ |
| Faceless con clips de vídeo IA en los momentos clave | ~10–40 $ |
| Voz con ElevenLabs en lugar de Gemini | +1–3 $ |

Más el uso de Claude Code de tu plan. El sistema te avisa del coste **antes** de gastar.

## Lo que no hace (a propósito)

- No sube nada a YouTube: lo revisas y lo subes tú.
- No copia caras, voces, logos ni fragmentos de otros canales: copia el *estilo*.
- No inventa datos: en canales de historia, ciencia o finanzas verifica las fuentes.

Más detalle de cada herramienta en `docs/herramientas.md`. Lo que viene después (analítica y panel del canal):
`docs/fase-2-panel.md`.
