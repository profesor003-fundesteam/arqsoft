"""Coordina los cálculos; la app de Streamlit puede reutilizar estas funciones."""

from .comparaciones import promedios_por_cuartil
from .correlaciones import correlaciones_con_plomo
from .datos import cargar_dataset
from .descriptivo import resumen_descriptivo


def obtener_resultados(datos=None) -> dict:
    """Ejecuta los módulos estadísticos y devuelve tablas listas para mostrar."""
    if datos is None:
        datos = cargar_dataset()
    return {
        "participantes": len(datos),
        "descriptivo": resumen_descriptivo(datos),
        "correlaciones": correlaciones_con_plomo(datos),
        "cuartiles": promedios_por_cuartil(datos),
    }


def main() -> None:
    """Muestra los resultados en consola para revisar el análisis sin interfaz."""
    resultados = obtener_resultados()
    print("ANÁLISIS EXPLORATORIO DE PLOMO Y PRUEBAS COGNITIVAS")
    print(f"Participantes en el archivo: {resultados['participantes']}\n")
    print("Estadísticas descriptivas:")
    print(resultados["descriptivo"].to_string())
    print("\nCorrelación de Pearson con plomo en sangre:")
    print(resultados["correlaciones"].to_string(index=False))
    print("\nPromedios por cuartil de plomo:")
    print(resultados["cuartiles"].to_string())
    print(
        "\nAlcance: análisis exploratorio de los casos disponibles. "
        "Correlación no implica causalidad; el archivo no incorpora aquí "
        "ponderaciones ni diseño muestral de NHANES."
    )


if __name__ == "__main__":
    main()
