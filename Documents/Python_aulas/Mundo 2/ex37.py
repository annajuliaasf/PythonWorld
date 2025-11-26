ano = int(input("Digite o ano de nascimento: "))

idade = 2025 - ano

if idade <= 9:
    print("Mirim")
elif idade <= 14:
    print("Junior")
elif idade <= 25:
    print("Senior")
else:
    print("Master")