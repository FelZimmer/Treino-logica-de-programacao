import random

numero_aleatorio = random.choice(range(1,101))
print(numero_aleatorio)
tentativas = 0


while True :
    try:
        chute = int(input("Digite seu chute : "))

        if chute not in range(1,101):
            print("Entrada inválida: Número fora do intervalo! Digite um número entre 1 e 100.")
            continue
        print(f"Você chutou o número: {chute}")
        tentativas+=1

        if chute == numero_aleatorio:
            print(f"Parabéns! Você acertou o número {numero_aleatorio}. ")
            print(f"Numero de tentativas: {tentativas}")
            break
        elif chute > numero_aleatorio:
            print(f"Muito alto! Tente novamente:{chute} ")
        elif chute < numero_aleatorio:
            print(f"Muito baixo! Tente novamente:{chute}")
        else:
            print("Tente novamente!")

    except ValueError as e:
        print(f"Entrada inválida: {e}")


