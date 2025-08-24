from operacoes import executar_operacao_basica, executar_operacao_cientifica

# Funções de leitura interativa


def ler_float(mensagem):
    while True:
        entrada = input(mensagem)
        try:
            return float(entrada.replace(",", "."))
        except ValueError:
            print("❌ Valor inválido! Tente novamente usando ponto ou vírgula.")


def ler_int(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("❌ Valor inválido! Digite apenas números inteiros.")

# Funções refatoradas para testes automatizados


def executar_modo_basico(operacao, numero1, numero2):
    if operacao == "1":
        return soma(numero1, numero2)
    elif operacao == "2":
        return subtracao(numero1, numero2)
    elif operacao == "3":
        return multiplicacao(numero1, numero2)
    elif operacao == "4":
        return divisao(numero1, numero2)
    else:
        raise ValueError("Operação básica inválida")


def executar_modo_cientifico(operacao, numero1, numero2=None):
    if operacao == "1":
        return potencia(numero1, numero2)
    elif operacao == "2":
        return raiz_quadrada(numero1)
    elif operacao == "3":
        return logaritmo(numero1)
    elif operacao == "4":
        return seno(numero1)
    elif operacao == "5":
        return cosseno(numero1)
    elif operacao == "6":
        return tangente(numero1)
    else:
        raise ValueError("Operação científica inválida")

# Interface interativa para o usuário


def executar_modo_basico():
    print("\n🔢 Modo Básico")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    operacao = input("Escolha a operação: ")
    numero1 = ler_float("Digite o primeiro número: ")
    numero2 = ler_float("Digite o segundo número: ")

    try:
        resultado = executar_operacao_basica(operacao, numero1, numero2)
        print(f"✅ Resultado: {resultado}")
    except Exception as erro:
        print(f"❌ Erro: {erro}")


def executar_modo_cientifico():
    print("\n🔬 Modo Científico")
    print("1 - Potência")
    print("2 - Raiz Quadrada")
    print("3 - Logaritmo (base 10)")
    print("4 - Seno (graus)")
    print("5 - Cosseno (graus)")
    print("6 - Tangente (graus)")

    operacao = input("Escolha a operação: ")

    try:
        if operacao == "1":
            base = ler_float("Digite a base: ")
            expoente = ler_float("Digite o expoente: ")
            resultado = executar_operacao_cientifica(operacao, base, expoente)
        else:
            numero = ler_float("Digite o número: ")
            resultado = executar_operacao_cientifica(operacao, numero)
        print(f"✅ Resultado: {resultado}")
    except Exception as erro:
        print(f"❌ Erro: {erro}")
