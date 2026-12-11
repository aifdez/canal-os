# Las piezas del sistema

## API, MCP y skill: la diferencia

| | Qué es | Ejemplo aquí | Analogía |
|---|---|---|---|
| **API** | Un servicio externo al que se llama con una clave. Pagas por uso. | Gemini, KIE, ElevenLabs, YouTube | Un proveedor al que le haces un encargo |
| **MCP** | Un "enchufe" estándar que le da a Claude herramientas nuevas de un servicio. | (opcional) MCP de ElevenLabs, de Notion… | Un empleado de ese proveedor sentado en tu oficina |
| **Skill** | Un manual en Markdown que Claude lee cuando hace una tarea. No cuesta nada. | `hyperframes`, `editor-de-video`, `guionista` | El manual de procedimientos de tu empresa |
| **Comando** | Un atajo que lanzas tú con `/`. | `/video`, `/editar` | El botón que pulsas |

Este sistema usa **APIs llamadas desde scripts** (`scripts/`) porque son más baratas, más fiables y no llenan la
memoria de Claude. Los MCP son útiles cuando quieres que Claude explore un servicio libremente.

## Cada herramienta

### Gemini (Google) — los ojos y los oídos · obligatoria
Claude no puede ver un vídeo; Gemini sí (imagen y sonido, entero, incluso desde un enlace de YouTube).
Se usa para: analizar el estilo de las referencias, la voz de los guiones, el plan de edición de tus grabaciones
y la locución (Gemini TTS).
- Clave: https://aistudio.google.com/apikey · Script: `scripts/analizar_video.py`, `scripts/voz.py`
- Coste: analizar un vídeo de 10 min ≈ 0,05–0,30 $. Voz de 10 min ≈ 0,05–0,15 $. Hay capa gratuita con límites.

### HyperFrames — el editor · obligatoria
Monta el vídeo escribiendo HTML (como una web) y lo renderiza a MP4 frame a frame. Por eso Claude puede "editar":
cada subtítulo, zoom o transición es código que él escribe y ajusta al milisegundo.
- Instalación: `npx hyperframes skills` · Diagnóstico: `npx hyperframes doctor`
- Coste: gratis (open source). Algunas funciones avanzadas (reverse-any-video, style-sampling, auto) son de pago.
- Comandos útiles: `transcribe` (subtítulos palabra a palabra), `measure cuts` (ritmo de un vídeo),
  `check`, `render`, `snapshot`.

### Remotion — editor alternativo · opcional
Lo mismo que HyperFrames pero en React. Útil si ya lo conoces o quieres plantillas de su ecosistema.
- Instalación: `npx skills add remotion-dev/skills -g -a claude-code -y`
- Ojo: licencia gratuita para particulares y empresas pequeñas; empresas grandes pagan.

### KIE.ai — las imágenes, clips, música y voces · recomendada
Una sola cuenta y un solo saldo para los mejores modelos: Nano Banana / Imagen / Seedream (imagen),
Veo / Kling / Seedance (vídeo), Suno (música), ElevenLabs (voz).
- Clave: https://kie.ai/api-key · Script: `scripts/kie.py` (`saldo`, `modelos`, `precio`, `schema`, `generar`)
- Coste: 1 crédito ≈ 0,005 $. Imagen ≈ 4–24 créditos; clip de 5–8 s ≈ 60–400 créditos; canción ≈ 10–20 créditos.
  Siempre `python3 scripts/kie.py precio MODELO` antes.

### ElevenLabs — voz premium · opcional
Voces más naturales y **clonar tu propia voz** (sube 1–3 min de audio limpio en elevenlabs.io → Voices).
- Clave: elevenlabs.io → API Keys · Script: `scripts/voz.py --motor elevenlabs --voz VOICE_ID`

### YouTube Data API — los datos · opcional
Datos públicos de cualquier canal: vídeos, visitas, duración. El onboarding lo usa para encontrar los vídeos que
mejor funcionaron (los "outliers") de tu canal y de tus referencias.
- Clave: console.cloud.google.com → proyecto nuevo → habilitar *YouTube Data API v3* → Credenciales → Clave de API
- Coste: gratis (10.000 unidades al día; un análisis de canal gasta ~5).
- Para las estadísticas privadas de TU canal (retención, CTR, ingresos) hace falta *YouTube Analytics API* con
  OAuth: es la fase 2.

### ffmpeg — la navaja suiza
Cortar, unir, convertir y quitar silencios. `scripts/cortar_silencios.py` lo usa por dentro.

### yt-dlp — descargar referencias · opcional
Para medir con precisión el ritmo de un vídeo de referencia hace falta el archivo:
`yt-dlp -f "bv*[height<=720]+ba" -o "referencias/%(title)s.%(ext)s" URL`. Úsalo solo con vídeos que tengas
derecho a analizar y no reutilices su contenido.
