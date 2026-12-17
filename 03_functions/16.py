def registrar_jogador(
       nome: str, 
       posicao: str="Não informada", 
       titular: bool=False
    ) -> None:
    print(f"Jogador: {nome} | Posição: {posicao} | Titular: {titular}")

registrar_jogador("Marta") 
registrar_jogador("Marta", "Atacante") 
registrar_jogador("Marta", "Atacante", True)