"""Gráficos Matplotlib para explorar distribución, relación y grupos."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go



COLORES_CUARTILES = ["#69B7C2", "#3B91A5", "#28728A", "#174E68"]
COLOR_PRINCIPAL = "#238A8D"
COLOR_RESALTE = "#E07A5F"
COLOR_TEXTO = "#263238"


def _crear_figura():
    """Aplica un formato común para que las gráficas se vean coherentes."""
    figura, eje = plt.subplots(figsize=(9, 4.8), constrained_layout=True)
    figura.patch.set_facecolor("#F7F9FC")
    eje.set_facecolor("#F7F9FC")
    eje.spines["top"].set_visible(False)
    eje.spines["right"].set_visible(False)
    eje.spines["left"].set_color("#CBD5E1")
    eje.spines["bottom"].set_color("#CBD5E1")
    eje.tick_params(colors=COLOR_TEXTO)
    eje.grid(axis="y", color="#CBD5E1", alpha=0.55, linewidth=0.7)
    eje.set_axisbelow(True)
    return figura, eje


def grafico_distribucion_plomo(datos: pd.DataFrame):
    """Muestra un histograma interactivo y marca la mediana."""
    valores = pd.to_numeric(datos["LBXBPB"], errors="coerce").dropna()

    figura = px.histogram(
        x=valores,
        nbins=24,
        color_discrete_sequence=["#0F766E"],
    )
    figura.update_traces(
        hovertemplate=(
            "Plomo en sangre: %{x} µg/dL<br>"
            "Participantes: %{y}<extra></extra>"
        ),
    )
    figura.update_layout(
        xaxis_title="Concentración de plomo en sangre (µg/dL)",
        yaxis_title="Número de participantes",
        bargap=0.08,
        height=420,
        margin=dict(l=20, r=20, t=30, b=20),
    )

    if not valores.empty:
        mediana = valores.median()
        figura.add_vline(
            x=mediana,
            line_color="#EA580C",
            line_dash="dash",
            line_width=2,
            annotation_text=f"Mediana: {mediana:.2f} µg/dL",
            annotation_position="top right",
        )

    return figura


def grafico_dispersion(datos: pd.DataFrame, variable: str, etiqueta: str):
    """Muestra los pares válidos y su tendencia lineal."""
    pares = datos[["LBXBPB", variable]].apply(
        pd.to_numeric, errors="coerce"
    ).dropna()

    figura = go.Figure()
    figura.add_trace(
        go.Scatter(
            x=pares["LBXBPB"],
            y=pares[variable],
            mode="markers",
            marker=dict(color="#0F766E", size=7, opacity=0.55),
            hovertemplate=(
                "Plomo en sangre: %{x:.2f} µg/dL<br>"
                "Puntaje: %{y:g}<extra></extra>"
            ),
            showlegend=False,
        )
    )

    if len(pares) >= 2 and pares["LBXBPB"].nunique() > 1:
        pendiente, intercepto = np.polyfit(pares["LBXBPB"], pares[variable], 1)
        extremos = np.array([pares["LBXBPB"].min(), pares["LBXBPB"].max()])
        figura.add_trace(
            go.Scatter(
                x=extremos,
                y=pendiente * extremos + intercepto,
                mode="lines",
                name="Tendencia lineal",
                line=dict(color="#EA580C", width=3),
                hoverinfo="skip",
            )
        )

    figura.update_layout(
        xaxis_title="Concentración de plomo en sangre (µg/dL)",
        yaxis_title=f"Puntaje · {etiqueta}",
        height=420,
        margin=dict(l=20, r=20, t=30, b=20),
    )
    return figura


def grafico_cuartiles(datos: pd.DataFrame, variable: str, etiqueta: str):
    """Compara los puntajes por cuartil de plomo con cajas interactivas."""
    orden = ["Q1 (Bajo)", "Q2 (Medio-Bajo)", "Q3 (Medio-Alto)", "Q4 (Alto)"]
    figura = go.Figure()

    for cuartil, color in zip(orden, COLORES_CUARTILES):
        puntajes = pd.to_numeric(
            datos.loc[datos["CUARTIL_PLOMO"] == cuartil, variable],
            errors="coerce",
        ).dropna()

        if puntajes.empty:
            continue

        figura.add_trace(
            go.Box(
                y=puntajes,
                name=f"{cuartil}<br>n={len(puntajes)}",
                marker_color=color,
                boxmean=True,
                boxpoints=False,
                showlegend=False,
            )
        )

    if not figura.data:
        figura.add_annotation(
            text="No hay puntajes disponibles para esta selección.",
            x=0.5,
            y=0.5,
            xref="paper",
            yref="paper",
            showarrow=False,
        )

    figura.update_layout(
        xaxis_title="Cuartil de plomo en sangre",
        yaxis_title=f"Puntaje · {etiqueta}",
        height=420,
        margin=dict(l=20, r=20, t=30, b=20),
    )
    return figura

    cajas = eje.boxplot(
        grupos,
        patch_artist=True,
        showmeans=True,
        showfliers=False,
        medianprops={"color": COLOR_RESALTE, "linewidth": 2.2},
        meanprops={"marker": "D", "markerfacecolor": "#F2CC8F", "markeredgecolor": COLOR_TEXTO},
        whiskerprops={"color": "#61717D"},
        capprops={"color": "#61717D"},
    )
    for caja, color in zip(cajas["boxes"], colores):
        caja.set_facecolor(color)
        caja.set_alpha(0.82)

    eje.set_xticks(range(1, len(etiquetas) + 1), etiquetas)
    eje.set_title(f"{etiqueta} según cuartil de plomo", loc="left", color=COLOR_TEXTO, weight="bold")
    eje.set_xlabel("Cuartil relativo dentro de esta muestra")
    eje.set_ylabel(f"Puntaje: {etiqueta}")
    eje.text(
        0.99,
        0.98,
        "Línea dentro de la caja: mediana · rombo: promedio",
        transform=eje.transAxes,
        ha="right",
        va="top",
        color=COLOR_TEXTO,
        fontsize=9,
    )
    return figura
