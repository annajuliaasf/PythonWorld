import random
maior = 0
menor = 0

numrandom = (random.randint(0, 5),random.randint(0, 5),
             random.randint(0, 5),random.randint(0, 5),
             random.randint(0, 5))

print(f"{numrandom}", end=" ")
print(f"O maior número é: {max(numrandom)}")
print(f"O menor número é: {min(numrandom)}")
    
    
# for n in numrandom:
#     if n > maior:
#         maior = n
#     elif n < menor: 
#         menor = n

# print(f"O maior número é: {maior}")
# print(f"O menor número é: {menor}")
