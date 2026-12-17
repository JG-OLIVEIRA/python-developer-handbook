def cadastrar_jogador(
        nome: str, 
        idade: int, 
        posicao: str
    ) -> None:
    print(f"Jogador: {nome} | Idade: {idade} | Posição: {posicao}")

cadastrar_jogador(posicao="Goleiro", nome="Alisson", idade=33)
cadastrar_jogador(nome="Alisson", posicao="Goleiro", idade=33)