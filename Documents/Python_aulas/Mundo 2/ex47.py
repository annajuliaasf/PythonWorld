termo1 = int(input("Digite o primeiro termo de uma PA: "))
razao = int(input("Digite a razão da PA: "))
decimo = termo1 + (11 - 1) * razao

for pa in range(termo1, decimo, razao):
    print("Os dez primeiros termos são: {}".format(pa))