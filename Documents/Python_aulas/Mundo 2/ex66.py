import random 

print("------START------")

cont = 0
while True: 
    print("------Sua vez-------")
    jogador = str(input("Jogue: [PAR/ÍMPAR] "))
    numero = int(input("Digite um valor: "))
    print("-----Vez do computador -------")
    computador = random.choice(["Par", "Ímpar"])
    computadornum = random.randint(1, 10)
    print(f"O valor escolhido pelo PC é {computadornum}")
    
    valtotal =  numero + computadornum
    print(f"O valor total é {valtotal}")
    
    if valtotal % 2 == 0:
        resultado = "Par"
        print("O resultado é PAR")
    else: 
        resultado = "Impar"
        print("O resultado é IMPAR")
        
    if jogador == resultado:
        print("O jogador ganhou!")
        cont += 1
    else: 
        print("O jogador perdeu...")
        break

print(f"O jogador ganhou {cont} vezes.")