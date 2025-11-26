soma = 0
cont = 0

for c in range(1, 7):
    num = int(input("Digite valores inteiros: ".format(c)))
    if num % 2 == 0:
        soma = soma + num
        cont = cont + 1
print("soma dos pares é {} e são {} números pares".format(soma, cont))
 