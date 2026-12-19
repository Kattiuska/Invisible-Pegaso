---
name: usc-monitoreo-competencia
description: Hace seguimiento a la competencia directa y a referentes de la Unidad de Servicios Culturales en Facebook, Instagram y TikTok, y convierte lo observado en acciones para destacar. Úsala para benchmarking, "qué está haciendo la competencia", fichas de competidores, comparación de frecuencia, formatos, engagement y temas, detección de oportunidades, revisión de anuncios pagados de otras cuentas y monitoreo mensual recurrente.
---

# Monitoreo de competencia

Lee `../usc-centro-mando/contexto/competidores.md` (lista de cuentas), `../usc-centro-mando/contexto/perfil-unidad.md` y `../usc-centro-mando/contexto/pilares-contenido.md`.

El objetivo no es copiar: es **encontrar lo que el público ya premia y lo que nadie está haciendo**, para que la unidad ocupe ese espacio con su propia voz.

## Ética y límites

- Solo datos **públicos**: lo que ve cualquier persona en el perfil, y la Biblioteca de Anuncios de Meta.
- Nada de cuentas falsas, ni pedir datos internos a terceros, ni herramientas que violen las condiciones de las plataformas.
- Las conclusiones sobre otras instituciones se quedan en documentos internos. No se publica nada que las desacredite.

## Tres modos de trabajo

### 1. Arranque (una vez)

Si `competidores.md` está vacío o incompleto:

1. Propón candidatos por tipo (directa, atención local, aspiracional). Si hay búsqueda web disponible, búscalos y verifica que las cuentas existen y están activas (última publicación hace menos de 30 días).
2. Pide a la persona que elija de 4 a 8 cuentas para el nivel 1 (análisis completo); el resto va al nivel 2 (seguimiento ligero de las 3 publicaciones top por mes).
3. Actualiza `competidores.md` con los usuarios de cada red.
4. Haz una **ficha por cuenta** con `plantillas/ficha-competidor.md`.

### 2. Corte mensual (recurrente)

1. **Recolección de datos.** De cada cuenta y red, las publicaciones del periodo (ideal: un mes; mínimo: las últimas 12 por red). Llena `plantillas/publicaciones.csv` con una fila por publicación. Formas de conseguir los datos, en este orden:
   - **Herramientas conectadas**: si hay conector de Metricool (función de competidores), Windsor u otra herramienta de analítica con datos de competencia, úsala primero.
   - **Biblioteca de Anuncios de Meta**: si hay conector de Meta Ads, búscala para ver si los competidores pagan publicidad, qué anuncian y desde cuándo.
   - **Lectura de páginas públicas**: con herramientas de scraping o navegador, si están disponibles y la plataforma lo permite. Instagram y TikTok suelen bloquear la lectura automática: si falla, no insistas.
   - **Registro manual** (siempre funciona): la persona o un practicante copia los números visibles al CSV, 20 minutos por cuenta al mes. Indica exactamente qué copiar.
   - Para la cuenta propia, usa las estadísticas nativas (Meta Business Suite, TikTok Studio) o el conector disponible.
2. **Cálculo.** Ejecuta el script:

   ```bash
   python3 scripts/analizar_redes.py publicaciones.csv --propia "@cuenta_ig,Nombre página FB,@cuenta_tiktok" --desde AAAA-MM-DD --hasta AAAA-MM-DD --salida analisis.md
   ```

   La ruta del script es relativa a la carpeta de esta skill. Calcula por red y cuenta: frecuencia, interacciones promedio y mediana, ER por seguidores, ER por vistas, peso de la conversación, mejor formato, mejor día, mejor pilar, publicaciones top, y la posición de la cuenta propia frente a la mediana de las demás.
3. **Lectura cualitativa.** Abre las 3 publicaciones top de cada competidor (o pide capturas) y analiza: gancho, formato, duración, quién aparece, tono, CTA, uso de audio, hora.
4. **Informe** con la estructura de abajo.

### 3. Alerta puntual

Cuando la persona diga "mira lo que publicó X": analiza esa pieza (por qué funcionó o no), compárala con lo que la unidad tiene planificado y propone una respuesta propia en 48 horas si vale la pena, o explica por qué no conviene reaccionar.

## Estructura del informe mensual

1. **Lo esencial en 5 líneas:** dónde gana la unidad, dónde pierde, y la oportunidad más clara.
2. **Tabla comparativa por red** (salida del script).
3. **Qué le funciona a cada competidor:** formatos, temas, ganchos, horarios. Con ejemplos enlazados.
4. **Mapa de espacios vacíos:** temas o formatos que el público pide (por comentarios o por respuesta) y que nadie cubre bien. Cruzar con los pilares propios.
5. **Anuncios pagados detectados** (si se revisó la biblioteca de Meta).
6. **Tres acciones para las próximas cuatro semanas**, cada una con: qué hacer, en qué red, cómo se medirá, y meta concreta (por ejemplo, "subir ER por vistas en TikTok de 7,1 % a 8,5 % con una serie de perfiles estudiantiles").
7. **Seguimiento de las acciones del mes anterior:** cuáles se hicieron y qué resultado dieron.

Entrega en Word con PDF (skills `docx` y `pdf`) si es para compartir con la jefatura; en Markdown si es de uso interno. Ofrece guardar el CSV del mes como histórico para comparar tendencia en los cortes siguientes.

## Cómo leer las métricas sin engañarse

- **Cuentas grandes tienen ER más bajo**: compara ER, no solo interacciones totales.
- **En TikTok y Reels, ER por vistas** es más justo que por seguidores (el alcance no depende de los seguidores).
- **Una publicación viral distorsiona el promedio**: mira la mediana.
- **Con menos de 8 publicaciones por cuenta**, habla de señales, no de conclusiones.
- Seguidores que crecen de golpe sin aumento de interacciones pueden ser campañas pagadas o cuentas de baja calidad: anótalo como hipótesis, no como hecho.
