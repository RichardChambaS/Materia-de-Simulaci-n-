class Generador:
    """Park-Miller: misma secuencia en Python y Java, sin librerías externas."""

    MODULO = 2147483647
    MULTIPLICADOR = 16807

    def __init__(self, semilla):
        if not 1 <= semilla < self.MODULO:
            raise ValueError("La semilla debe estar entre 1 y 2147483646.")
        self.estado = semilla

    def siguiente(self):
        self.estado = (self.MULTIPLICADOR * self.estado) % self.MODULO
        return self.estado / self.MODULO
