matriz = []
linha1 = []
linha2 = []
linha3 = []
pares = terc = maior = 0

for i in range(0, 3): 
    num = int(input("Digite um número: "))
    linha1.append(num)
matriz.append(linha1)
    
for i in range(0, 3):
    num = int(input("Digite um número: "))
    if num > maior: 
        maior = num
    linha2.append(num)
matriz.append(linha2)
    
for i in range(0, 3):
    num = int(input("Digite um número: "))
    terc += num
    linha3.append(num)
matriz.append(linha3)

for format in matriz: 
    print(f"[{format[0]}][{format[1]}][{format[2]}]")
    for n in format:
        if n % 2 == 0: 
            pares += n

print(f"a soma dos pares sao {pares}")
print(f"a soma da terceira coluna {terc}")
print(f"o maior valor da segunda coluna é {maior}")