# ArqSoft | Análisis de datos sobre la exposición al plomo y su impacto en la sociedad

**Samsung Innovation Campus**

## 👥 Equipo de desarrollo

Proyecto desarrollado por el grupo **ArqSoft**, conformado por:

- David Ramos
- Jesús Alveo
- Roniel Quintero
- Sarai Aguilar

## 📌 Descripción del proyecto

Este proyecto busca analizar la posible relación entre la exposición al plomo y sus efectos en la salud y la sociedad, utilizando herramientas de análisis de datos y estadística.

A través de la recopilación de información de fuentes confiables, pretendemos identificar patrones, tendencias y posibles correlaciones que permitan comprender mejor cómo la exposición al plomo puede relacionarse con diferentes problemáticas sociales y de salud.

El proyecto se desarrollará mediante el procesamiento de datos, análisis estadísticos y visualizaciones que faciliten la interpretación de los resultados.

## 🎯 Objetivo general

Desarrollar una solución basada en análisis de datos que permita estudiar la relación entre la exposición al plomo y sus posibles efectos en la salud y la sociedad, utilizando métodos estadísticos para identificar tendencias, correlaciones y patrones relevantes.

## 🔍 ¿Qué buscamos analizar?

Entre las principales líneas de investigación se encuentran:

- **Exposición al plomo:** estudiar los niveles de plomo registrados en diferentes poblaciones.
- **Salud cognitiva:** explorar posibles relaciones entre la exposición al plomo y el rendimiento cognitivo.
- **Impacto social:** investigar posibles asociaciones entre la exposición al plomo y determinados indicadores sociales.
- **Tendencias temporales:** observar cómo evolucionan los indicadores a través del tiempo.

Estas líneas de investigación permitirán explorar diferentes perspectivas del problema sin asumir de antemano que existe una relación causal entre las variables.

## ⚙️ Metodología de trabajo

El proyecto seguirá un flujo de procesamiento y análisis de datos:

1. **Recolección de datos:** obtener información de fuentes oficiales, investigaciones y conjuntos de datos públicos.
2. **Exploración de datos:** identificar las variables disponibles, sus tipos, distribución y calidad.
3. **Limpieza de datos:** tratar valores faltantes, duplicados e inconsistencias.
4. **Integración de datos:** combinar diferentes fuentes mediante identificadores o variables comunes cuando sea metodológicamente válido.
5. **Transformación de datos:** crear nuevas variables y preparar la información para su análisis.
6. **Análisis estadístico:** aplicar medidas como media, mediana, correlación de Pearson y medias móviles.
7. **Visualización:** representar los resultados mediante gráficos y dashboards.
8. **Interpretación:** presentar los hallazgos y formular recomendaciones basadas en la evidencia.

## 📊 Herramientas y tecnologías

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje principal para el procesamiento y análisis. |
| Pandas | Manipulación, limpieza e integración de datos. |
| NumPy | Operaciones numéricas y estadísticas. |
| Matplotlib / Seaborn | Visualización de datos. |



## 📚 Conceptos de análisis de datos

Durante el desarrollo se trabajará con los siguientes conceptos:

- **DataFrames:** estructuras tabulares que permiten organizar información en filas y columnas.
- **Series:** estructuras unidimensionales utilizadas para representar una columna de datos.
- **Data Cleaning:** proceso de identificación y tratamiento de datos incorrectos o incompletos.
- **Data Integration:** combinación de diferentes fuentes de información.
- **Media móvil:** técnica que permite suavizar las fluctuaciones de una serie temporal para identificar tendencias.
- **Correlación de Pearson:** medida estadística que permite estudiar la relación lineal entre dos variables.
- **Feature Engineering:** creación de nuevas variables a partir de los datos existentes.
- **Dashboards:** paneles visuales que permiten comunicar los resultados del análisis.

## 💡 Resultados esperados

Al finalizar el proyecto esperamos contar con:

- Un conjunto de datos organizado y procesado para el análisis.
- Un análisis estadístico que permita identificar patrones y posibles correlaciones.
- Gráficos que faciliten la comprensión de las tendencias encontradas.
- Dashboards para presentar los principales resultados.
- Una propuesta de medidas preventivas para reducir los riesgos asociados a la exposición al plomo.
- Una propuesta de integración de inteligencia artificial para facilitar la consulta de recomendaciones y medidas de prevención.

## 📊 Avance de análisis estadístico 

Como primer producto se propone una **ficha interactiva de evidencia**: una pantalla en Streamlit donde una persona interesada pueda revisar cuántos registros se analizaron, las estadísticas descriptivas, las correlaciones entre plomo y pruebas cognitivas, y las diferencias de promedios entre cuartiles de exposición. La idea es comunicar qué muestran los datos y también sus límites, en lugar de presentar una correlación como si fuera una causa.

El código está separado para que cada cálculo pueda entenderse y modificarse de forma independiente:

```text
app.py                              # Interfaz mínima en Streamlit
src/
└── analisis_estadistico/
    ├── datos.py                    # Carga y validación del CSV
    ├── descriptivo.py              # Media, mediana, dispersión y rango
    ├── correlaciones.py            # Correlación de Pearson
    ├── comparaciones.py            # Resumen por cuartil de plomo
    ├── graficos.py                 # Histogramas, dispersión y diagramas de caja
    └── main.py                     # Coordina los cálculos y permite ejecutarlos
```

La interfaz muestra gráficos primero y deja las tablas exactas como detalle desplegable. Incluye un histograma de plomo, un diagrama de dispersión con la correlación de Pearson y una comparación de puntajes entre cuartiles. Con el entorno del proyecto instalado, se puede revisar el análisis en consola con `python src/analisis.py` o abrir la interfaz con `streamlit run app.py`. Ambos modos consumen el CSV que entrega el pipeline y las mismas funciones estadísticas.

**Alcance actual:** análisis exploratorio de datos de NHANES 2011–2012. Los grupos Q1–Q4 son relativos a esta muestra y no son categorías clínicas. El análisis no ajusta todavía por edad, educación u otros posibles factores, ni incorpora las ponderaciones y el diseño muestral complejo de NHANES; por ello, no se deben presentar sus resultados como estimaciones representativas de toda la población ni como evidencia causal.


## ⚠️ Consideraciones

El proyecto tiene un enfoque estadístico y exploratorio. Los resultados permitirán identificar asociaciones y tendencias, pero no demostrarán por sí solos relaciones de causalidad.

Las conclusiones estarán condicionadas por la calidad, disponibilidad y representatividad de los datos utilizados.


**ArqSoft | Samsung Innovation Campus**

*Transformando datos en información para comprender problemáticas reales.*
