import numpy as np


def generar_uniformes(cantidad, semilla=42):
    if cantidad <= 0:
        raise ValueError("La cantidad de datos debe ser mayor que cero.")

    generador = np.random.default_rng(semilla)
    uniformes = generador.random(cantidad)
    # Se excluye cero para trabajar en el intervalo abierto (0, 1).
    return np.maximum(uniformes, np.nextafter(0.0, 1.0))


def generar_exponenciales(uniformes, tasa):
    if not np.isfinite(tasa) or tasa <= 0:
        raise ValueError("Lambda debe ser un número finito mayor que cero.")

    uniformes = np.asarray(uniformes, dtype=float)
    if not np.all((uniformes > 0) & (uniformes < 1)):
        raise ValueError("Los uniformes deben pertenecer al intervalo (0, 1).")

    # log1p(-U) calcula ln(1-U) con mayor precisión cerca de cero.
    return -np.log1p(-uniformes) / tasa


def calcular_estadisticas(datos):
    return float(np.mean(datos)), float(np.var(datos))


def comparar_estadisticas(datos, tasa):
    media, varianza = calcular_estadisticas(datos)
    media_teorica = 1 / tasa
    varianza_teorica = 1 / tasa**2

    return {
        "tasa": tasa,
        "media_teorica": media_teorica,
        "media": media,
        "error_media": abs(media - media_teorica) / media_teorica * 100,
        "varianza_teorica": varianza_teorica,
        "varianza": varianza,
        "error_varianza": abs(varianza - varianza_teorica) / varianza_teorica * 100,
    }
