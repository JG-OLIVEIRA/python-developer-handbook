def cadastrar_time(nome, **informacoes):
    print(f"Time: {nome}")
    for chave, valor in informacoes.items():
        print(f"{chave.capitalize()}: {valor}")

cadastrar_time("Brasil", tecnico="Carlo Ancelotti", continente="América do Sul", titulos=5)