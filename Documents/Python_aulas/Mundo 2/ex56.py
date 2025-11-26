val1 = int(input("digite o valor 1: "))
val2 = int(input("digite o valor 2: "))


operacao = "0" 

while operacao != 5:
    operacao = str(input("""Escolha uma operação: 
    [1]- somar 
    [2]- multiplicar
    [3]- maior
    [4]- novos números
    [5]- sair do programa """))
    
    if operacao == "1":
        soma = val1 + val2
        print("A soma dos valores é: {}".format(soma))
        
    elif operacao == "2":
        multiplicar = val1 * val2
        print("A multiplicação dos números é: {}".format(multiplicar))
        
    elif operacao == "3": 
        if val1 > val2:
            print("O valor 1 é maior.")
        else:
            print("O valor 2 é maior.")        
                
    elif operacao == "4": 
        print("Digite novos valores: ")
        val1 = int(input("digite o novo valor 1: "))
        val2 = int(input("digite o novo valor 2: "))

    elif operacao == "5":
        print("Sair do programa")
    else: 
        print("Operação inválida.")
        
        
    

