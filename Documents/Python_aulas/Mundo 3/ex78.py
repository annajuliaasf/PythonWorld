i = 0 
lista = []

while i < 5:
    leia = int(input("Digite um número: "))
    lista.append(leia)
    i += 1
        
print("A lista é: ", lista, end=" ")
print("O maior valor é", max(lista))
print("O menor valor é ", min(lista))

# maior = lista[0]
# menor = lista[0]

# #maior e menor valor 
# for v in lista:
#     if v < menor: 
#         menor = v
#     elif v > maior:
#         maior = v

# print(f"O menor valor é {menor}")
# print(f"O maior valor é {maior}")

# valores = []
# valores.append(0)
# valores.append(1)
# valores.append(2)

# for c, v in enumerate(valores):
#     print(f"a posição é {c} e o valor é {v}")