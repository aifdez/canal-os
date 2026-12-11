# Fase 2 — analítica y panel del canal

La fase 1 hace los vídeos. La fase 2 cierra el círculo: **medir qué funciona y producir más de eso.**
No está construida a propósito: se monta cuando el canal ya publica con regularidad.

## Qué tendrá

1. **Datos diarios del canal** → una base de datos local (`data/canal.db`, SQLite):
   - Públicos (YouTube Data API, ya conectada): visitas, likes, comentarios por vídeo.
   - Privados (YouTube Analytics API con OAuth): retención por segundo, CTR de miniatura, fuentes de tráfico,
     suscriptores ganados por vídeo, ingresos.
   - Competencia: los vídeos nuevos de los canales de referencia y sus outliers.
2. **Panel** (una web local o publicada) con: vídeos por rendimiento, curva de retención de cada uno, qué temas,
   duraciones y miniaturas funcionan mejor, y próximos vídeos en producción (de `proyectos/*/ESTADO.md`).
3. **Bucle de mejora:** cada semana, Claude cruza la retención con el guion (¿en qué frase se va la gente?) y
   actualiza `canal/voz.md` y `canal/estilo.md` con lo aprendido; y propone ideas nuevas a partir de los outliers
   de la competencia.

## Cómo pedírselo a Claude cuando llegue el momento

> "Quiero la fase 2 de docs/fase-2-panel.md. Empieza por guardar cada día en data/canal.db las estadísticas de
> mis vídeos y de los canales de canal/referencias.md, y hazme un panel local donde vea qué vídeos funcionan
> mejor y por qué. Explícame antes qué claves necesitas."

Claude te pedirá crear un cliente OAuth en Google Cloud (para la Analytics API) y programará la recogida diaria.
