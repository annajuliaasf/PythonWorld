def aumentar(n, x, y=False):
    aumento = n + (n * x / 100)
    return aumento if y is False else moeda(aumento)

def diminuir(n, x, y=False):
    menor = n - (n * x / 100)
    return menor if y is False else moeda(menor)

def dobro(n, y=False):
    vezes2 = n * 2
    return vezes2 if y is False else moeda(vezes2)

def metade(n, y=False):
    met = n / 2
    return met if y is False else moeda(met)

def moeda(n):
    return (f"R${n}")

def resumo(n, x):
    print('-'*10)
    print('RESUMO DO VALOR')
    print(f"o dobro é {dobro(n, True)}")
    print(f"o aumento é {aumentar(n, x, True)}")
    print(f"a diminuição é {diminuir(n, x, True)}")
    print(f"a metade é {metade(n, True)}")
    print('-'*10)
    