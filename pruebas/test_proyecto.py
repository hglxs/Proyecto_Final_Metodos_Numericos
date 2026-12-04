import sys
import os
import math
import unittest
import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from metodos_numericos import (
    NewtonRaphson,
    MetodoSecante,
    lagrange,
    regresion_lineal,
    factorizacion_lu,
    euler_mejorado,
    validar_numero_positivo,
    validar_entero_positivo,
)

class TestProyectoFinal(unittest.TestCase):
    # 1. Caso normal con resultado conocido + comparación con biblioteca (SciPy)
    def test_euler_mejorado_vs_scipy(self):
        f = lambda t, y: y - t**2 + 1
        t_vals, y_vals, _ = euler_mejorado(f, 0.0, 0.5, 2.0, 10)
        sol_scipy = solve_ivp(f, [0.0, 2.0], [0.5], t_eval=[2.0], rtol=1e-10)
        y_ref = sol_scipy.y[0][-1]
        self.assertAlmostEqual(y_vals[-1], y_ref, delta=0.08)

    # 2. Problema Aplicado 1 (Circuito RC) vs solución analítica
    def test_circuito_rc_euler_mejorado(self):
        f = lambda t, v: (480.0 - v) / 1.0
        t_vals, v_vals, _ = euler_mejorado(f, 0.0, 0.0, 5.0, 25)
        v_exacto = 480.0 * (1.0 - math.exp(-5.0))
        self.assertAlmostEqual(v_vals[-1], v_exacto, delta=0.2)

    # 3. Problema Aplicado 2 (Armadura estática) vs NumPy
    def test_factorizacion_lu_vs_numpy(self):
        c = math.cos(math.radians(45))
        A = [[-c, c, 0.0], [-c, -c, 0.0], [0.0, c, 1.0]]
        b = [-2.0, 10.0, 0.0]
        x_propio, _, _ = factorizacion_lu(A, b)
        x_numpy = np.linalg.solve(np.array(A), np.array(b))
        np.testing.assert_allclose(x_propio, x_numpy, rtol=1e-6)

    # 4. Validación de tolerancia incorrecta y valores fuera de dominio
    def test_validaciones_dominio_y_tolerancia(self):
        with self.assertRaises(ValueError):
            validar_numero_positivo(-1e-6)
        with self.assertRaises(ValueError):
            validar_entero_positivo(0)
        with self.assertRaises(ValueError):
            euler_mejorado(lambda t, y: y, 5.0, 1.0, 2.0, 10)  # tf < t0

    # 5. Máximo de iteraciones sin convergencia
    def test_no_convergencia_newton(self):
        # f(x) = x^2 + 1 no tiene raíces reales
        f = lambda x: x**2 + 1
        df = lambda x: 2 * x
        res = NewtonRaphson(f, df, 1e-8, 5).resolver(1.0)
        self.assertFalse(res.convergio)

    # 6. Datos repetidos o listas incompatibles
    def test_listas_incompatibles_y_repetidas(self):
        with self.assertRaises(Exception):
            lagrange([1, 2, 3], [4, 5], 2.0)  # Longitudes distintas
        with self.assertRaises(Exception):
            lagrange([2, 2, 3], [4, 5, 6], 2.5)  # X repetidos
        with self.assertRaises(ValueError):
            factorizacion_lu([[1, 2], [3, 4]], [1, 2, 3])  # Dimensión incompatible


if __name__ == "__main__":
    unittest.main(verbosity=2)