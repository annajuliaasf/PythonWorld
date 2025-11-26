salario = float(input("Coloque o valor do salário: "))

if salario > 1250.00:
    salario = salario * 1.1
    print("o novo salario é: {}".format(salario))
else:
    salario = salario * 1.15
    print("o novo salário é: {}".format(salario))