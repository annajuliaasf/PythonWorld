def contador(inicio, fim, passo):
    print(f"a contagem vai de {inicio} até {fim} pulando de {passo}")
    
    if inicio < fim: 
        cont = inicio
        while cont <= fim: 
            print(cont)
            cont += passo
    
    
    else:
        cont = inicio
        while cont >= fim:
            print(cont)
            cont -= passo
            
            

contador(1,9,1)
contador(10,0,2)