valor_conta = float(input("Digite o valor da conta: "))
valor_gorjeta = float(input("Digite a porcentagem (%) de gorjeta: "))
gorjeta = (valor_gorjeta/100) * valor_conta
valor_total = gorjeta + valor_conta
print(f"Valor da gorjeta: R${gorjeta:.2f}\nTotal a pagar: R${valor_total:.2f}")