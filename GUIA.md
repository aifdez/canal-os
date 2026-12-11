# Guía de uso de Canal OS

Cómo instalarlo, presentarle tu canal y usarlo cada día para hacer y editar vídeos.
Si solo tienes 2 minutos, lee el **Resumen** y la sección **Uso diario**.

---

## Resumen

1. Abre la carpeta `canal-os` en Claude Code.
2. Escribe `/instalar` → sigue los pasos → cierra y vuelve a abrir Claude Code.
3. Escribe `/onboarding` (presentas tu canal) y `/estilo` (le enseñas qué estilo copiar). Solo una vez.
4. Desde ahí: `/video <tema>` para crear un vídeo, o pon tus grabaciones en `entrada/` y escribe `/editar`.
5. Los vídeos terminados aparecen en `proyectos/<fecha-tema>/final.mp4`.

---

## 1. Antes de empezar

**Necesitas:**
- **Claude Code** con un plan Pro o Max de Claude. Puedes usar la app de escritorio (pestaña *Code*) o la Terminal.
- Un **Mac o Windows** con unos 10 GB libres.
- Una **cuenta de Google** (para la clave de Gemini).
- Si vas a generar imágenes o clips con IA: una cuenta en **kie.ai** con 5–10 $ de saldo para empezar.

**No necesitas** saber programar ni instalar nada a mano: Python, ffmpeg, Node.js y las skills los instala `/instalar` contigo.

**Prepara para el onboarding:**
- El enlace de tu canal (si ya existe).
- 1–3 canales que te gustaría parecer, y de cada uno 1–2 vídeos que sean "el listón".

---

## 2. Instalación (una vez, ~20 minutos)

### Paso 1 — Descarga y abre el proyecto
El proyecto está en GitHub: **https://github.com/aifdez/canal-os**
- **Sin saber Git:** en esa página, botón verde *Code* → *Download ZIP*, y descomprímelo donde quieras.
- **Con Git:** `git clone https://github.com/aifdez/canal-os.git`

Después:
- **App de escritorio:** abre Claude Code, pestaña *Code* → elige la carpeta `canal-os`.
- **Terminal:**
  ```
  cd ruta/a/canal-os
  claude
  ```

### Paso 2 — `/instalar`
Escribe `/instalar` y pulsa Enter. Claude:
1. Revisa qué tienes y qué falta (verás una lista con ✅, ❌ y ⚪ — ⚪ es opcional).
2. Instala lo que falte. Si te pide algo que solo puedes hacer tú (la contraseña del ordenador, por ejemplo), te dirá exactamente qué pegar y dónde.
3. Instala las skills de HyperFrames (el editor de vídeo).
4. Te pide las claves de API una a una, con el enlace y los clics para conseguir cada una.

### Paso 3 — Las claves (API keys)
Una clave es como una contraseña que le permite a tu sistema usar un servicio en tu nombre. Se guardan en el archivo `.env` de tu ordenador y **no se comparten nunca**.

| Clave | ¿La necesito? | Dónde se consigue |
|---|---|---|
| **Gemini** | **Sí.** Analiza vídeos y pone la voz | aistudio.google.com/apikey → *Create API key* |
| **KIE** | Si quieres imágenes, clips o música con IA | kie.ai/api-key (recarga saldo en kie.ai) |
| **ElevenLabs** | Opcional: voces más naturales o tu voz clonada | elevenlabs.io → tu perfil → *API Keys* |
| **YouTube** | Opcional: datos de tu canal y de las referencias | console.cloud.google.com → proyecto nuevo → habilitar *YouTube Data API v3* → *Credenciales* → *Clave de API* |

Puedes pegar la clave en el chat y Claude la guarda, o abrir `.env` y pegarla tú después del `=`.

### Paso 4 — Reinicia
Cuando `/instalar` termine, **cierra Claude Code y vuelve a abrirlo** en la misma carpeta. Si no, las skills nuevas no se cargan y el sistema no sabrá editar.

---

## 3. Presenta tu canal (una vez, ~25 minutos)

### `/onboarding` — quién es tu canal
Es una conversación: Claude te pregunta por tu nicho, tu audiencia, el formato, la duración, la voz, tu presupuesto y tus referencias. **Puedes contestar por voz y varias preguntas a la vez.**

Después analiza con Gemini cómo hablan los vídeos de referencia y escribe tres archivos en la carpeta `canal/`:
- `canal.md` — tu canal: nicho, audiencia, formato, voz, presupuesto, lo que nunca haces.
- `voz.md` — cómo se escriben tus guiones: ganchos, estructura, tono, vocabulario.
- `referencias.md` — qué se copia de cada referencia y qué no.

**Léelos.** Si algo no encaja, díselo ("mi audiencia es más joven", "no quiero humor") o edítalo tú: Claude obedece lo que pone ahí.

### `/estilo` — cómo se editan tus vídeos
Pásale enlaces de YouTube de vídeos cuyo estilo quieras copiar, o arrastra los archivos a la carpeta `referencias/`:
```
/estilo https://www.youtube.com/watch?v=XXXX https://www.youtube.com/watch?v=YYYY
```
Gemini mira los vídeos enteros (imagen y sonido) y Claude escribe `canal/estilo.md`: cada cuántos segundos cambia el plano, qué tipo de imágenes, cómo son los subtítulos (letra, tamaño, color), los zooms, la música, los efectos y un *prompt base* para generar imágenes con esa estética.

**Cómo elegir buenas referencias:**
- 2–3 vídeos **del mismo canal**: así separa el estilo de lo que es propio de un vídeo.
- Vídeos que funcionaron (muchas visitas para el tamaño del canal), no los más recientes sin más.
- Del mismo formato que vas a hacer (no mezcles Shorts con vídeos largos).

---

## 4. Uso diario

### Hacer un vídeo desde cero (canales faceless)
```
/video la caída del Imperio Romano, 8 minutos
```
El sistema trabaja en pasos y **se para a pedirte el OK en dos momentos**, antes de gastar dinero:
1. **Guion.** Te enseña el gancho, la estructura y la duración. Pide cambios con normalidad: "el gancho más agresivo", "quita la parte de Constantino".
2. **Plan de planos y coste.** Te dice cuántas imágenes y clips va a generar, con qué modelo y cuánto costará. Genera 1–2 de prueba para que veas la estética.
3. Después lo hace solo: voz → imágenes → montaje con subtítulos y música → render → revisión.
4. Te entrega `final.mp4`, 3 títulos y una descripción con capítulos.

Ideas para pedirlo:
- `/video` sin tema → te propone 5 ideas de tu nicho.
- "Hazme un vídeo de 60 segundos para probar el estilo" → perfecto para la primera vez.
- "Haz el vídeo con el guion que he puesto en entrada/guion.txt".

### Solo el guion
```
/guion 5 inventos romanos que seguimos usando
```
Te da 3 ganchos para elegir y deja el guion en `proyectos/<fecha-tema>/guion.md`. Cuando lo apruebes: "ahora hazlo vídeo".

### Editar tu grabación
1. Arrastra tus archivos a la carpeta `entrada/`: la grabación (o varias tomas), B-roll, música, logo…
2. Escribe:
   ```
   /editar
   ```
3. Te pregunta el formato (horizontal, Short o ambos). Después:
   - Gemini ve la grabación entera y marca lo que sobra: tomas repetidas (se queda la última buena), errores, silencios.
   - Corta todo eso de una vez.
   - Pone subtítulos, zooms en las frases clave, B-roll de tus archivos y textos en pantalla, con tu estilo.
   - Renderiza y te enseña el resultado.

Ideas para pedirlo:
- "Edita lo que he subido y sácame también 3 Shorts de los mejores momentos".
- "Solo quita silencios y errores, sin efectos".
- "Ritmo más rápido, estilo Alex Hormozi".

### Miniatura
```
/miniatura
```
Te propone 3 conceptos, genera 2 variantes del que elijas y guarda la buena como `miniatura.png`.

### Retomar un vídeo a medias
Cada vídeo tiene un `ESTADO.md` con el paso en el que va. Al abrir Claude Code te avisa de los proyectos sin terminar. Di: "sigue con el vídeo de Roma".

### Enseñarle a hacerlo mejor
Cada corrección que hagas sobre el estilo se guarda en `canal/estilo.md` o `canal/voz.md`, así no tienes que repetirla:
- "Los subtítulos más grandes y en amarillo."
- "Menos zoom, se marea uno."
- "Nunca empieces un guion con una pregunta."
- "Las imágenes más oscuras, tipo documental de Netflix."

---

## 5. Cómo hablarle a Claude

- **Habla, no escribas.** Dictar es 3 veces más rápido. Puedes enrollarte: él ordena la idea.
- **Di el resultado que quieres, no los pasos.** "Un Short de 40 segundos con el mejor momento" funciona mejor que explicarle cómo cortarlo.
- **Pídele que te enseñe.** "Enséñame 4 fotogramas del vídeo", "¿qué vas a hacer exactamente?", "¿cuánto va a costar?".
- **Una tarea a la vez.** Termina un vídeo antes de empezar otro en la misma conversación.
- **Conversación nueva para cada vídeo largo.** El contexto se llena; el sistema retoma desde `ESTADO.md` y `canal/`.
- **Si algo sale mal, dilo tal cual.** "Los subtítulos van desfasados medio segundo" es todo lo que necesita.

---

## 6. Lo que cuesta

Pagas directamente a cada servicio lo que uses. Precios orientativos para un vídeo de 10 minutos:

| Tipo de vídeo | Coste aproximado |
|---|---|
| Editar tu grabación (cortes, subtítulos, zooms) | 0,10–0,50 $ |
| Faceless con imágenes IA animadas (~150 planos) | 3–8 $ |
| Faceless con clips de vídeo IA en los momentos clave | 10–40 $ |
| Voz con ElevenLabs en lugar de Gemini | +1–3 $ |

Más el uso de Claude Code de tu plan.

**Cómo no llevarte sustos:**
- Pon tu **presupuesto por vídeo** en `canal/canal.md`. Por encima, el sistema pide permiso.
- Siempre genera **1–2 planos de prueba** antes de lanzar todos.
- Usa **imágenes con movimiento** para la mayoría de planos y **clips de IA** solo para el gancho y los momentos cumbre (cuestan 10–50 veces más).
- Saldo de KIE: "¿cuánto saldo me queda en KIE?".

---

## 7. Dónde está cada cosa

| Carpeta | Qué hay | ¿La tocas tú? |
|---|---|---|
| `canal/` | La memoria de tu canal: identidad, voz, estilo, referencias | Léela y corrígela cuando quieras |
| `referencias/` | Vídeos cuyo estilo quieres copiar | Sí: arrastra archivos aquí |
| `entrada/` | Tus grabaciones, B-roll, música, logos para editar | Sí: arrastra archivos aquí |
| `proyectos/` | Un vídeo por carpeta: guion, voz, imágenes, `final.mp4`, miniatura | Recoge aquí tus vídeos |
| `CLAUDE.md` | El cerebro: cómo trabaja el sistema | Solo si sabes lo que haces |
| `.claude/` | Comandos y skills | No hace falta |
| `scripts/`, `prompts/` | Las herramientas por dentro | No hace falta |
| `.env` | Tus claves | Nunca lo compartas |

Los vídeos pesan mucho: haz copia de `proyectos/` en Drive o en un disco cada cierto tiempo.

---

## 8. Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| Escribo `/video` y no aparece el comando | Asegúrate de haber abierto la carpeta `canal-os` (no otra) en Claude Code |
| Pide hacer algo y no sabe editar | No reiniciaste tras `/instalar`. Cierra y abre Claude Code |
| "Falta GEMINI_API_KEY" | Ejecuta `/instalar` otra vez o pega la clave en `.env` |
| Gemini da error 429 | Has llegado al límite gratis. Espera un minuto o activa la facturación en AI Studio |
| Gemini no puede ver un vídeo de YouTube | El vídeo es privado o tiene restricciones. Descárgalo y ponlo en `referencias/` |
| KIE dice que no hay créditos | Recarga saldo en kie.ai |
| El render tarda muchísimo | Normal en vídeos largos: se hacen por partes. Prueba primero con 30–60 s |
| El vídeo sale genérico, sin estilo | `canal/estilo.md` está vacío o es pobre. Repite `/estilo` con mejores referencias |
| La voz suena rara o lee cosas que no debe | Dile qué palabra o tono falla; puedes probar otra voz ("enséñame 3 voces masculinas") |
| Cualquier otra cosa | Cópiale el error a Claude y dile "arréglalo y explícamelo fácil" |

Para revisar en cualquier momento que todo está bien: "comprueba que todo funciona".

---

## 9. Reglas de oro

- **Tú publicas.** El sistema nunca sube nada a YouTube: revisa cada vídeo antes.
- **Se copia el estilo, no el contenido.** Nada de caras, voces, logos, nombres ni trozos de vídeos de otros canales.
- **Aporta algo propio.** YouTube desmonetiza el contenido producido en masa y repetitivo. Cada vídeo necesita un guion original con valor real.
- **Datos verificados.** En historia, ciencia o finanzas, el sistema busca fuentes. Si un dato te suena raro, pregúntale de dónde sale.
- **Tus claves son tuyas.** No compartas el `.env` ni lo subas a internet.

---

## 10. Lo siguiente

Cuando ya publiques con regularidad, la **fase 2** conecta las estadísticas de tu canal (retención, CTR, qué vídeos funcionan) y monta un panel para verlas, y el sistema aprende de tus resultados. Está explicada en `docs/fase-2-panel.md`.
