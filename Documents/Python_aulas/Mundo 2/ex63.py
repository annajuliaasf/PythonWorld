leitura = int(input("Quantos numeros quer que o prog. leia? "))

c = 1
soma = 0
maiorv = 0
menorv = 0 
while c <= leitura: 
    num = int(input("digite um numero: "))
    soma = soma + num
    media = soma / c
    
    if c == 1:
        maiorv = num
        menorv = num
    else:
        if num > maiorv:
            maiorv = num
        if num < menorv:
            menorv = num
    c += 1
    
print("A soma dos valores é: {}".format(soma))
print("A media dos valores é: {}".format(media))
print("O maior valor foi {}".format(maiorv))
print("O menor valor foi: {}".format(menorv))





