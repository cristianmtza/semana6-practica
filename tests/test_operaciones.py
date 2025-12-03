import unittest
from src.operaciones import sumar, restar, multiplicar, dividir, exponente

class TestOperaciones(unittest.TestCase):

    def test_sumar(self):
        self.assertEqual(sumar(2,3), 5)

    def test_restar(self):
        self.assertEqual(restar(10,4), 6)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(7,4), 28)

    def test_dividir(self):
        with self.assertRaises(ValueError):
            dividir(3,0)

    def test_exponente(self):
        self.assertEqual(exponente(2, 6), 64)



if __name__ == '__main__':
    unittest.main()