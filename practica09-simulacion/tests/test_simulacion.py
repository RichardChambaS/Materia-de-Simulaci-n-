"""Pruebas del criterio y de las propiedades estadísticas del muestreador."""

import unittest

import numpy as np

from models.aceptacion_rechazo import simular
from models.distribuciones import DISTRIBUCIONES


class TestSimulacion(unittest.TestCase):
    def test_criterio_y_conteos(self):
        for d in DISTRIBUCIONES:
            with self.subTest(caso=d.clave):
                r = simular(d, 1000, np.random.default_rng(21))
                np.testing.assert_array_equal(r.mascara, r.u <= r.x**d.potencia)
                f = r.resumen()
                self.assertEqual(f["aceptados"] + f["rechazados"], 1000)
                self.assertTrue(np.all((r.muestras >= 0) & (r.muestras <= 1)))

    def test_reproducibilidad(self):
        a = simular(DISTRIBUCIONES[0], 1000, np.random.default_rng(42))
        b = simular(DISTRIBUCIONES[0], 1000, np.random.default_rng(42))
        np.testing.assert_array_equal(a.x, b.x)
        np.testing.assert_array_equal(a.mascara, b.mascara)

    def test_candidatos_invalidos(self):
        for n in (0, -1, 1.5, True):
            with self.subTest(n=n), self.assertRaises(ValueError):
                simular(DISTRIBUCIONES[0], n, np.random.default_rng(1))

    def test_momentos_teoricos(self):
        self.assertAlmostEqual(DISTRIBUCIONES[0].media_teorica, 2 / 3)
        self.assertAlmostEqual(DISTRIBUCIONES[0].varianza_teorica, 1 / 18)
        self.assertAlmostEqual(DISTRIBUCIONES[1].media_teorica, 3 / 4)
        self.assertAlmostEqual(DISTRIBUCIONES[1].varianza_teorica, 3 / 80)

    def test_distribucion_empirica(self):
        for d in DISTRIBUCIONES:
            with self.subTest(caso=d.clave):
                r = simular(d, 200000, np.random.default_rng(709))
                p = 1 / d.m
                # Seis errores estándar: tolerancia estadística, no igualdad exacta.
                self.assertLess(abs(r.mascara.mean() - p), 6 * np.sqrt(p * (1 - p) / len(r.x)))
                self.assertLess(abs(r.muestras.mean() - d.media_teorica),
                                6 * np.sqrt(d.varianza_teorica / len(r.muestras)))
                # F(x) = x**(potencia+1): comprueba forma, además de la media.
                for x in (0.25, 0.5, 0.75):
                    self.assertLess(abs(np.mean(r.muestras <= x) - x**(d.potencia + 1)), 0.01)


if __name__ == "__main__":
    unittest.main()
