preco = float(input("Valor das compras: R$"))

print("""Escolha a forma de pagamento:
    [1] - vista dinheiro
    [2] - vista cartao 
    [3] - em ate 2x cartao
    [4] - em 3x ou mais no cartao""")

escolha = int(input("Escolha forma de pagamento: "))

if escolha == 1:
    preco = preco * 0.9
    print("o valor a vista no dinheiro é de {}".format(preco))
    
elif escolha == 2:
    preco = preco * 0.95
    print("o valor a vista no dinheiro é de {}".format(preco))

elif escolha == 3:
    preco = preco
    print("o valor a vista no dinheiro é de {}".format(preco))
    
elif escolha == 4:
    preco = preco * 1.2
    print("o valor a vista no dinheiro é de {}".format(preco))


