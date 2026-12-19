jogos = []

while True:
    selecao_mandante = input("Digite a seleção mandante: ")
    selecao_visitante = input("Digite a seleção visitante: ")
    try:
        gols_selecao_mandante = int(input("Digite os gols da seleção mandante: "))
        gols_selecao_visitante = int(input("Digite os gols da seleção visitante: "))
    except ValueError:
        print("Por favor, digite um número válido para os gols.")
        continue

    jogos.append({
        "selecao_mandante": selecao_mandante,
        "selecao_visitante": selecao_visitante,
        "gols_selecao_mandante": gols_selecao_mandante,
        "gols_selecao_visitante": gols_selecao_visitante
    })

    continuar = input("Deseja registrar outro jogo? (s/n): ")
    if continuar.lower() != "s":
        break

print("A quantidade de partidas cadastradas:", len(jogos))

print("Todas as partidas registradas:")
for jogo in jogos:
    print(f"{jogo['selecao_mandante']} {jogo['gols_selecao_mandante']} x {jogo['gols_selecao_visitante']} {jogo['selecao_visitante']}")

empates = 0
for jogo in jogos:
    if jogo['gols_selecao_mandante'] == jogo['gols_selecao_visitante']:
        empates += 1
print("Quantidade de partidas empatadas:", empates)


jogo_mais_gols = None
gols_max = -1
for jogo in jogos:
    total_gols = jogo['gols_selecao_mandante'] + jogo['gols_selecao_visitante']
    if total_gols > gols_max:
        gols_max = total_gols
        jogo_mais_gols = jogo

if jogo_mais_gols:
    print("Partida com o maior número de gols:")
    print(f"{jogo_mais_gols['selecao_mandante']} {jogo_mais_gols['gols_selecao_mandante']} x {jogo_mais_gols['gols_selecao_visitante']} {jogo_mais_gols['selecao_visitante']}")
else:
    print("Nenhuma partida registrada.")

soma = 0
for jogo in jogos:
    soma += jogo['gols_selecao_mandante'] + jogo['gols_selecao_visitante']
if jogos:
    media_gols = soma / len(jogos)
    print("Média de gols por partida:", media_gols)
    