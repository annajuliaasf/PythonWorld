lista1 = []
lista2 = []
lista3 = []

cont = 0
while True: 
    num = int(input("Digite um número: "))
    lista1.append(num)
          
    if num % 2 == 0:
        lista2.append(num)
    elif num % 2 != 0:
        lista3.append(num)
    
    parar = str(input("Você quer parar? [S/N] "))
    if parar in "Ss":
        break
    else:
        print("Continua...")

print("Lista inteira", lista1)
print("Lista par", lista2)
print("Lista ímpar", lista3)        