def criar_jogador( nome: str, *, posicao: str, numero: int, titular: bool = False ) -> str: 
    '''
    Cria um registro de jogador de futebol.

    Args:
        nome (str): Nome do jogador.
        posicao (str): Posição do jogador.
        numero (int): Número da camisa do jogador.
        titular (bool, optional): Indica se o jogador é titular. Padrão é False.

    Returns:
        str: Informações do jogador formatadas como "nome - posicao - numero - titular".
    '''
    return f"{nome} - {posicao} - {numero} - {'Titular' if titular else 'Reserva'}"

print(criar_jogador("Marta", posicao="Atacante", numero=10) )
print(criar_jogador("Marta", posicao="Atacante", numero=10, titular=True))
print(criar_jogador("Marta", "Atacante", 10))


# posicao e numero não podem ser passados por posição por causa do * na assinatura da função que obriga esses parâmetros a serem nomeados.