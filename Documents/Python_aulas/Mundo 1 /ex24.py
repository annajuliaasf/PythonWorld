import random 

num = random.randint(0, 5)

escolha = int(input("escolha um número de 0 a 5: "))
if escolha == num:
    print("Venceu")
else:
    print("Perdeu")
    
print("O número correto é: {}".format(num))
