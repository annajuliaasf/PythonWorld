valor = float(input("Qual o valor da casa? "))
salario = float(input("Qual seu salário? "))
tempo = float(input("Em quantos anos você pagará? "))

meses = tempo * 12 
prestacao = valor / meses

if prestacao > 1.3*salario: 
    print("Empréstimo negado.")
elif prestacao < 1.3*salario: 
    print("o valor das prestações são: {}".format(prestacao))
    