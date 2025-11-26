contador = 0
contador1 = 0
for age in range(1, 8):
    idade = int(input("Coloque sua idade: "))
    
    if idade < 18:
        contador = contador + 1
        # print("Ainda não atingiu a maioridade.")
    else: 
        contador1 = contador1 + 1
        # print("Atingiu a maioridade")
print("Existem {} menores de idade e {} maiores de idade.".format(contador, contador1))