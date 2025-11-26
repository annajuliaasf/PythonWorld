cont = 0
while True: 
    saque = int(input("Digite o valor que será sacado: "))
    cont +=1 
    
    print("Estão disponíveis cédulas de R$50, R$20, R$10 e R$1")
    
    total = saque 
    
    cedula50 = total // 50 #nota50 = saque // 50
    total = total % 50     #pega resto de 50
    
    cedula20 = total // 20 # pega resto de 50 e divide por 20
    total = total % 20     # resto de 20
    
    cedula10 = total // 10
    total = total % 10 
    
    cedula1 = total // 1
    total = total % 1
    
    print(f"Consigo por {cedula50} notas de 50")
    print(f"Consigo por {cedula20} notas de 20")
    print(f"Consigo por {cedula10} notas de 10")
    print(f"Consigo por {cedula1} notas de 1")
    
    continuar = str(input("Você deseja continuar? [S/N] "))
    if continuar in "Ss":
        print("Continue o processo.")
    else: 
        print("Pare o processo.")
        break 
        
    
    
    