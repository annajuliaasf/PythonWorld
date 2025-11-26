import random

jogo = dict()

for j in range(1, 5):
    jogo[f'valdado{j}'] = random.randint(1,6)
    
    vencedormaior = max(jogo.values())
    
    print(f"o jogador {j} jogou {jogo[f'valdado{j}']}")
    
    ordem = sorted(jogo.values())
    
print(f"o maior valor foi {vencedormaior}")
print(f"{ordem}")