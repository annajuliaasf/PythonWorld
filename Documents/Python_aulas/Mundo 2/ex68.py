valor = 0
total = 0
menor = 0
maisbarato = ""
cont = 0
while True: 
    preco = float(input("Digite o preço do produto: "))
    nome = str(input("Digite o nome do produto: "))
    cont += 1 
    
    if preco > 1000:
        valor += 1
    
    total = total + preco
    
    if cont == 1:
        menor = preco
        maisbarato = nome
    else:
        if preco < menor:
            menor = preco
            maisbarato = nome
    
    continuar = str(input("Você irá continuar? [S/N] "))
    if continuar in "Ss":
        print("Continuando...")
    else:
        print("Parando...")
        break 

print(f"{valor} custam mais de R$1000")
print(f"O valor total é {total}")
print(f"O produto mais barato se chama {maisbarato}")