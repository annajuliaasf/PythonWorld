num = int(input("Digite um número inteiro: "))

termo1 = 1
termo2 = 1
print("{} -> {}".format(termo1,termo2), end=" ")

fibo = 3

while fibo <= num:
    termo3 = termo1 + termo2
    termo1 = termo2
    termo2 = termo3
    print("-> {} ".format(termo3), end=" ")
    fibo += 1
    
