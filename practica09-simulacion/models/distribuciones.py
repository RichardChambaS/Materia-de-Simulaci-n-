"""Densidades normalizadas sobre [0, 1] indicadas en la guía."""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Distribucion:
    clave: str
    nombre: str
    potencia: int

    @property
    def m(self) -> float:
        return float(self.potencia + 1)

    def densidad(self, x: np.ndarray) -> np.ndarray:
        return np.where((x >= 0) & (x <= 1), self.m * x**self.potencia, 0.0)

    def probabilidad_aceptacion(self, x: np.ndarray) -> np.ndarray:
        # g(x) = 1 y M = potencia + 1; f(x)/(M*g(x)) = x**potencia.
        return self.densidad(x) / self.m

    @property
    def eficiencia_teorica(self) -> float:
        return 100.0 / self.m

    @property
    def media_teorica(self) -> float:
        return (self.potencia + 1) / (self.potencia + 2)

    @property
    def varianza_teorica(self) -> float:
        return (self.potencia + 1) / (self.potencia + 3) - self.media_teorica**2


DISTRIBUCIONES = (
    Distribucion("lineal", "f(x) = 2x", 1),
    Distribucion("cuadratica", "f(x) = 3x²", 2),
)
