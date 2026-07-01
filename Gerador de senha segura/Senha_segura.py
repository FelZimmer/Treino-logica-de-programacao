import random
def gerador_de_senha():
    maiusculas = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U","V", "W", "X", "Y", "Z"]
    minusculas = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u","v", "w", "x", "y", "z"]
    numeros = ["0","1","2","3","4","5","6","7","8","9"]
    especiais = ["!", "@", "#", "$", "%", "&", "*"]
    todos_caracteres = maiusculas + minusculas + numeros + especiais
    senha = []

    maius = random.choice(maiusculas)
    minu = random.choice(minusculas)
    num = random.choice(numeros)
    espec = random.choice(especiais)

    senha.extend(random.choices(todos_caracteres, k=8))
    senha.append(maius)
    senha.append(minu)
    senha.append(num)
    senha.append(espec)
    random.shuffle(senha)
    return ''.join(senha)

print(gerador_de_senha())