import uteis

num = int(input("digite um valor: "))
x = int(input("digite o valor que voce quer aumentar: "))

print(f"o dobro é {uteis.dobro(num)}")
print(f"o aumento é {uteis.aumentar(num, x)}")
print(f"a diminuição é {uteis.diminuir(num, x)}")
print(f"a metade é {uteis.metade(num)}")