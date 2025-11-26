maior = 0
menor = 0
for p in range(1, 6):
    peso = int(input("digite seu peso: "))
    if p == 1:
        maior = peso
        menor = peso
    else: 
        if peso > maior:
            maior = peso
        elif peso < menor:
            menor = peso
        
print("o menor peso é {} e o maior peso é {}".format(menor,maior))