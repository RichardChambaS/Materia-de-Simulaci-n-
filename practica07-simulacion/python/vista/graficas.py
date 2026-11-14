import os
import tempfile

os.environ.setdefault("MPLCONFIGDIR", os.path.join(tempfile.gettempdir(), "montecarlo-matplotlib"))
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def guardar(puntos, resultados, comparacion, carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(6, 6))
    for dentro, color, etiqueta in ((True, "#187c91", "Dentro"), (False, "#e68037", "Fuera")):
        grupo = [(x, y) for x, y in puntos if (x*x + y*y <= 1) == dentro]
        if grupo:
            x, y = zip(*grupo)
            ax.scatter(x, y, s=9, alpha=0.7, color=color, label=f"{etiqueta}: {len(grupo)}")
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="#263746", linewidth=1.5))
    ax.set(xlim=(-1, 1), ylim=(-1, 1), xlabel="x", ylabel="y",
           title=f"Dardos Monte Carlo · {len(puntos):,} puntos")
    ax.set_aspect("equal")
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(carpeta / "dardos.png", dpi=160)
    plt.close(fig)

    n = [r["n"] for r in resultados]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(n, [r["error_absoluto"] for r in resultados], "o-", label="Python", color="#187c91")
    if comparacion:
        ax.plot(n, [r["error_java"] for r in comparacion], "x--", label="Java (coincide)", color="#e68037")
    ax.set(xscale="log", xlabel="Número de dardos (escala logarítmica)",
           ylabel="Error absoluto", title="Precisión de la estimación de π")
    ax.grid(alpha=0.2)
    ax.legend()
    fig.tight_layout()
    fig.savefig(carpeta / "error.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(n, [r["tiempo_ms"] for r in resultados], "o-", label="Python", color="#187c91")
    if comparacion:
        ax.plot(n, [r["tiempo_java_ms"] for r in comparacion], "s-", label="Java", color="#e68037")
    ax.set(xscale="log", xlabel="Número de dardos (escala logarítmica)",
           ylabel="Tiempo de simulación (ms)", title="Tiempo de ejecución · una medición por tamaño")
    ax.grid(alpha=0.2)
    ax.legend()
    fig.tight_layout()
    fig.savefig(carpeta / "tiempos.png", dpi=160)
    plt.close(fig)
