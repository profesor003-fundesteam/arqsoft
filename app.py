"""Interfaz mínima de Streamlit para explorar los resultados de Jesús Alveo."""

import streamlit as st

from src.analisis_estadistico.correlaciones import NOMBRES, PRUEBAS
from src.analisis_estadistico.datos import cargar_dataset
from src.analisis_estadistico.descriptivo import resumen_descriptivo
from src.analisis_estadistico.graficos import (
    grafico_cuartiles,
    grafico_dispersion,
    grafico_distribucion_plomo,
)
from src.analisis_estadistico.main import obtener_resultados


st.set_page_config(page_title="ArqSoft | Análisis estadístico", page_icon="📊")
st.title("Plomo en sangre y pruebas cognitivas")
st.caption("Explorador estadístico del conjunto NHANES 2011–2012 preparado por ArqSoft")

try:
    datos = cargar_dataset()
    resultados = obtener_resultados(datos)
except (FileNotFoundError, ValueError) as error:
    st.error(str(error))
    st.stop()

st.metric("Participantes en el archivo", resultados["participantes"])
st.info(
    "Explora patrones observados en los registros disponibles. El análisis no demuestra "
    "causalidad ni estima resultados representativos de toda la población: todavía se "
    "deben incorporar las ponderaciones y el diseño muestral de NHANES."
)

tab_distribucion, tab_relacion, tab_grupos = st.tabs(
    ["Distribución", "Relación entre variables", "Comparar grupos"]
)

with tab_distribucion:
    st.subheader("¿Cómo se distribuyen los valores de plomo?")
    st.pyplot(grafico_distribucion_plomo(datos), use_container_width=True)
    st.caption(
        "El histograma agrupa los valores en intervalos. La línea punteada marca la mediana "
        "de los participantes incluidos."
    )
    with st.expander("Ver estadísticas descriptivas"):
        st.dataframe(resumen_descriptivo(datos), use_container_width=True)

with tab_relacion:
    st.subheader("¿Cómo se relaciona el plomo con una prueba cognitiva?")
    prueba = st.selectbox(
        "Selecciona una prueba",
        options=PRUEBAS,
        format_func=lambda codigo: NOMBRES[codigo],
        key="prueba_relacion",
    )
    st.pyplot(grafico_dispersion(datos, prueba, NOMBRES[prueba]), use_container_width=True)
    st.caption(
        "Cada punto representa un participante. La línea muestra la tendencia lineal general; "
        "el valor r resume la asociación lineal, no una relación de causa y efecto."
    )
    with st.expander("Ver correlaciones de todas las pruebas"):
        st.dataframe(resultados["correlaciones"], hide_index=True, use_container_width=True)

with tab_grupos:
    st.subheader("¿Cambian los puntajes entre grupos de exposición?")
    prueba_grupos = st.selectbox(
        "Selecciona una prueba",
        options=PRUEBAS,
        format_func=lambda codigo: NOMBRES[codigo],
        key="prueba_grupos",
    )
    st.pyplot(
        grafico_cuartiles(datos, prueba_grupos, NOMBRES[prueba_grupos]),
        use_container_width=True,
    )
    st.caption(
        "La caja muestra la distribución central de los puntajes; los tamaños de grupo "
        "aparecen bajo cada cuartil. Q1–Q4 son grupos relativos a este archivo, no categorías clínicas."
    )
    with st.expander("Ver promedios exactos por cuartil"):
        st.dataframe(resultados["cuartiles"], use_container_width=True)

st.caption(
    "Fuente de datos: NHANES 2011–2012. Interpretar los resultados con cautela; "
    "la edad, educación y otros factores también pueden relacionarse con los puntajes."
)
