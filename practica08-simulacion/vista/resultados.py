from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def mostrar_resultados(uniformes, estadisticas_uniformes, muestras, comparaciones):
    media, varianza = estadisticas_uniformes
    print("PRÁCTICA 08: TRANSFORMADA INVERSA")
    print(f"\nCantidad de uniformes: {len(uniformes)}")
    print(f"Media uniforme: {media:.6f} | Teórica: {0.5:.6f}")
    print(f"Varianza uniforme: {varianza:.6f} | Teórica: {1 / 12:.6f}")
    print("\nTransformación: X = -ln(1 - U) / lambda")
    for tasa, datos in muestras.items():
        print(f"\nLambda = {tasa} | Cantidad de exponenciales: {len(datos)}")
        print("Primeros 10 valores:")
        print("  ".join(f"{valor:.6f}" for valor in datos[:10]))

    print("\nCOMPARACIÓN DE ESTADÍSTICAS")
    print(
        f"{'Lambda':>7} {'Media teór.':>12} {'Media exp.':>12} {'Error %':>10}"
        f" {'Var. teór.':>12} {'Var. exp.':>12} {'Error %':>10}"
    )
    for resultado in comparaciones:
        print(
            f"{resultado['tasa']:>7.1f}"
            f" {resultado['media_teorica']:>12.6f}"
            f" {resultado['media']:>12.6f}"
            f" {resultado['error_media']:>10.4f}"
            f" {resultado['varianza_teorica']:>12.6f}"
            f" {resultado['varianza']:>12.6f}"
            f" {resultado['error_varianza']:>10.4f}"
        )


def graficar_distribuciones(uniformes, muestras, carpeta_salida):
    carpeta_salida = Path(carpeta_salida)
    carpeta_salida.mkdir(parents=True, exist_ok=True)

    figura, eje = plt.subplots(figsize=(8, 5))
    eje.hist(uniformes, bins=30, density=True, alpha=0.65,
             edgecolor="white", label="Muestra uniforme")
    eje.plot([0, 1], [1, 1], color="crimson", label="Densidad teórica")
    eje.set(title="Distribución uniforme U(0, 1)", xlabel="U", ylabel="Densidad")
    eje.legend()
    figura.tight_layout()
    figura.savefig(carpeta_salida / "uniformes.png", dpi=150)

    tasa = next(iter(muestras))
    datos = muestras[tasa]
    figura, eje = plt.subplots(figsize=(8, 5))
    x = np.linspace(0, datos.max(), 500)
    eje.hist(datos, bins=50, density=True, alpha=0.65,
             edgecolor="white", label="Muestra exponencial")
    eje.plot(x, tasa * np.exp(-tasa * x), color="crimson",
             label="Densidad teórica")
    eje.set(title=f"Transformada inversa: exponencial (λ = {tasa})",
            xlabel="X", ylabel="Densidad")
    eje.legend()
    figura.tight_layout()
    figura.savefig(carpeta_salida / "exponencial.png", dpi=150)

    figura, ejes = plt.subplots(1, len(muestras), figsize=(14, 4),
                               sharex=True, sharey=True, squeeze=False)
    limite = max(datos.max() for datos in muestras.values())
    intervalos = np.linspace(0, limite, 61)
    x = np.linspace(0, limite, 500)
    for eje, (tasa, datos) in zip(ejes[0], muestras.items()):
        eje.hist(datos, bins=intervalos, density=True, alpha=0.65,
                 edgecolor="white", label="Muestra")
        eje.plot(x, tasa * np.exp(-tasa * x), color="crimson", label="Teórica")
        eje.set(title=f"λ = {tasa}", xlabel="X")
        eje.legend()
    ejes[0, 0].set_ylabel("Densidad")
    figura.suptitle("Comparación de distribuciones exponenciales")
    figura.tight_layout()
    figura.savefig(carpeta_salida / "comparacion_lambda.png", dpi=150)

    print(f"\nGráficas guardadas en: {carpeta_salida.resolve()}")
    plt.show()
    plt.close("all")
