def aumentar(n, x, y=False):
    aumento = n + x
    return aumento if y is False else moeda(aumento)

def diminuir(n, x, y=False):
    menor = n - x
    return menor if y is False else moeda(menor)

def dobro(n, y=False):
    vezes2 = n * 2
    return vezes2 if y is False else moeda(vezes2)

def metade(n, y=False):
    met = n / 2
    return met if y is False else moeda(met)

def moeda(n):
    return (f"R${n}")