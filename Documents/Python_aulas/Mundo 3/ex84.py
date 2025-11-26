pessoas = list()
dados = list()
while True: 
    nome = str(input("Digite o nome: "))
    peso = float(input("Digite seu peso: "))
    
    pessoas.append(nome)
    pessoas.append(peso)
    dados.append(pessoas[:])
    pessoas.clear()
    
    parada = str(input("Voce deseja parar? [S/N] "))
    if parada in "Ss":
        print(dados)
        break 
    else: 
        print("Continue.")

print(f"Foram cadastradas {len(dados)} pessoas.") 
print(f"A pessoa mais pessada foi {max(dados)}")
print(f"A pessoa mais leve foi {min(dados)}")    
    