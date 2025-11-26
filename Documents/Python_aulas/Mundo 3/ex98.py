def maior(* num):
    cont = maior = 0 
    for v in num:
        print(f"a ordem dos valores é: {v}")
        if cont == 0:
            maior = v
        else: 
            if v > maior:
                maior = v
        cont += 1
        

maior(2, 5, 10)