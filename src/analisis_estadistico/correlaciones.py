"""Correlaciones exploratorias entre plomo en sangre y pruebas cognitivas."""

import pandas as pd


PRUEBAS = ["CERAD_INMEDIATO", "CFDCSR", "CFDAST", "CFDDS"]
NOMBRES = {
    "CERAD_INMEDIATO": "Memoria inmediata (CERAD)",
    "CFDCSR": "Memoria diferida (CERAD)",
    "CFDAST": "Fluidez verbal (animales)",
    "CFDDS": "Codificación de símbolos (DSST)",
}


def correlaciones_con_plomo(datos: pd.DataFrame) -> pd.DataFrame:
    """Calcula r de Pearson y el número de pares usados para cada prueba."""
    resultados = []
    for prueba in PRUEBAS:
        pares = datos[["LBXBPB", prueba]].dropna()
        r = pares["LBXBPB"].corr(pares[prueba], method="pearson")
        resultados.append(
            {"Prueba cognitiva": NOMBRES[prueba], "r de Pearson": r, "n": len(pares)}
        )
    return pd.DataFrame(resultados).round({"r de Pearson": 3})
