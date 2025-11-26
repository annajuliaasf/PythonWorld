import random

nome1 = str(input("coloque o nome1 "))
nome2 = str(input("coloque o nome2 "))
nome3 = str(input("coloque o nome3 "))
nome4 = str(input("coloque o nome4 "))

nomes = [nome1, nome2, nome3, nome4]

escolha = random.choice(nomes)
print("o escolhido foi: {}".format(escolha))