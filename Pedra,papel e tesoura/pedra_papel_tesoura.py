import random
opcoes = ["pedra","papel","tesoura"]
escolha_ia = random.choice(opcoes)
ganhou = "Voce ganhou"
escolha_usuario = ""
print(escolha_ia)
menu = """
1 - pedra
2 - papel
3 - tesoura
"""

match input(f"{menu}\nEscreva sua opcao: "):
    case "1":
        escolha_usuario = opcoes[0]
        print(escolha_usuario)
    case "2":
        escolha_usuario = opcoes[1]
        print(escolha_usuario)
    case "3":
        escolha_usuario = opcoes[2]
        print(escolha_usuario)
    case _:
        print("Escolha uma opcao de 1 a 3 (pedra, papel, tesoura)")

if escolha_ia == escolha_usuario:
        print("Empate!")
        print(f"Escolha do sistema:{escolha_ia}\nEscolha do usuario:{escolha_usuario}")
elif (escolha_ia == "pedra" and escolha_usuario == "tesoura") or \
        (escolha_ia == "papel" and escolha_usuario == "pedra") or \
        (escolha_ia == "tesoura" and escolha_usuario == "papel"):
        print("O sistema ganhou!")
        print(f"Escolha do sistema:{escolha_ia}\nEscolha do usuario:{escolha_usuario}")


elif (escolha_ia == "papel" and escolha_usuario == "tesoura") or \
        (escolha_ia == "tesoura" and escolha_usuario == "pedra") or \
        (escolha_ia == "pedra" and escolha_usuario == "papel"):
        print("Você ganhou!")
        print(f"Escolha do sistema:{escolha_ia}\nEscolha do usuario:{escolha_usuario}")
