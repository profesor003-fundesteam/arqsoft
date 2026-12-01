"""Gráficos Matplotlib para explorar distribución, relación y grupos."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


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
    """Muestra cómo se distribuyen los valores de plomo y marca la mediana."""
    valores = pd.to_numeric(datos["LBXBPB"], errors="coerce").dropna()
    figura, eje = _crear_figura()
    eje.hist(valores, bins=24, color=COLOR_PRINCIPAL, edgecolor="#F7F9FC", alpha=0.92)
    mediana = valores.median()
    eje.axvline(
        mediana,
        color=COLOR_RESALTE,
        linestyle="--",
        linewidth=2,
        label=f"Mediana: {mediana:.2f}",
    )
    eje.set_title("Distribución del plomo en sangre", loc="left", color=COLOR_TEXTO, weight="bold")
    eje.set_xlabel("Concentración de plomo en sangre (µg/dL)")
    eje.set_ylabel("Número de participantes")
    eje.legend(frameon=False)
    return figura


def grafico_dispersion(datos: pd.DataFrame, variable: str, etiqueta: str):
    """Compara plomo con una prueba y añade una línea de tendencia lineal."""
    pares = datos[["LBXBPB", variable]].apply(pd.to_numeric, errors="coerce").dropna()
    figura, eje = _crear_figura()
    eje.scatter(
        pares["LBXBPB"],
        pares[variable],
        s=34,
        color=COLOR_PRINCIPAL,
        alpha=0.48,
        edgecolors="none",
    )

    if len(pares) >= 2 and pares["LBXBPB"].nunique() > 1:
        pendiente, intercepto = np.polyfit(pares["LBXBPB"], pares[variable], 1)
        x_linea = np.linspace(pares["LBXBPB"].min(), pares["LBXBPB"].max(), 100)
        eje.plot(
            x_linea,
            pendiente * x_linea + intercepto,
            color=COLOR_RESALTE,
            linewidth=2.5,
            label="Tendencia lineal",
        )
        eje.legend(frameon=False)

    r = pares["LBXBPB"].corr(pares[variable], method="pearson")
    texto_r = "no disponible" if pd.isna(r) else f"{r:.2f}"
    eje.text(
        0.98,
        0.96,
        f"r de Pearson: {texto_r}\nn = {len(pares)}",
        transform=eje.transAxes,
        ha="right",
        va="top",
        color=COLOR_TEXTO,
        bbox={"boxstyle": "round,pad=0.45", "facecolor": "white", "edgecolor": "#D9E2EC"},
    )
    eje.set_title(f"Plomo y {etiqueta.lower()}", loc="left", color=COLOR_TEXTO, weight="bold")
    eje.set_xlabel("Concentración de plomo en sangre (µg/dL)")
    eje.set_ylabel(f"Puntaje: {etiqueta}")
    return figura


def grafico_cuartiles(datos: pd.DataFrame, variable: str, etiqueta: str):
    """Compara medianas y dispersión del puntaje entre cuartiles de plomo."""
    orden = ["Q1 (Bajo)", "Q2 (Medio-Bajo)", "Q3 (Medio-Alto)", "Q4 (Alto)"]
    grupos = []
    etiquetas = []
    colores = []

    for posicion, cuartil in enumerate(orden):
        puntajes = pd.to_numeric(
            datos.loc[datos["CUARTIL_PLOMO"] == cuartil, variable], errors="coerce"
        ).dropna()
        if not puntajes.empty:
            grupos.append(puntajes)
            etiquetas.append(f"{cuartil}\nn={len(puntajes)}")
            colores.append(COLORES_CUARTILES[posicion])

    figura, eje = _crear_figura()
    if not grupos:
        eje.text(
            0.5,
            0.5,
            "No hay puntajes disponibles para comparar.",
            transform=eje.transAxes,
            ha="center",
            va="center",
            color=COLOR_TEXTO,
        )
        eje.set_axis_off()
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
