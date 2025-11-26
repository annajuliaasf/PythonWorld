cont = 0 
while True: 
    num = int(input("Digite um número: "))
    
    if num < 0:
        break
    
    cont += 1 
    
    for c in range(1, 11):
        resultado = num * c
        print(f"Tabuada de {num} x {c} = {resultado}")