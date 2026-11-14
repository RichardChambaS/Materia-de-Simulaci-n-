import math

from modelo.generador import Generador


def simular(n, semilla):
    """Lanza N dardos en [-1, 1) x [-1, 1) y estima pi."""
    if n <= 0:
        raise ValueError("El número de dardos debe ser positivo.")
    generador = Generador(semilla)
    dentro = 0
    for _ in range(n):
        x = 2 * generador.siguiente() - 1
        y = 2 * generador.siguiente() - 1
        if x * x + y * y <= 1:
            dentro += 1
    estimacion = 4.0 * dentro / n
    return {
        "n": n,
        "semilla": semilla,
        "dentro": dentro,
        "pi_estimado": estimacion,
        "error_absoluto": abs(estimacion - math.pi),
    }


def puntos_muestra(n, semilla):
    """Muestra pequeña para dibujar, fuera de la medición de tiempos."""
    generador = Generador(semilla)
    return [(2 * generador.siguiente() - 1, 2 * generador.siguiente() - 1)
            for _ in range(n)]
