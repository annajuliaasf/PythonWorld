tupla = ("zero", "um", "dois", "três") 

while True: 
    num = int(input("Digite um número entre 0 e 20: "))

    if  0 <= num <= 20:
        print(f"Você digitou o número {tupla[num]}")
    else:
        print("Não foi possível processar.")
        break 
    
