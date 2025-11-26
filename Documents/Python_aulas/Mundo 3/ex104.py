def notas(*valores):
    notas = dict()
    notas['total'] = len(valores)
    notas['maior'] = max(valores)
    notas['menor'] = min(valores)
    notas['media'] = sum(valores) / len(valores)
    
    if notas['media'] < 6:
        notas['situação'] = 'REPROVADO'
    else:
        notas['situação'] = 'APROVADO'
    
    return notas
    

numeros = notas(5, 10, 7, 8, 9)
print(numeros)
