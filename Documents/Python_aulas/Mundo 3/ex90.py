dadosaluno = dict()

dadosaluno['nome'] = str(input("digite seu nome: "))
dadosaluno['media'] = int(input("digite a media do aluno: "))

if dadosaluno['media'] < 6:
    print("REPROVADO")
    dadosaluno['media'] = 'REPROVADO'
else:
    print("APROVADO")
    dadosaluno['media'] = 'APROVADO'

print(dadosaluno)