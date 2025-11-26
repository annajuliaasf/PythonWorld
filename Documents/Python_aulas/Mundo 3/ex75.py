valores = (int(input("Digite um valor: ")), 
           int(input("Digite um valor: ")),
           int(input("Digite um valor: ")),
           int(input("Digite um valor: ")))
print(valores)

if 3 in valores:
    print(f"A posição em que foi digitada o 1 num 3: {valores.index(3)}")
else:
    print("Nao tem 3.")

for p in valores: 
    if p % 2 == 0:
        pares = p
        print(f"Pares: {p}")
    
if 9 in valores:
    print(f"O número 9 apareceu {valores.count(9)} vezes")
else:
    print("O número 9 não apareceu")