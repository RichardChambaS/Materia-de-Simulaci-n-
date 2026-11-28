"""Salida legible en terminal, sin mezclar cálculos con presentación."""


def mostrar_resultados(filas: list[dict]) -> None:
    print("\nPRÁCTICA 9 · Aceptación-rechazo de Von Neumann")
    print("La propuesta es uniforme en [0, 1] en ambos casos.\n")
    print(f"{'Caso':<12} {'N':>7} {'Aceptados':>10} {'Rechazados':>11} "
          f"{'Exp. %':>9} {'Teór. %':>9} {'Dif. pp':>9}")
    print("-" * 84)
    for f in filas:
        print(f"{f['distribucion']:<12} {f['candidatos']:>7d} {f['aceptados']:>10d} "
              f"{f['rechazados']:>11d} {f['eficiencia_experimental_pct']:>9.2f} "
              f"{f['eficiencia_teorica_pct']:>9.2f} {f['diferencia_pp']:>+9.2f}")
    print("\nDif. pp = eficiencia experimental - eficiencia teórica (puntos porcentuales).")
