num1 = int(input("Leia o numero 1: "))
num2 = int(input("Leia o numero 2: "))
num3 = int(input("Leia o numero 3: "))

#maior
if (num1 > num2 and num1 > num3):
    print("O número 1 é o maior")
elif (num2 > num1 and num2 > num3):
    print("O número 2 é o maior")
else: 
    print("O número 3 é o maior")
    
#menor
if (num1 < num2 and num1 < num3):
    print("O número 1 é o menor")
elif (num2 < num1 and num2 < num3):
    print("O número 2 é o menor")
else: 
    print("O número 3 é o menor")

