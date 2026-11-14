def mostrar(resultados):
    print("\nDardos Monte Carlo — Python")
    print(f"{'N':>10} {'Dentro':>10} {'Pi estimado':>14} {'Error absoluto':>16} {'Tiempo (ms)':>14}")
    for r in resultados:
        print(f"{r['n']:>10} {r['dentro']:>10} {r['pi_estimado']:>14.8f} "
              f"{r['error_absoluto']:>16.8f} {r['tiempo_ms']:>14.3f}")


def mostrar_comparacion(filas):
    print("\nComparación: conteos y estimaciones coinciden en ambos lenguajes.")
    print(f"{'N':>10} {'Pi Python':>12} {'Pi Java':>12} {'Error':>12} {'Python (ms)':>14} {'Java (ms)':>12}")
    for r in filas:
        print(f"{r['n']:>10} {r['pi_python']:>12.8f} {r['pi_java']:>12.8f} "
              f"{r['error_python']:>12.8f} {r['tiempo_python_ms']:>14.3f} {r['tiempo_java_ms']:>12.3f}")
