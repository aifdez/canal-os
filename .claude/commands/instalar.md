---
description: Primera vez — comprueba programas, instala skills y configura las API keys
---

# /instalar — dejar Canal OS listo para trabajar

Guía al usuario paso a paso. Es posible que no sepa programar: explica cada paso en una frase,
haz tú todo lo que puedas hacer tú, y pídele solo lo que únicamente él puede hacer (crear cuentas, copiar claves).

## 1. Diagnóstico
Ejecuta `python3 scripts/comprobar.py` (si `python3` no existe, prueba `python`; en Windows puede ser `py`).
Enseña el resultado resumido: qué está bien y qué falta. Luego arregla en este orden.

## 2. Programas
- **ffmpeg** y **Node.js 22+**: si faltan, instálalos tú si hay gestor de paquetes
  (Mac: `brew install ffmpeg node`; Windows: `winget install Gyan.FFmpeg OpenJS.NodeJS.LTS`).
  Si no hay Homebrew en Mac, dale al usuario el comando de instalación de brew.sh para que lo pegue él en la Terminal
  (pide contraseña del Mac: eso no lo puedes hacer tú).
- **yt-dlp** (opcional, para descargar vídeos de referencia): `brew install yt-dlp` o `pip install yt-dlp`.

## 3. Skills
Explica: "Una skill es un manual que Claude lee cuando hace una tarea concreta. HyperFrames es la que me enseña a editar vídeo."
- HyperFrames (obligatoria): `npx -y hyperframes skills` — instala todas las skills de HyperFrames.
  Después `npx hyperframes doctor` para comprobar que puede renderizar (descarga Chrome la primera vez).
- Remotion (opcional, editor alternativo en React): pregunta si lo quiere. Si sí:
  `npx -y skills add remotion-dev/skills -g -a claude-code -y`.
- Avisa: **las skills nuevas se cargan al reiniciar Claude Code.** Cuando acabes la instalación, pídele que cierre
  y vuelva a abrir la sesión.

## 4. API keys
Crea `.env` copiando `.env.example` si no existe. Ve clave por clave, solo las que necesite:

| Clave | ¿Hace falta? | Dónde se saca |
|---|---|---|
| `GEMINI_API_KEY` | **Sí** (analizar vídeos, voz) | https://aistudio.google.com/apikey → Create API key. Gratis para empezar; activar facturación da más límite |
| `KIE_API_KEY` | Si va a generar imágenes/clips/música con IA | https://kie.ai/api-key (recargar créditos en kie.ai; 1 crédito ≈ 0,005 $) |
| `ELEVENLABS_API_KEY` | Opcional: voz más natural o clonada | https://elevenlabs.io → perfil → API Keys |
| `YOUTUBE_API_KEY` | Opcional: datos del canal | https://console.cloud.google.com → nuevo proyecto → habilitar "YouTube Data API v3" → Credenciales → Clave de API |

Para cada una: dale el enlace y los clics exactos, pídele que **pegue la clave en el chat** y escríbela tú en `.env`
(nunca la repitas en tus mensajes). Si prefiere no pegarla en el chat, dile que abra `.env` y la pegue tras el `=`.

Pregunta qué quiere hacer antes de pedir todas: alguien que solo va a editar sus grabaciones no necesita KIE.

## 5. Prueba real
Vuelve a ejecutar `python3 scripts/comprobar.py` hasta que no quede ningún ❌ (los ⚪ son opcionales).
Después, una prueba de 10 segundos que demuestre que todo funciona:
`python3 scripts/voz.py "Hola, soy la voz de tu canal. Ya estoy funcionando." proyectos/prueba/voz.mp3`
y ábrela (`open` en Mac, `start` en Windows).

## 6. Siguiente paso
Pídele que reinicie Claude Code (para cargar las skills) y que luego ejecute `/onboarding`.
