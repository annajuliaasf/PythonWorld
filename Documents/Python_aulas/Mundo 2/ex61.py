num = int(input("Digite um número inteiro pelo teclado: "))

i = 0
soma = 0 
while num != 999: 
    i = i + 1
    soma = soma + num 
    num = int(input("Digite outro valor: "))
    
print("A soma entre eles é {}".format(soma))
print("{} foram digitados".format(i))
print("fim")
