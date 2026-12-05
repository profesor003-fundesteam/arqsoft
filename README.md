# NeuroPb | Análisis de la exposición al plomo y el desempeño cognitivo

**Samsung Innovation Campus · Curso C&P**

**Equipo ArqSoft** — David Ramos, Jesús Alveo, Roniel Quintero y Sarai Aguilar.

## Planteamiento del problema

La exposición al plomo representa un riesgo para la salud y puede afectar el sistema nervioso y las funciones cognitivas. NeuroPb utiliza datos públicos de NHANES 2011–2012, una encuesta de los CDC de Estados Unidos, para explorar si los niveles de plomo en sangre se relacionan con el desempeño en pruebas cognitivas.

## Objetivos

### Objetivo general

Explorar la relación entre los niveles de plomo en sangre y el desempeño cognitivo mediante el análisis de datos en Python.

### Objetivos específicos

- Integrar y procesar los datos de plomo en sangre y de las pruebas cognitivas.
- Analizar posibles asociaciones estadísticas entre el nivel de plomo y los puntajes.
- Comparar los puntajes entre grupos según el nivel de plomo en sangre.
- Visualizar los resultados de forma interactiva.

## Herramientas utilizadas

| Herramienta | Uso |
| --- | --- |
| Python | Lenguaje de programación del proyecto. |
| pandas | Organización, limpieza e integración de los datos. |
| NumPy | Operaciones numéricas. |
| Matplotlib | Creación de gráficos. |
| seaborn | Visualización estadística. |
| Streamlit | Desarrollo de la aplicación web interactiva. |

## Breve explicación del proyecto

NeuroPb integra las mediciones de plomo en sangre con los resultados de las pruebas cognitivas y presenta el análisis en un panel interactivo de Streamlit con tres secciones:

- **Distribución.** Un histograma muestra cómo se concentran los niveles de plomo en sangre y marca la mediana.
- **Relación entre variables.** Un gráfico de dispersión muestra la relación entre el nivel de plomo y el puntaje de la prueba seleccionada. La correlación de Pearson indica la dirección y la fuerza de la relación lineal.
- **Comparar grupos.** Un diagrama de cajas compara los puntajes entre cuatro grupos (Q1–Q4), ordenados de menor a mayor nivel de plomo dentro de la muestra.

El análisis es exploratorio. Los resultados describen asociaciones en los registros analizados y la causa de las diferencias observadas queda abierta.

Con las dependencias instaladas, puedes abrir el panel con `streamlit run app.py` o consultar las tablas en la terminal con `python src/analisis.py`.
