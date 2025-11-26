lista = []

cont = 0 
while True: 
    cadastro = int(input("Digite um valor: "))
    
    if cadastro in lista:
        print("Não pode adicionar números iguais!")
        break
    else:
        lista.append(cadastro)

    print(sorted(lista))
        
    