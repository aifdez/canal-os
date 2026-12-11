---
name: guionista
description: Escribir guiones de YouTube con la voz de este canal — ideas, ganchos, estructura de retención y texto listo para locutar. Úsala cuando el usuario pida un guion, ideas de vídeos, un gancho, adaptar un vídeo de referencia a su canal, o use /guion.
---

# Guionista del canal

Antes de escribir, lee `canal/voz.md` (cómo habla el canal) y `canal/canal.md` (audiencia, duración, límites).
Si `voz.md` está `PENDIENTE`, avisa y propón `/onboarding`; si el usuario quiere seguir, escribe en un tono
claro y cercano y apunta que la voz no está calibrada.

## Proceso

1. **Ángulo.** Un vídeo = una promesa concreta. Reformula el tema como la pregunta que el espectador quiere ver
   resuelta. Si el tema viene de un vídeo de referencia, cuenta lo mismo **con un ángulo, estructura y
   ejemplos propios**: nunca una traducción ni un parafraseo frase a frase.
2. **Investigación (canales de datos, historia, ciencia, finanzas, true crime…).** Busca y verifica los hechos en
   fuentes fiables antes de escribir. Apunta las fuentes al final de `guion.md`. **No inventes cifras, fechas ni
   citas.** Si algo no se puede verificar, no va, o va como "se dice que…".
3. **Tres ganchos.** Escribe 3 versiones de los primeros 15–30 s siguiendo las fórmulas de `canal/voz.md`.
   Que el usuario elija (o elige tú y di por qué).
4. **Estructura.** La plantilla de `canal/voz.md`. Longitud: duración objetivo × palabras por minuto del canal
   (si no se sabe, ~150 palabras/min en español: 10 min ≈ 1.500 palabras).
5. **Escribir.** Con las reglas de `canal/voz.md`. Además:
   - Un bucle abierto al final de cada sección que tire hacia la siguiente.
   - Frases que se dicen bien en voz alta: cortas, sin paréntesis, sin listas con viñetas.
   - Nada de muletillas de IA: "en el vasto mundo de", "sumérgete", "adentrémonos", "no es solo X, es Y" repetido,
     "en conclusión", "un viaje fascinante", "cabe destacar". Si suena a redacción del colegio, reescríbelo.
6. **Repaso de retención.** Lee el guion como el espectador más impaciente: ¿hay algún tramo de 30 s donde podría
   irse? Recórtalo o ponle una pregunta/giro.

## Entregables (en `proyectos/AAAA-MM-DD-slug/`)

- `guion.md`: título de trabajo, gancho elegido, guion por secciones con indicaciones de plano entre corchetes
  (`[VISUAL: mapa de Roma en el 410 d.C.]`), recuento de palabras, duración estimada y fuentes.
- `guion-locucion.md`: **solo** el texto que se lee, sin corchetes ni títulos. Párrafos separados por línea en
  blanco (se locutan por trozos). Cifras y siglas escritas como se pronuncian ("mil cuatrocientos diez",
  "la O-N-U") cuando la voz IA pueda leerlas mal.
- `ESTADO.md` creado o actualizado: "Guion escrito — pendiente de aprobación".

Enséñale al usuario el gancho, la estructura (una línea por sección) y la duración; el guion completo está en el archivo.
Cuando lo apruebe, ofrece `/video` para producirlo. Si corrige el tono o el estilo, **actualiza `canal/voz.md`**.
