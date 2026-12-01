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
    datos_completos = cargar_dataset()

    opciones_sexo = sorted(datos_completos["SEXO"].dropna().unique())
    sexo = st.sidebar.selectbox(
        "Filtrar por sexo",
        options=["Todos", *opciones_sexo],
    )

    datos = datos_completos
    if sexo != "Todos":
        datos = datos_completos.loc[datos_completos["SEXO"] == sexo]

    resultados = obtener_resultados(datos)
except (FileNotFoundError, ValueError) as error:
    st.error(str(error))
    st.stop()

col_participantes, col_plomo = st.columns(2)

col_participantes.metric(
    "Participantes incluidos",
    resultados["participantes"],
)

mediana_plomo = datos["LBXBPB"].median()
col_plomo.metric("Mediana de plomo en sangre", f"{mediana_plomo:.2f}")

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
    st.plotly_chart(grafico_distribucion_plomo(datos), key="histograma_plomo")
    st.caption(
    "Cada barra muestra cuántos participantes tienen una concentración "
    "de plomo dentro de ese intervalo. La línea punteada marca la mediana."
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
    correlaciones = resultados["correlaciones"]
    fila = correlaciones.loc[
        correlaciones["Prueba cognitiva"] == NOMBRES[prueba]
    ].iloc[0]

    r = fila["r de Pearson"]
    n = int(fila["n"])

    col_r, col_n = st.columns(2)
    col_r.metric("Correlación de Pearson (r)", f"{r:.3f}" if n >= 2 and r == r else "—")
    col_n.metric("Participantes con ambos datos (n)", n)
    st.plotly_chart(
        grafico_dispersion(datos, prueba, NOMBRES[prueba]),
        key="dispersion_cognicion",
    )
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
    st.plotly_chart(
        grafico_cuartiles(datos, prueba_grupos, NOMBRES[prueba_grupos]),
        key="diagrama_cuartiles",
    )
    st.caption(
        "Cada caja abarca el 50 % central de los puntajes. "
        "La línea dentro de la caja marca la mediana y el rombo marca el promedio. "
        "El valor n indica cuántos participantes tienen un puntaje válido "
        "para la prueba seleccionada en ese grupo."
    )
    st.caption(
        "Los cuartiles Q1–Q4 se definieron con la muestra completa. "
        "El filtro muestra qué participantes del grupo seleccionado "
        "pertenecen a cada cuartil."
    )
    with st.expander(f"Ver promedios por cuartil · {NOMBRES[prueba_grupos]}"):
        st.dataframe(
            resultados["cuartiles"][[NOMBRES[prueba_grupos]]],
            use_container_width=True,
    )

st.caption(
    "Fuente de datos: NHANES 2011–2012. Interpretar los resultados con cautela; "
    "la edad, educación y otros factores también pueden relacionarse con los puntajes."
)
