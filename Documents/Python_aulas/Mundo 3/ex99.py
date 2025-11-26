import random 

numeros = list()

def sorteia(lista):
    for v in range(0, 5):
        sortear = random.randint(0, 10)
        
        numeros.append(sortear)
        print(f"os numeros são: {sortear}")
    print(f"a lista é {numeros}")
        
def somaPar(lista): 
    soma = 0
    for sum in numeros:
        if sum % 2 == 0:
            soma += sum
    print(f" a soma dos números é: {soma}")
    
    
sorteia(numeros)
somaPar(numeros)