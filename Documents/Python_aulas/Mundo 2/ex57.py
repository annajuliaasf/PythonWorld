import math 

num = int(input("Leia um número: "))

c = num 
fatorial = 1
print("calculando {}!  = ".format(num), end = " ")
while c > 0:
    print('{}'.format(c), end = " ")
    print(" x " if c > 1 else "=", end=" ")
    fatorial = fatorial * c
    c -= 1
print("o fatorial do número {} é: {}".format(num, fatorial))
