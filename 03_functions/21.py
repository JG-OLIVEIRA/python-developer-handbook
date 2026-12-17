def mostrar_jogador(**dados) -> None:
    for chave, valor in dados.items():
        print(f"{chave.capitalize()}: {valor}") 

mostrar_jogador(nome="Marta", idade=40, posicao="Atacante")