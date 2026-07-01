import re

texto = str(input("Digite um texto: "))
texto_analise = re.split(r',\s*|\s+', texto)
palavras_longas = []

for i in texto_analise:
      if len(i) >= 10:
          palavras_longas.append(i)
print(palavras_longas)
