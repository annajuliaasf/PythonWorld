frase = str(input("digite uma frase: ")).strip().lower()

juntar = frase.replace(" ", "")
inverso = "" #guardar as letras que vão no for 

for pal in range(len(frase) - 1, -1, -1):
    inverso = inverso + juntar[pal]
    
if inverso == juntar:
    print("São palíndromos")
else:
    print("não são palíndromos")
