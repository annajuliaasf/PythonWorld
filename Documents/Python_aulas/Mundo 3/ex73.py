times = ("Flamengo", "Palmeiras", "Cruzeiro", "Mirassol", "Bahia", "Botafogo", "São Paulo", 
         "Red Bull Bragantino", "Corinthians", "Fluminense", "Ceará", "Internacional", "América-MG", 
         "Grêmio", "Vasco da Gama", "Santos", "Vitória", "Juventude", "Fortaleza", "Sport Recife")

print(f"Os cinco primeiro times são: {times[0:5]}")
print(f"Os últimos 4 colocados são: {times[-4:]}")
print(f"Os times sorteados são: {sorted(times)}")

if "Flamengo" in times:
    print(f"O flamengo está na posição {times.index('Flamengo')}")
else:
    print("Não está classificado.")