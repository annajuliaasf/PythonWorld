# A) Quantas pessoas foram cadastradas ok
# B) A média de idade ok 
# C) Uma lista com as mulheres ok
# D) Uma lista de pessoas com idade acima da média 

armazem = list()
mulheres = list()
acimamedia = list()

somaidades = 0

while True: 
    pessoas = dict()
    
    pessoas['nome'] = str(input("digite seu nome: "))
    pessoas['idade'] = int(input("digite sua idade: "))
    pessoas['sexo'] = str(input("digite seu sexo: [F/M] ")).upper()
    
    armazem.append(pessoas)
    
    quantidade = len(armazem)
    
    somaidades += pessoas['idade']
    
    if pessoas['sexo'] in "F": 
        mulheres.append(pessoas)
        
    continuar = str(input("Você quer continuar? [S/N] ")).upper()
    if continuar in "Ss":
        continue
    else:
        break

mediaidades = somaidades / quantidade
if pessoas['idade'] > mediaidades:
    acimamedia.append(pessoas)

print(armazem)
print(f"a quantidade de pessoas é: {quantidade}")
print(f" a media de idade é: {mediaidades}")
print(f"as mulheres são {mulheres}")
print(f"as pessoas com idade acima da média são {acimamedia}")

    
    