distancia = int(input("qual a distância em Km? "))
if distancia <= 200:
    km = distancia * 0.50
    print("O valor da viagem é {}".format(km))
else:
    km1 = distancia * 0.45
    print("O valor da viagem é {}".format(km1))