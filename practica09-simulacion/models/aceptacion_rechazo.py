"""Método de Von Neumann con un número fijo de candidatos."""

from dataclasses import dataclass

import numpy as np

from models.distribuciones import Distribucion


@dataclass
class Resultado:
    distribucion: Distribucion
    x: np.ndarray
    u: np.ndarray
    mascara: np.ndarray

    @property
    def muestras(self) -> np.ndarray:
        return self.x[self.mascara]

    def resumen(self) -> dict:
        n = len(self.x)
        aceptados = int(self.mascara.sum())
        eficiencia = 100.0 * aceptados / n
        d = self.distribucion
        return {
            "distribucion": d.clave,
            "candidatos": n,
            "aceptados": aceptados,
            "rechazados": n - aceptados,
            "eficiencia_experimental_pct": eficiencia,
            "eficiencia_teorica_pct": d.eficiencia_teorica,
            "diferencia_pp": eficiencia - d.eficiencia_teorica,
            "media_muestral": float(self.muestras.mean()) if aceptados else None,
            "media_teorica": d.media_teorica,
            "varianza_muestral": float(self.muestras.var(ddof=1)) if aceptados > 1 else None,
            "varianza_teorica": d.varianza_teorica,
        }


def simular(distribucion: Distribucion, n: int, rng: np.random.Generator) -> Resultado:
    if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n <= 0:
        raise ValueError("El número de candidatos debe ser un entero positivo.")
    # Cada fila contiene un par independiente (X, U), ambos uniformes en [0,1).
    pares = rng.random((n, 2))
    x, u = pares[:, 0], pares[:, 1]
    mascara = u <= distribucion.probabilidad_aceptacion(x)
    return Resultado(distribucion, x, u, mascara)
