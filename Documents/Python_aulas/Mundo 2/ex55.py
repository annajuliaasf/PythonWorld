import random 

computador = random.randint(0, 11)
adivinhacao = int(input("adivinhe o número: "))

palpites = 1 

while adivinhacao != computador:
    adivinhacao = int(input("adivinhe novamente: "))
    palpites = palpites + 1

print("Foram necessários {} palpites".format(palpites))
    