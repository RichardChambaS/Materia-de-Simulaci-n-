import argparse

from controlador.simulacion_controlador import RESULTADOS, comparar, ejecutar
from modelo.montecarlo import puntos_muestra
from vista.consola import mostrar, mostrar_comparacion
from vista.graficas import guardar


def main():
    parser = argparse.ArgumentParser(description="Estimación de pi mediante dardos Monte Carlo")
    parser.add_argument("--semilla", type=int, default=12345)
    args = parser.parse_args()
    if not 1 <= args.semilla < 2147483647:
        parser.error("La semilla debe estar entre 1 y 2147483646.")
    resultados = ejecutar(args.semilla)
    mostrar(resultados)
    try:
        comparacion = comparar(resultados)
    except ValueError as error:
        parser.exit(1, f"Error: {error}\n")
    if comparacion:
        mostrar_comparacion(comparacion)
    else:
        print("\nEjecuta Java y luego Python para obtener la comparación.")
    guardar(puntos_muestra(1000, args.semilla), resultados, comparacion, RESULTADOS / "graficas")
    print(f"\nResultados y gráficas guardados en: {RESULTADOS}")


if __name__ == "__main__":
    main()
