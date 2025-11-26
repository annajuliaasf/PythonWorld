armazem = []

cont = 0
while True: 
    num = int(input("Digite um número: "))
    armazem.append(num)
    
    parar = str(input("Você quer parar? [S/N] "))
    if parar in "Ss":
        break
    else:
        print("Continua...")
        
print("Foram digitados", len(armazem), "numeros")

if 5 in armazem:
    print("O numero 5 foi digitado e está na lista")
else: 
    print("Não tem 5 na lista") 