import unittest
from calculadora.operacoes import (
    soma, subtracao, multiplicacao, divisao,
    potencia, raiz_quadrada, logaritmo,
    seno, cosseno, tangente
)


class TestOperacoesMatematicas(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 3), 5.0)
        self.assertAlmostEqual(soma(2.5, 3.1), 5.6)

    def test_subtracao(self):
        self.assertEqual(subtracao(10, 4), 6.0)

    def test_multiplicacao(self):
        self.assertEqual(multiplicacao(3, 7), 21.0)

    def test_divisao(self):
        self.assertEqual(divisao(10, 2), 5.0)
        with self.assertRaises(ValueError):
            divisao(5, 0)

    def test_potencia(self):
        self.assertEqual(potencia(2, 3), 8.0)

    def test_raiz_quadrada(self):
        self.assertEqual(raiz_quadrada(25), 5.0)
        with self.assertRaises(ValueError):
            raiz_quadrada(-9)

    def test_logaritmo(self):
        self.assertEqual(logaritmo(100), 2.0)
        with self.assertRaises(ValueError):
            logaritmo(0)

    def test_seno(self):
        self.assertAlmostEqual(seno(30), 0.5, places=2)

    def test_cosseno(self):
        self.assertAlmostEqual(cosseno(60), 0.5, places=2)

    def test_tangente(self):
        self.assertAlmostEqual(tangente(45), 1.0, places=2)
        with self.assertRaises(ValueError):
            tangente(90)


class TestEstresse(unittest.TestCase):
    def test_soma_massiva(self):
        for i in range(10000):
            self.assertEqual(soma(i, i), i + i)

    def test_precisao_extrema(self):
        self.assertAlmostEqual(multiplicacao(1e-10, 1e10), 1.0, places=4)
        self.assertAlmostEqual(divisao(1e100, 1e100), 1.0, places=4)

    def test_fuzz_inputs(self):
        entradas_invalidas = ["abc", None, [], {}, True]
        for entrada in entradas_invalidas:
            with self.assertRaises(TypeError):
                soma(entrada, 5)
            with self.assertRaises(TypeError):
                potencia(entrada, 2)

    def test_fluxo_simulado(self):
        resultado = soma(2, 3)
        resultado = multiplicacao(resultado, 10)
        resultado = raiz_quadrada(resultado)
        resultado = logaritmo(resultado)
        resultado = seno(resultado)
        self.assertTrue(isinstance(resultado, float))


if __name__ == '__main__':
    unittest.main()
