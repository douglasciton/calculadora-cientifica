import math


def validar_real(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def soma(a, b):
    if not validar_real(a) or not validar_real(b):
        raise TypeError("Entradas devem ser números reais")
    return round(a + b, 4)


def subtracao(a, b):
    if not validar_real(a) or not validar_real(b):
        raise TypeError("Entradas devem ser números reais")
    return round(a - b, 4)


def multiplicacao(a, b):
    if not validar_real(a) or not validar_real(b):
        raise TypeError("Entradas devem ser números reais")
    return round(a * b, 4)


def divisao(a, b):
    if not validar_real(a) or not validar_real(b):
        raise TypeError("Entradas devem ser números reais")
    if b == 0:
        raise ValueError("Divisão por zero não permitida.")
    return round(a / b, 4)


def potencia(base, expoente):
    if not validar_real(base) or not validar_real(expoente):
        raise TypeError("Base e expoente devem ser números reais")
    return round(math.pow(base, expoente), 4)


def raiz_quadrada(numero):
    if not validar_real(numero):
        raise TypeError("Entrada deve ser numérica")
    if numero < 0:
        raise ValueError("Não é possível calcular raiz de número negativo.")
    return round(math.sqrt(numero), 4)


def logaritmo(numero, base=10):
    if not validar_real(numero) or not validar_real(base):
        raise TypeError("Entrada e base devem ser numéricas")
    if numero <= 0:
        raise ValueError(
            "Logaritmo indefinido para números menores ou iguais a zero.")
    return round(math.log(numero, base), 4)


def seno(angulo_em_graus):
    if not validar_real(angulo_em_graus):
        raise TypeError("Entrada deve ser numérica")
    return round(math.sin(math.radians(angulo_em_graus)), 4)


def cosseno(angulo_em_graus):
    if not validar_real(angulo_em_graus):
        raise TypeError("Entrada deve ser numérica")
    return round(math.cos(math.radians(angulo_em_graus)), 4)


def tangente(angulo_em_graus):
    if not validar_real(angulo_em_graus):
        raise TypeError("Entrada deve ser numérica")
    if math.isclose(angulo_em_graus % 180, 90, abs_tol=1e-9):
        raise ValueError("Tangente indefinida para ângulos de 90°, 270°, etc.")
    return round(math.tan(math.radians(angulo_em_graus)), 4)
