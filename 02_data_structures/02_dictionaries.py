selecao = input("Seleção mandante")
selecao_visitante = input("Seleção visitante")

while True:
    try:
        gols_mandante = int(input("Gols da seleção mandante"))
        gols_visitante = int(input("Gols da seleção visitante"))
        break
    except ValueError:
        print("Por favor, insira um número válido para os gols.")

data = {
    "selecao": selecao,
    "selecao_visitante": selecao_visitante,
    "gols_mandante": gols_mandante,
    "gols_visitante": gols_visitante
}

for key, value in data.items():
    print(f"{key}: {value}")

if gols_mandante > gols_visitante:
    print("A seleção mandante venceu.")
elif gols_mandante < gols_visitante:
    print("A seleção visitante venceu.")
else:
    print("O jogo terminou empatado.")