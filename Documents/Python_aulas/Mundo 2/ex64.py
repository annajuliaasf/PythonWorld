i = 0 
soma = 0 
while True:
    num = int(input("Digite um numero inteiro: "))
    if num == 999:
        break 
    soma = soma + num
    i += 1
    
print(f"A soma dos números é {soma}")
print(f"A quantidade de numeros digitados são {i}")