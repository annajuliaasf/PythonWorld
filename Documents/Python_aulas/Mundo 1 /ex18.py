# frase = "curso em video python"
# print(frase.upper().count("o"))

nome = str(input("digite seu nome: ")).strip()

print("seu nome todo maiusculo é: {}".format(nome.upper()))
print("seu nome todo minusculo é: {}".format(nome.lower()))
print("seu nome tem {} letras.".format(len(nome) - nome.count(" ")))
print("seu primeiro nome tem {} letras: ".format(nome.find(" ")))