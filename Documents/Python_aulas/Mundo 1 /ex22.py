frase = str(input("digite uma frase: "))
print("Quantas vezes aparece a letra A? {}".format(frase.count("A")))
print("Em que posição aparece o 1 A? {}".format(frase.find("A")+1))
print("Em que posição aparece o último A? {}".format(frase.rfind("A")))
