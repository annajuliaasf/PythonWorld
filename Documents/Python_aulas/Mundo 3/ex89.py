i = 0
alunos = []
dados = []
boletim = []
while True: 
    nome = str(input("digite seu nome: "))
    nota1 = float(input("Digite sua nota 1: "))
    nota2 = float(input("Digite sua nota 2: "))
    
    alunos.append(nome)
    alunos.append(nota1)
    alunos.append(nota2)
    dados.append(alunos[:])
    alunos.clear()
    
    media = (nota1 + nota2)/2
    boletim.append(media)
    
    continuar = str(input("Você quer continuar? [S/N] "))
    if continuar in "Ss":
        continue
    else:
        break


for p, v in enumerate(boletim):
    print(f"o aluno na posição {p}, {nome} tirou {nota1} e {nota2} e obteve média {media}")
