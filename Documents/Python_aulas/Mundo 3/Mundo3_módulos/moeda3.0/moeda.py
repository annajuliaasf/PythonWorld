import utils

num = int(input("digite um valor: "))
x = int(input("digite o valor que voce quer acrescentar/diminuir: "))

print(f"o dobro é {utils.dobro(num, True)}")
print(f"o aumento é {utils.aumentar(num, x, True)}")
print(f"a diminuição é {utils.diminuir(num, x, True)}")
print(f"a metade é {utils.metade(num, True)}")