media = 0 
somaidade = 0
hmaisvelho = 0 
idademulheres = 0

for dados in range(1,5):
    print("Pessoa {}: ".format(dados))
    nome = str(input("Digite o nome: "))
    idade = int(input("Digite a idade: "))
    sexo = str(input("Digite o sexo: [F/M] "))
    
    somaidade = somaidade + idade
    
    if dados == 1 and sexo in "Mm":
        hmaisvelho = idade 
    elif idade > hmaisvelho:
        hmaisvelho = idade 
    
    if sexo in "Ff" and idade < 20:
        idademulheres = idademulheres + 1 #conta quantas mulheres mais novas tem
         
media = somaidade / 4
print("A media de idades é {}".format(media))
print("O homem mais velho é: {}".format(hmaisvelho))
print("{} mulheres tem menos de 20 anos".format(idademulheres))