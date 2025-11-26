def fatorial(n):
    cont = 1
    for v in range(1, n+1):
        cont *= v
    return cont 

n = int(input("Digite um valor: "))
fat = fatorial(n)
print(f"o fatorial de {n} é {fat}")