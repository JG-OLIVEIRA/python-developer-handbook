jogadores = []

quantidade = int(input("Digite a quantidade de jogadores: "))

for i in range(quantidade):
    nome = input(f"Digite o nome do jogador {i+1}: ")
    selecao = input(f"Digite a seleção do jogador {i+1}: ")
    try:
        gols = int(input(f"Digite a quantidade de gols do jogador {i+1}: "))
        jogadores.append({"nome": nome, "selecao": selecao, "gols": gols})
    except ValueError:
        print("Quantidade de gols inválida. Tente novamente.")
        continue

print("Lista de jogadores:")
for jogador in jogadores:
    print(f"Nome: {jogador['nome']}, Seleção: {jogador['selecao']}, Gols: {jogador['gols']}")

print("Jogador com mais gols:")
gols_max = -1
jogador_mais_gols = None
for jogador in jogadores:
    if jogador['gols'] > gols_max:
        gols_max = jogador['gols']
        jogador_mais_gols = jogador

if jogador_mais_gols:
    print(f"Nome: {jogador_mais_gols['nome']}, Seleção: {jogador_mais_gols['selecao']}, Gols: {jogador_mais_gols['gols']}")
else:
    print("Nenhum jogador cadastrado.")

media_gols = 0
for jogador in jogadores:
    media_gols += jogador['gols']

if jogadores:
    media_gols /= len(jogadores)
    print(media_gols)
    print(f"Média de gols: {media_gols}")
else:
    print("Nenhum jogador cadastrado.")
