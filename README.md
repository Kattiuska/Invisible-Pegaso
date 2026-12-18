# Invisible-Pegaso
Invisible Pegaso, fruto de la primera residencia artística de la Universidad Católica de Cuenca, une al artista Solimán López y al microbiólogo Andrés Yarzábal. Con hielo fósil del Chimborazo y bacterias que extraen cobre de la basura electrónica, la pieza reflexiona sobre el falso progreso, el deshielo y la basura espacial que gira sobre nosotros.

---

## Skills de la Unidad de Servicios Culturales

Este repositorio también es un **plugin de Claude Code** con nueve skills para el trabajo de la unidad: gestión cultural, administración, contenido para Facebook, Instagram y TikTok, y monitoreo de la competencia.

| Skill | Para qué sirve |
|---|---|
| `usc-centro-mando` | Punto de entrada. Organiza la semana, decide qué skill usar y guarda el contexto compartido (perfil, voz, pilares, competidores). |
| `usc-proyectos-culturales` | Formular, revisar y dar seguimiento a proyectos culturales y postulaciones a fondos. |
| `usc-gestion-administrativa` | Oficios, memorandos, correos, actas, informes de actividades y POA. |
| `usc-calendario-editorial` | Parrillas semanales y mensuales para las tres redes. |
| `usc-contenido-multired` | Una idea convertida en piezas distintas para Facebook, Instagram y TikTok, con variantes de tono. |
| `usc-guion-tiktok` | Guiones de TikTok y Reels con planos, audio y texto en pantalla. |
| `usc-monitoreo-competencia` | Benchmarking mensual de otras cuentas, con script de métricas y fichas de competidores. |
| `usc-informe-redes` | Informes de resultados propios para el equipo y las autoridades. |
| `usc-cobertura-evento` | Plan completo antes, durante y después de un evento. |

### Primer paso

Completa los campos `[POR COMPLETAR]` en `skills/usc-centro-mando/contexto/`: cuentas oficiales, competidores, firmante y fechas propias. Todas las skills leen de ahí.

### Cómo usarlas

- **En este repositorio:** ya están activas (`.claude/skills` apunta a `skills/`). Pide la tarea en lenguaje natural ("arma el calendario de enero", "analiza a la competencia de este mes") o invócalas con `/usc-centro-mando`.
- **En cualquier otro proyecto:** instala el plugin.

  ```
  /plugin marketplace add kattiuska/invisible-pegaso
  /plugin install servicios-culturales@servicios-culturales-marketplace
  ```

### Script de métricas

```bash
python3 skills/usc-monitoreo-competencia/scripts/analizar_redes.py \
  skills/usc-monitoreo-competencia/plantillas/publicaciones.csv \
  --propia "@cuenta_propia,Cuenta propia"
```

Solo necesita Python 3. La plantilla CSV trae filas de ejemplo que se borran antes de cargar datos reales.
