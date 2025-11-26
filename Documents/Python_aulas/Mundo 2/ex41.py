import random

print ("""Escolha uma opção:
       [1]-pedra
       [2]-papel
       [3]-tesoura""")

jogador = int(input("Qual a sua jogada? "))

escolha = ["pedra", "papel", "tesoura"]
computador = random.choice(escolha)

print("O jogo do computador é: {}".format(computador))

if (jogador == 1) and (computador == "pedra"):
    print("Empate!")
elif (jogador == 1) and (computador == "papel"):
    print("O computador venceu!")
elif (jogador == 1) and (computador == "tesoura"):
    print("O jogador venceu!")
elif (jogador == 2) and (computador == "papel"):
    print("Empate!")
elif (jogador == 2) and (computador == "pedra"):
    print("O jogador venceu!")
elif (jogador == 2) and (computador == "tesoura"):
    print("O computador venceu!") 
elif (jogador == 3) and (computador == "tesoura"):
    print("Empate!")
elif (jogador == 3) and (computador == "pedra"):
    print("O computador venceu!")
elif (jogador == 3) and (computador == "papel"):
    print("O jogador venceu!")
else:
    print("JOGADA INVÁLIDA!")