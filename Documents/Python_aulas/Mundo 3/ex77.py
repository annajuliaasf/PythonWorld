palavras = ("amor", "amizade", "gato", "cachorro",
            "pao", "oleo", "sal", "agua", "caderno",
            "jiboia", "cobra", "azul", "panetone")

for p in palavras: 
    print(f"Na palavra {p} temos: ")
    for vogais in p:
        if vogais in "aeiou":
            print(vogais)