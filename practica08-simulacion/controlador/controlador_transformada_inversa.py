import csv
from pathlib import Path

from modelo.transformada_inversa import (
    calcular_estadisticas,
    comparar_estadisticas,
    generar_exponenciales,
    generar_uniformes,
)
from vista.resultados import graficar_distribuciones, mostrar_resultados


def guardar_comparacion(estadisticas_uniformes, comparaciones, cantidad, semilla, ruta):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    columnas = [
        "distribucion", "lambda", "cantidad", "semilla",
        "media_teorica", "media_experimental", "error_media_porcentaje",
        "varianza_teorica", "varianza_experimental", "error_varianza_porcentaje",
    ]
    media, varianza = estadisticas_uniformes
    filas = [{
        "distribucion": "uniforme", "lambda": "",
        "cantidad": cantidad, "semilla": semilla,
        "media_teorica": 0.5, "media_experimental": media,
        "error_media_porcentaje": abs(media - 0.5) / 0.5 * 100,
        "varianza_teorica": 1 / 12, "varianza_experimental": varianza,
        "error_varianza_porcentaje": abs(varianza - 1 / 12) / (1 / 12) * 100,
    }]
    for resultado in comparaciones:
        filas.append({
            "distribucion": "exponencial", "lambda": resultado["tasa"],
            "cantidad": cantidad, "semilla": semilla,
            "media_teorica": resultado["media_teorica"],
            "media_experimental": resultado["media"],
            "error_media_porcentaje": resultado["error_media"],
            "varianza_teorica": resultado["varianza_teorica"],
            "varianza_experimental": resultado["varianza"],
            "error_varianza_porcentaje": resultado["error_varianza"],
        })
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)


def ejecutar_practica():
    cantidad = 10_000
    tasas = [0.5, 1.0, 2.0]
    semilla = 42

    uniformes = generar_uniformes(cantidad, semilla)
    muestras = {}
    comparaciones = []

    for tasa in tasas:
        datos = generar_exponenciales(uniformes, tasa)
        muestras[tasa] = datos
        comparaciones.append(comparar_estadisticas(datos, tasa))

    estadisticas_uniformes = calcular_estadisticas(uniformes)
    mostrar_resultados(uniformes, estadisticas_uniformes, muestras, comparaciones)
    carpeta_proyecto = Path(__file__).resolve().parents[1]
    ruta_csv = carpeta_proyecto / "resultados" / "comparacion.csv"
    guardar_comparacion(estadisticas_uniformes, comparaciones, cantidad, semilla, ruta_csv)
    print(f"\nTabla comparativa guardada en: {ruta_csv}")
    carpeta_salida = carpeta_proyecto / "graficas"
    graficar_distribuciones(uniformes, muestras, carpeta_salida)
