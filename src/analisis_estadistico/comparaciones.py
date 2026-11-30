"""Comparación sencilla de resultados entre cuartiles de plomo."""

import pandas as pd


PUNTAJES = {
    "CERAD_INMEDIATO": "Memoria inmediata (CERAD)",
    "CFDCSR": "Fluidez verbal",
    "CFDAST": "Codificación de dígitos",
    "CFDDS": "Memoria diferida (CERAD)",
}


def promedios_por_cuartil(datos: pd.DataFrame) -> pd.DataFrame:
    """Resume el tamaño del grupo y el promedio de las pruebas por cuartil."""
    columnas = list(PUNTAJES)
    grupos = datos.groupby("CUARTIL_PLOMO", observed=False)
    cantidad = grupos["LBXBPB"].count().rename("Participantes con plomo")
    promedios = grupos[columnas].mean().rename(columns=PUNTAJES)
    return pd.concat([cantidad, promedios], axis=1).round(2)
