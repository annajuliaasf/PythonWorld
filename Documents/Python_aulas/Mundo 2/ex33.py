num = int(input("digite um numero inteiro: "))

print("""Escolha uma das bases para conversão: 
[1] - binário 
[2] - octal 
[3] - hexadecimal """)

opcao = int(input("escolha uma das bases: "))

if opcao == 1: 
    print("{} convertido para binário é {}".format(num, bin(num)))
    
elif opcao == 2: 
    print("{} convertido para octal é {}".format(num, oct(num)))
    
elif opcao == 3:
    print("{} convertido para hexadecimal é {}".format(num, hex(num)))

else:
    print("Erro!!")