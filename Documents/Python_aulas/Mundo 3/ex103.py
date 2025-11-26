# Exercício Python 104: Crie um programa que tenha a função leiaInt(), 
# que vai funcionar de forma semelhante ‘a função input() do Python, 
# só que fazendo a validação para aceitar apenas um valor numérico. Ex: n = leiaInt(‘Digite um n: ‘)

def leiaInt(msg):
    while True:
        valor = input(msg)
        if valor.isnumeric():
            print("valor aceito!")
            return int(valor)
        else:
            print("valor descartado!")



num = leiaInt("Digite algo: ")
print(f"o valor digitado foi aceito e é {num}")