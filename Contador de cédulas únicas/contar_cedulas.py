
cedulas = [100,50,20,10,5,2]
valor_sacar = int(input("Digite o valor do saque: "))
if valor_sacar <= 0:
    print("Erro: O valor deve ser positivo.")
elif valor_sacar % 2 != 0:
    print("Erro: O valor deve ser múltiplo de 2.")

def calcular_cedulas (valor,lista_cedulas):

    for i in lista_cedulas:
        quantidade = valor // i
        if quantidade > 0:
            print(f"{quantidade} de R${i}")
            valor = valor % i


print(calcular_cedulas(valor_sacar,cedulas))