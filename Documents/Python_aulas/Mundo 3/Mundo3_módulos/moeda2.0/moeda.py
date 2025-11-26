import utils

num = int(input("digite um valor: "))
x = int(input("digite o valor que voce quer acrescentar/diminuir: "))

print(f"o dobro é {utils.moeda(utils.dobro(num))}")
print(f"o aumento é {utils.moeda(utils.aumentar(num, x))}")
print(f"a diminuição é {utils.moeda(utils.diminuir(num, x))}")
print(f"a metade é {utils.moeda(utils.metade(num))}")