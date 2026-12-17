def listar_jogadores(*jogadores):
    for jogador in jogadores:
        print(f"Jogador: {jogador}")

    
listar_jogadores("Marta")
listar_jogadores("Marta", "Vini Jr", "Alisson")