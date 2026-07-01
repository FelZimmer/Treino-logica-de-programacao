def contar_vogais(frase):
    vogais = ["a", "e","i", "o", "u"]
    contador = 0

    for i in vogais:
        for j in frase.lower():
            if i == j:
                contador+=1
    return contador

frase = str(input("Digite um texto: "))

print(f"O texto contém {contar_vogais(frase)} vogais.")
