import unittest
from src.funciones import maxima_nota

class TestFunciones(unittest.TestCase):

    def test_maxima_nota_normal(self):
        notas = [3.0, 4.5, 2.8, 5.0]
        self.assertEqual(maxima_nota(notas), 5.0)

    def test_maxima_nota_vacio(self):
        notas = []
        self.assertEqual(maxima_nota(notas), None)

    def test_maxima_nota_rango(self):
        notas = [0.0, 2.5, 3.5, 4.0]
        self.assertEqual(maxima_nota(notas), 4.0)

if __name__ == "__main__":
    unittest.main()