def voto(ano):
    idade = 2025 - ano
    
    if idade < 16:
        return(f"NEGADO")
    elif idade >= 16 and idade < 18:
        return(f"OPCIONAL")
    else: 
        return(f"OBRIGATÓRIO")


ano = int(input("digite seu ano de nascimento: "))
print("sua situação de voto é", {voto(ano)})