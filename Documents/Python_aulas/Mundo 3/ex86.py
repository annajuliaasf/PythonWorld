matriz = []
linha1 = []
linha2 = []
linha3 = []

for i in range(0, 3): 
    num = int(input("Digite um número: "))
    linha1.append(num)
matriz.append(linha1)
    
for i in range(0, 3):
    num = int(input("Digite um número: "))
    linha2.append(num)
matriz.append(linha2)
    
for i in range(0, 3):
    num = int(input("Digite um número: "))
    linha3.append(num)
matriz.append(linha3)

for format in matriz: 
    print(f"[{linha1[0]}][{linha2[1]}][{linha3[2]}]")
        
        
    