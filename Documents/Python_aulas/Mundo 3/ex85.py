lista = list()
pareimpar = list()

for c in range(0, 7):
    num = int(input("Digite 7 números: "))
    lista.append(num)
    
    if num % 2 == 0:
        pareimpar.append(f"{num} é par")
    elif num % 2 != 0:
        pareimpar.append(f"{num} é ímpar")
        
pareimpar.sort()   
print(pareimpar)