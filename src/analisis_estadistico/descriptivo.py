"""Estadísticas básicas para describir la muestra disponible."""

import pandas as pd


VARIABLES = {
    "LBXBPB": "Plomo en sangre",
    "RIDAGEYR": "Edad (años)",
    "CERAD_INMEDIATO": "Memoria inmediata (CERAD)",
    "CFDCSR": "Fluidez verbal",
    "CFDAST": "Codificación de dígitos",
    "CFDDS": "Memoria diferida (CERAD)",
}


def resumen_descriptivo(datos: pd.DataFrame) -> pd.DataFrame:
    """Entrega cantidad, media, mediana, desviación y rango de cada variable."""
    resumen = datos[list(VARIABLES)].describe().T
    resumen = resumen[["count", "mean", "50%", "std", "min", "max"]]
    resumen = resumen.rename(
        columns={
            "count": "n",
            "mean": "promedio",
            "50%": "mediana",
            "std": "desviacion_estandar",
            "min": "minimo",
            "max": "maximo",
        }
    )
    resumen.index = [VARIABLES[nombre] for nombre in resumen.index]
    return resumen.round(2)
