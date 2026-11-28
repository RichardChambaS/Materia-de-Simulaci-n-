"""Ejecuta los casos de la guía y conserva datos verificables."""

import csv
import json
from pathlib import Path

import numpy as np

from models.aceptacion_rechazo import simular
from models.distribuciones import DISTRIBUCIONES
from views.consola import mostrar_resultados
from views.graficas import generar_graficas


def ejecutar(tamanos: list[int], semilla: int, salida: Path, mostrar: bool) -> None:
    tablas = salida / "tablas"
    tablas.mkdir(parents=True, exist_ok=True)
    # Flujos separados para cada caso y tamaño; no dependen del orden de ejecución.
    resultados = [
        simular(d, n, np.random.default_rng(np.random.SeedSequence([semilla, i, n])))
        for i, d in enumerate(DISTRIBUCIONES) for n in tamanos
    ]
    filas = [r.resumen() for r in resultados]
    with (tablas / "resumen.csv").open("w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        escritor.writeheader()
        escritor.writerows(filas)
    for r in resultados:
        archivo = tablas / f"candidatos_{r.distribucion.clave}_n{len(r.x)}.csv"
        with archivo.open("w", newline="", encoding="utf-8-sig") as f:
            escritor = csv.writer(f)
            escritor.writerow(["X", "U", "probabilidad_aceptacion", "aceptado"])
            escritor.writerows(zip(r.x, r.u, r.distribucion.probabilidad_aceptacion(r.x),
                                  r.mascara.astype(int)))
    configuracion = {"semilla": semilla, "candidatos": tamanos,
                     "numpy": np.__version__, "propuesta": "Uniforme(0, 1)",
                     "varianza_muestral_ddof": 1}
    (salida / "configuracion.json").write_text(
        json.dumps(configuracion, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    generar_graficas(resultados, salida / "graficas", mostrar)
    mostrar_resultados(filas)
    escribir_interpretacion(filas, salida)
    print(f"\nResultados guardados en: {salida.resolve()}")


def escribir_interpretacion(filas: list[dict], salida: Path) -> None:
    texto = ["# Resultados de la simulación\n",
             "N cuenta candidatos, no muestras aceptadas. La diferencia tiene signo y se expresa en puntos porcentuales.\n",
             "| Caso | N | Aceptados | Rechazados | E experimental (%) | E teórica (%) | Diferencia (pp) |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for f in filas:
        texto.append(f"| {f['distribucion']} | {f['candidatos']} | {f['aceptados']} | "
                     f"{f['rechazados']} | {f['eficiencia_experimental_pct']:.2f} | "
                     f"{f['eficiencia_teorica_pct']:.2f} | {f['diferencia_pp']:+.2f} |")
    texto.extend(["\n## Media y varianza\n",
                  "La varianza muestral usa divisor n_aceptados - 1. NA significa que no hay suficientes aceptados.\n",
                  "| Caso | N | Media muestral | Media teórica | Varianza muestral | Varianza teórica |",
                  "|---|---:|---:|---:|---:|---:|"])
    def numero(valor):
        return "NA" if valor is None else f"{valor:.6f}"
    for f in filas:
        texto.append(f"| {f['distribucion']} | {f['candidatos']} | "
                     f"{numero(f['media_muestral'])} | {f['media_teorica']:.6f} | "
                     f"{numero(f['varianza_muestral'])} | {f['varianza_teorica']:.6f} |")
    texto.extend(["\n## Interpretación\n"])
    for clave in dict.fromkeys(f["distribucion"] for f in filas):
        grupo = [f for f in filas if f["distribucion"] == clave]
        mayor = max(grupo, key=lambda f: f["candidatos"])
        texto.append(f"- Para el caso {clave}, con N={mayor['candidatos']}, se aceptaron "
                     f"{mayor['aceptados']} candidatos: eficiencia {mayor['eficiencia_experimental_pct']:.2f} %, "
                     f"frente al {mayor['eficiencia_teorica_pct']:.2f} % teórico "
                     f"(diferencia {mayor['diferencia_pp']:+.2f} pp).")
    texto.extend([
        "- Con propuesta uniforme, M=2 implica aceptar en promedio la mitad de los intentos; M=3 implica aceptar aproximadamente un tercio. El caso cuadrático requiere más intentos por muestra aceptada en promedio.",
        "- Aumentar N reduce la variabilidad típica de las estimaciones, pero no garantiza que cada ejecución se acerque más al valor teórico que la anterior.",
        "- El histograma normalizado debe aproximarse a la curva objetivo. Las diferencias entre barras y curva son fluctuaciones de una muestra finita; esta comparación visual no constituye por sí sola una prueba estadística formal.",
        "- Ambos casos mantienen la misma propuesta. La comparación muestra el efecto de cambiar la distribución objetivo y M; no es un experimento con propuestas distintas para una misma distribución objetivo.",
    ])
    (salida / "interpretacion.md").write_text("\n".join(texto) + "\n", encoding="utf-8")
