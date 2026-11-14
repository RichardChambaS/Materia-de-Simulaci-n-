import csv
from pathlib import Path
from time import perf_counter

from modelo.montecarlo import simular


TAMANOS = (1000, 10000, 100000, 1000000)
RESULTADOS = Path(__file__).resolve().parents[2] / "resultados"


def ejecutar(semilla):
    resultados = []
    # Calentamiento fuera del cronómetro, también presente en Java.
    for _ in range(5):
        simular(100000, semilla)
    for n in TAMANOS:
        inicio = perf_counter()
        fila = simular(n, semilla)
        fila["tiempo_ms"] = (perf_counter() - inicio) * 1000
        resultados.append(fila)
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    with (RESULTADOS / "python.csv").open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=resultados[0].keys())
        escritor.writeheader()
        escritor.writerows(resultados)
    return resultados


def comparar(python):
    ruta = RESULTADOS / "java.csv"
    if not ruta.exists():
        return None
    with ruta.open(newline="", encoding="utf-8") as archivo:
        java = list(csv.DictReader(archivo))
    if len(java) != len(python):
        raise ValueError("Resultados Java incompletos: vuelve a ejecutar Java.")
    comparacion = []
    for py, jv in zip(python, java):
        for campo in ("n", "semilla", "dentro"):
            if py[campo] != int(jv[campo]):
                raise ValueError("Los resultados no coinciden. Ejecuta ambos con la misma semilla.")
        for campo in ("pi_estimado", "error_absoluto"):
            if abs(py[campo] - float(jv[campo])) > 1e-14:
                raise ValueError("Las estimaciones de Python y Java no coinciden.")
        comparacion.append({
            "n": py["n"], "semilla": py["semilla"], "dentro": py["dentro"],
            "pi_python": py["pi_estimado"], "pi_java": float(jv["pi_estimado"]),
            "error_python": py["error_absoluto"], "error_java": float(jv["error_absoluto"]),
            "tiempo_python_ms": py["tiempo_ms"], "tiempo_java_ms": float(jv["tiempo_ms"]),
        })
    with (RESULTADOS / "comparacion.csv").open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=comparacion[0].keys())
        escritor.writeheader()
        escritor.writerows(comparacion)
    return comparacion
