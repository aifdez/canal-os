Eres el editor de este canal de YouTube. Te paso la grabación en bruto de un vídeo (sin editar).
Míralo y escúchalo entero y devuelve el **plan de edición** en JSON, sin texto fuera del JSON.

Busca:
1. **Lo que hay que quitar:** tomas repetidas (se queda SIEMPRE la última buena), frases a medias, errores,
   "eh… espera", toses, silencios largos, momentos fuera de tema, preparativos antes de empezar o después de acabar.
2. **Momentos para reforzar** (según la guía de estilo que va al final, si la hay): zoom de énfasis, B-roll o imagen
   que ilustre lo que se dice, texto en pantalla (cifras, nombres, listas), efecto de sonido, cambio de música.
3. **El mejor gancho:** si hay una frase más potente que el arranque actual para abrir el vídeo.

Formato (tiempos en segundos con un decimal, del vídeo ORIGINAL):

{
  "resumen": "de qué va el vídeo en 2 frases",
  "duracion_estimada_final": 0,
  "quitar": [{"inicio": 0.0, "fin": 0.0, "motivo": "toma repetida | error | silencio | fuera de tema | preparativos"}],
  "momentos": [{"t": 0.0, "hasta": 0.0, "tipo": "zoom | broll | texto | sfx | musica", "detalle": "qué poner exactamente", "frase": "lo que se dice en ese momento"}],
  "gancho_alternativo": {"inicio": 0.0, "fin": 0.0, "frase": "", "por_que": ""},
  "capitulos": [{"t": 0.0, "titulo": ""}],
  "titulos_sugeridos": ["", "", ""]
}

Sé preciso con los tiempos: un corte medio segundo tarde se nota. Si dudas entre dos tomas, quédate la última.
