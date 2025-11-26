# Exercício Python 104: Crie um programa que tenha a função leiaInt(), 
# que vai funcionar de forma semelhante ‘a função input() do Python, 
# só que fazendo a validação para aceitar apenas um valor numérico. Ex: n = leiaInt(‘Digite um n: ‘)

def leiaInt(msg):
    while True:
        try:
            valor = int(input(msg))
            # if valor.isnumeric():
            #     print("valor aceito!")
            #     return int(valor)
        except(ValueError, TypeError):
            print("valor descartado!")
        else: 
            return valor
        
def leiaFloat(msg):
    while True: 
        try: 
            valor = float(input(msg))
        except(ValueError, TypeError):
            print("valor não é um float")
        else:
            return valor            

num = leiaInt("Digite valor int: ")
val = leiaFloat("Digite um valor float: ")
print(f"o valor digitado foi aceito e é {num}")
print(f"o valor digitado foi aceito e é {val}")