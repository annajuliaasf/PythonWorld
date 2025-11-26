import random

aposta = []

jogos = int(input("Quantos jogos serão jogados? "))

for v in range(jogos): 
    valores = random.sample(range(1, 61), 6)
    aposta.append(valores)
    
print(aposta)