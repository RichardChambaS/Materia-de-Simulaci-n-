"""Gráficas exportables; el modo sin ventana funciona en servidores Linux."""

from pathlib import Path

import matplotlib
import numpy as np

from models.aceptacion_rechazo import Resultado


def generar_graficas(resultados: list[Resultado], carpeta: Path, mostrar: bool) -> None:
    if not mostrar:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "figure.dpi": 120})
    carpeta.mkdir(parents=True, exist_ok=True)
    eje_x = np.linspace(0, 1, 400)
    for r in resultados:
        d, n = r.distribucion, len(r.x)
        fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), constrained_layout=True)
        ax = axes[0]
        if r.mascara.any():
            ax.hist(r.muestras, bins=np.linspace(0, 1, 31), density=True,
                    color="#3b82b6", alpha=0.65, label="Muestras aceptadas")
        ax.plot(eje_x, d.densidad(eje_x), color="#b44423", lw=2.4,
                label="Densidad teórica")
        ax.set(xlabel="x", ylabel="Densidad", title="Histograma y distribución objetivo", xlim=(0, 1))
        ax.legend()

        ax = axes[1]
        for mascara, color, etiqueta in (
            (~r.mascara, "#dc7044", "Rechazados"),
            (r.mascara, "#208574", "Aceptados"),
        ):
            ax.scatter(r.x[mascara], r.u[mascara], s=5, alpha=0.3,
                       color=color, label=f"{etiqueta}: {int(mascara.sum()):,}", rasterized=True)
        ax.plot(eje_x, d.probabilidad_aceptacion(eje_x), color="#202c40", lw=2,
                label="Frontera: f(x) / (M g(x))")
        ax.set(xlabel="Candidato X", ylabel="Uniforme U", xlim=(0, 1), ylim=(0, 1),
               title="Aceptar cuando U ≤ frontera")
        ax.legend(loc="upper left", fontsize=8)
        fig.suptitle(f"{d.nombre} · N = {n:,} · M = {d.m:g} · "
                     f"Aceptación = {r.resumen()['eficiencia_experimental_pct']:.2f} %")
        fig.savefig(carpeta / f"{d.clave}_n{n}.png", dpi=170)
        if not mostrar:
            plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
    for clave in dict.fromkeys(r.distribucion.clave for r in resultados):
        grupo = [r for r in resultados if r.distribucion.clave == clave]
        d = grupo[0].distribucion
        linea, = ax.plot([len(r.x) for r in grupo],
                         [r.resumen()["eficiencia_experimental_pct"] for r in grupo],
                         "o-", label=f"{d.nombre}: experimental")
        ax.axhline(d.eficiencia_teorica, color=linea.get_color(), linestyle="--",
                   label=f"{d.nombre}: teórica ({d.eficiencia_teorica:.2f} %)")
    ax.set(xlabel="Número de candidatos N", ylabel="Eficiencia de aceptación (%)",
           title="Eficiencia experimental frente a la teórica")
    ax.grid(alpha=0.2)
    ax.legend()
    fig.savefig(carpeta / "comparacion_eficiencias.png", dpi=170)
    if mostrar:
        plt.show()
    plt.close("all")
