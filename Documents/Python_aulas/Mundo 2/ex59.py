termo1 = int(input("digite o termo 1 da PA: "))
razao = int(input("digite a razao: "))

pa = 1
while pa <= 10:
    termo1 = termo1 + razao
    pa += 1
    print("Os valores da PA são: {}".format(termo1))


maistermos = int(input("Quantos termos você quer mostrar a mais? "))
cont = 1
while cont <= maistermos:
    termo1 = termo1 + razao
    cont += 1
    print("Os termos a mais são: {}".format(termo1)) 
    






