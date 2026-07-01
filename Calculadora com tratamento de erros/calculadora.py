



def somar(n1, n2):
    soma = n1 + n2
    return soma

def subtrair(n1,n2):
        subtracao = n1 - n2
        return subtracao

def dividir(n1,n2):
    if n2 == 0:
        raise ZeroDivisionError
    divisao = n1 / n2
    return divisao

def multiplicar(n1,n2) :
    multiplicar = n1 * n2
    return multiplicar

while True:
    try:
        primeiro_numero = float(input("Digite o primeiro número: "))
        segundo_numero = float(input("Digite o segundo número: "))
    except ValueError as e:
        print(f"{e}")

    operacao = input("Escolha a operação (+, -, *, /, p (parar)): ").strip()

    if operacao == "+":
        print(somar(primeiro_numero,segundo_numero))
        continue
    elif operacao == "-":
        print(subtrair(primeiro_numero,segundo_numero))
        continue
    elif operacao == "*":
        print(multiplicar(primeiro_numero,segundo_numero))
        continue
    elif operacao == "/":
        print(dividir(primeiro_numero,segundo_numero))
        continue
    elif operacao == "p":
        print("calculadora desligada!")
        break


