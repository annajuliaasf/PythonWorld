cont = 0
maioridade = 0
qtdhomem = 0
mulhermenos20 = 0

while True: 
    idade = int(input("Digite a idade: "))
    sexo = str(input("Digite o sexo: [F/M] "))
    
    if idade > 18:
        maioridade += 1
        
    if sexo in "Mm":
        qtdhomem += 1
    
    if sexo in "Ff" and idade < 20:
        mulhermenos20 += 1
        
    cont += 1
    
    continuar = str(input("Você quer continuar? [S/N] "))
    
    if continuar in "Ss":
        print("Continua.")
    else: 
        break 
    
print(f"Existem {maioridade} maiores de idade.")
print(f"Existem {qtdhomem} homens cadastrados.")
print(f"Existem {mulhermenos20} mulheres com menos de 20 anos.")