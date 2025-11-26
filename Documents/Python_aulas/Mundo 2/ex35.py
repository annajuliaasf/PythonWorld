idade = int(input("coloque sua idade "))

if idade < 18: 
    tempo = 18 - idade
    print("Ainda faltam {} anos para se alistar.".format(tempo))
elif idade == 18:
    print("Está na hora de se alistar")
else:
    print("Já passou do tempo do alistamento.")