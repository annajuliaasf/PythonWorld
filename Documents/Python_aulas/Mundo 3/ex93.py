jogador = dict()
gols = list()

jogador['nome'] = str(input("digite seu nome: "))
jogador['partidas'] = int(input('quantas partidas voce jogou? '))

for c in range(jogador['partidas']):
    gol = int(input(f"quantos gols fez na partida? "))
    gols.append(gol)
    
jogador['gols'] = gols
    
print(jogador)