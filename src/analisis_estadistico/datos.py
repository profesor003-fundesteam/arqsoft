"""Carga y validación del dataset que entrega el pipeline."""

from pathlib import Path

import pandas as pd


COLUMNAS_NECESARIAS = [
    "LBXBPB",
    "RIDAGEYR",
    "CERAD_INMEDIATO",
    "CFDCSR",
    "CFDAST",
    "CFDDS",
    "CUARTIL_PLOMO",
]


def ruta_dataset() -> Path:
    """Devuelve la ruta del CSV situado en la raíz del repositorio."""
    return Path(__file__).resolve().parents[2] / "nhanes_plomo_cognicion_2011.csv"


def cargar_dataset(ruta=None) -> pd.DataFrame:
    """Lee el CSV preparado y avisa si faltan columnas para el análisis."""
    archivo = Path(ruta) if ruta else ruta_dataset()
    if not archivo.exists():
        raise FileNotFoundError(
            f"No se encontró {archivo}. Revisa que el pipeline haya generado el CSV."
        )

    datos = pd.read_csv(archivo)
    faltantes = [nombre for nombre in COLUMNAS_NECESARIAS if nombre not in datos.columns]
    if faltantes:
        raise ValueError(f"Al dataset le faltan estas columnas: {faltantes}")
    return datos
