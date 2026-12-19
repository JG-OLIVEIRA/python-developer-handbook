def convocar_selecao(pais, *jogadores):
    print(f"Seleção do {pais}:")
    for jogador in jogadores:
        print(f"- {jogador}")


convocar_selecao("Brasil", "Alisson", "Marquinhos", "Bruno Guimarães", "Vini Jr")