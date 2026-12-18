---
name: usc-centro-mando
description: Punto de entrada para todo el trabajo de la Unidad de Servicios Culturales. Úsala cuando la persona pida "organízame la semana", "qué tengo pendiente", "ayúdame con la unidad", pida algo que mezcle varias tareas (proyecto + redes + evento), o cuando no esté claro qué skill usar. También guarda el contexto compartido (perfil de la unidad, voz de marca, pilares de contenido, competidores) que leen las demás skills usc-*.
---

# Centro de mando: Unidad de Servicios Culturales

Esta skill hace dos cosas:

1. **Enruta** cada pedido a la skill correcta.
2. **Custodia el contexto** que comparten todas las skills `usc-*`, en la carpeta `contexto/` de esta skill.

## Antes de cualquier tarea

Lee los archivos de `contexto/` que apliquen (están junto a este SKILL.md):

| Archivo | Cuándo leerlo |
|---|---|
| `contexto/perfil-unidad.md` | Siempre. Quién es la unidad, públicos, tono institucional. |
| `contexto/voz-y-estilo.md` | Siempre que se escriba algo que leerá otra persona. |
| `contexto/pilares-contenido.md` | Calendarios, posts, guiones, campañas. |
| `contexto/competidores.md` | Monitoreo, benchmarking, posicionamiento. |

Si un archivo tiene campos `[POR COMPLETAR]` que hacen falta para la tarea, pregunta solo por esos campos (máximo tres preguntas) y ofrece actualizar el archivo con la respuesta.

## Mapa de enrutamiento

| Si la persona pide... | Usa |
|---|---|
| Formular, presentar o dar seguimiento a un proyecto cultural; fondos concursables; marco lógico; presupuesto; informe de cierre | `usc-proyectos-culturales` |
| Oficio, memorando, correo institucional, acta, informe mensual de actividades, POA, solicitud de permisos o espacios | `usc-gestion-administrativa` |
| Plan de publicaciones semanal o mensual, parrilla, calendario editorial | `usc-calendario-editorial` |
| Un post, copy, carrusel o pieza para Facebook, Instagram o TikTok (o adaptar una pieza a las tres) | `usc-contenido-multired` |
| Guion de video corto para TikTok o Reels | `usc-guion-tiktok` |
| Analizar a otras cuentas, benchmarking, "qué está haciendo la competencia" | `usc-monitoreo-competencia` |
| Informe de resultados propios, métricas del mes, reporte para autoridades | `usc-informe-redes` |
| Cubrir un evento de principio a fin (antes, durante, después) | `usc-cobertura-evento` |

Skills externas que conviene combinar si están instaladas:

- Guion literario o técnico de documental: `guion-literario-documental`, `guion-tecnico-documental`.
- Libreto de maestro de ceremonias: `libretos-eventos`.
- Pulido final para que el texto no suene a IA: `humanizar-textos`.
- Instagram a fondo (auditoría de perfil, carruseles, historias): skills `ig-*`.
- Documentos Word y PDF: `docx`, `pdf`. Hojas de cálculo: `xlsx`.

## Modo "organízame"

Cuando la persona pida ordenar su trabajo ("qué hago esta semana", "tengo mil cosas"):

1. Pide o recoge la lista de pendientes (si hay conectores de calendario, correo o Notion disponibles, ofrece revisarlos; no los consultes sin permiso).
2. Clasifica cada pendiente en uno de cuatro frentes: **Producción audiovisual**, **Gestión cultural**, **Comunicación y redes**, **Administrativo**.
3. Prioriza con dos criterios: fecha límite real y peso institucional (lo que ven autoridades o públicos externos va primero).
4. Devuelve una tabla semanal por día, con bloques de producción protegidos (rodaje y edición no se fragmentan en ratos de 30 minutos).
5. Señala qué pendientes puede adelantar Claude ahora mismo y con qué skill.

## Reglas comunes a todas las skills usc-*

- Todo entregable va en **español**, salvo pedido en contrario.
- Cuando haya decisiones de tono o enfoque, entrega **2 o 3 variantes** (por ejemplo formal y cercana, o urgencia y aspiración) y di en una línea para qué sirve cada una.
- Los documentos formales se entregan en **Word (.docx) y su exportación a PDF**, usando las skills `docx` y `pdf` si están disponibles.
- Nada de datos inventados: cifras, fechas, nombres de autoridades, montos de fondos y bases de convocatorias se verifican en la fuente o se marcan como `[VERIFICAR]`.
- El texto tiene que sonar escrito por una persona. Sigue `contexto/voz-y-estilo.md`.
