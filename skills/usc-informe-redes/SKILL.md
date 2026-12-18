---
name: usc-informe-redes
description: Elabora informes de resultados de las redes propias de la Unidad de Servicios Culturales (Facebook, Instagram, TikTok): informe mensual, trimestral o de campaña, informe para autoridades, definición de KPI y metas, y análisis de qué contenidos funcionaron. Úsala cuando la persona pida métricas, resultados, estadísticas, reporte de redes o "cómo nos fue".
---

# Informe de redes propias

Lee `../usc-centro-mando/contexto/perfil-unidad.md` y `../usc-centro-mando/contexto/pilares-contenido.md`.

## Fuentes de datos (en este orden)

1. **Conectores disponibles** de analítica social (Metricool, Windsor, conector de Instagram u otros). Úsalos para leer métricas de la cuenta propia; si no hay cuentas conectadas, dilo y pasa al siguiente punto.
2. **Exportaciones** que la persona suba: Meta Business Suite (Facebook e Instagram) y TikTok Studio permiten descargar datos en CSV o Excel.
3. **Registro manual** en `../usc-monitoreo-competencia/plantillas/publicaciones.csv`.

Para calcular por publicación, usa el script compartido:

```bash
python3 ../usc-monitoreo-competencia/scripts/analizar_redes.py datos.csv --propia "@cuenta_ig,Nombre página FB,@cuenta_tiktok" --desde AAAA-MM-DD --hasta AAAA-MM-DD --salida analisis.md
```

## KPI recomendados

| Objetivo | KPI | Red |
|---|---|---|
| Llegar a más gente | Alcance, cuentas alcanzadas nuevas, vistas | Todas |
| Que el contenido importe | ER por alcance o por vistas, guardados, compartidos | IG, TikTok |
| Construir comunidad | Comentarios, respuestas, mensajes, crecimiento neto de seguidores | Todas |
| Mover a la acción | Clics al enlace, inscripciones, asistencia atribuida a redes | FB, IG |
| Valor institucional | Menciones en medios, alianzas surgidas, uso en informes de vinculación | Transversal |

Cuando hay datos internos (alcance, retención), prefiere **ER por alcance** sobre ER por seguidores. Para TikTok y Reels, revisa también **retención media y porcentaje de reproducción completa**.

## Estructura del informe

1. **Resumen para autoridades** (media página): 3 cifras fuertes, 1 aprendizaje, 1 decisión que se propone.
2. **Resultados por red:** tabla del periodo contra el periodo anterior (variación en %).
3. **Top 5 publicaciones** del periodo con por qué funcionaron (gancho, formato, tema, horario).
4. **Lo que no funcionó** y la hipótesis de por qué.
5. **Rendimiento por pilar** frente a los pesos de `pilares-contenido.md`: ¿se cumplió la mezcla? ¿Qué pilar rinde por encima de su peso?
6. **Comparación con la competencia** (si hay corte de `usc-monitoreo-competencia` del mismo periodo).
7. **Metas del siguiente periodo** (realistas: mejora de 5 a 15 % sobre la línea base es una meta seria).
8. **Ajustes al calendario** que se pasan a `usc-calendario-editorial`.

## Visualización

Incluye gráficos sencillos: evolución de seguidores, interacciones por semana, rendimiento por formato. Una idea por gráfico, con títulos que digan la conclusión ("Los Reels de detrás de escena duplican al resto"), no solo el nombre de la métrica.

## Entrega

- Para la jefatura o autoridades: Word con PDF (skills `docx` y `pdf`), lenguaje sin jerga (explica qué es ER la primera vez).
- Para el equipo: versión corta en Markdown o en una página de Notion si está conectado.
- Ofrece dos versiones del resumen: una **ejecutiva** (cifras y decisiones) y una **narrativa** (para incluir en el informe de actividades de `usc-gestion-administrativa`).

## Reglas

- No inventes cifras. Si falta un dato, escribe `n/d` y explica cómo obtenerlo la próxima vez.
- Señala cambios de algoritmo, campañas pagadas o eventos extraordinarios que expliquen picos.
