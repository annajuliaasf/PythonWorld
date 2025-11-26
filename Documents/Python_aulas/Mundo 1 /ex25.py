velocidade = int(input("leia a velocidade do carro: "))
if velocidade <= 80:
    print("Não foi multado")
elif velocidade > 80:
    excesso = velocidade - 80
    multa = excesso * 7
    print("você foi multado em: {}".format(multa))
