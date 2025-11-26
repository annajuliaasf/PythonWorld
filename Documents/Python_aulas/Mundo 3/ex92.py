dados = dict()

dados['nome'] = str(input("digite seu nome: "))
dados['nascimento'] = int(input("digite seu nascimento: "))
dados['ctps'] = int(input("digite o num da sua carteira de trabalho:"))

if dados['ctps'] != 0:
    dados['contratacao'] = int(input("digite o ano de contratação: "))
    dados['salario'] = float(input("digite o salário: "))
else: 
    print("não tem")
    
idade = 2025 - dados['nascimento'] 

#precisa trabalhar por 35 anos
anocontratacao = 2025 - dados['contratacao'] 
aposentadoria = 35 - anocontratacao 

print(f"- o nome é {dados['nome']}-")
print(f"- a idade é {idade}")
print(f"- o ctps é {dados['ctps']}-")
print(f"- o salário é {dados['salario']}-")
print(f"- a aposentadoria é daqui a {aposentadoria} anos-")
