expressao = str(input("Digite uma expressao: "))
lista = []

for c in expressao:
    if c == "(":
        lista.append("(")
    elif c == ")":
        if len(lista) > 0:
            lista.pop()
        else: 
            lista.append(")")
            break 

if len(lista) == 0:
    print("Expressão valida")
else:
    print("Expressão errada")