def registrar_partida(time_a, time_b, *eventos, **informacoes):
    print(f"Partida: {time_a} x {time_b}")
    if eventos:
        print("Eventos:")
        for evento in eventos:
            print(f"- {evento}")
    if informacoes:
        print("Informações adicionais:")
        for chave, valor in informacoes.items():
            print(f"{chave.capitalize()}: {valor}")

registrar_partida("Brasil", "Argentina", "Gol do Brasil", "Cartão amarelo", "Gol da Argentina", estadio="Maracanã", publico=70000 )