lado1 = int(input("lado 1: "))
lado2 = int(input("lado 2: "))
lado3 = int(input("lado 3: "))

if (lado1 < (lado2 + lado3) and lado2 < (lado1 + lado3) and lado3 < (lado1 + lado2)):
    print("Pode se formar um triângulo!")
else:
    print("Não pode se formar um triângulo...")
    
#tipo de triangulo 
if lado1 == lado2 and lado2 == lado3:
    print("Equilátero")
elif lado1 == lado2 and lado2 != lado3:
    print("Isósceles")
else:
    print("Escaleno")