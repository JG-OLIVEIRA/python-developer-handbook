def registrar_jogo(mandante: str, visitante: str, /, competicao: str, *eventos: str, estadio: str, encerrado: bool = True, **informacoes ) -> dict:
    '''
    Registra informações de um jogo de futebol.

    Args:
        mandante (str): Nome do time mandante.
        visitante (str): Nome do time visitante.
        competicao (str): Nome da competição.
        *eventos (str): Eventos ocorridos no jogo.
        estadio (str): Nome do estádio.
        encerrado (bool, optional): Indica se o jogo foi encerrado. Padrão é True.
        **informacoes: Informações adicionais sobre o jogo.

    Returns:
        dict: Dicionário contendo as informações do jogo.
    '''
    return {
        "mandante": mandante,
        "visitante": visitante,
        "competicao": competicao,
        "eventos": eventos,
        "estadio": estadio,
        "encerrado": encerrado,
        "informacoes": informacoes
    }

print(registrar_jogo( "Brasil", "Argentina", "Copa do Mundo", "Gol do Brasil", "Cartão amarelo", "Substituição", estadio="Maracanã", publico=70000, transmissao="TV"))

times = ["França", "Espanha"]
dados = { "estadio": "Stade de France", "publico": 65000, "transmissao": "Streaming" }

print(registrar_jogo(*times, "Eurocopa", "Gol da França", "Cartão vermelho", **dados))

# mandante e visitante são parâmetros posicionais obrigatórios (antes do /)
# competicao é um parâmetro posicional ou nomeado
# *eventos captura todos os argumentos posicionais adicionais como uma tupla
# estadio é um parâmetro nomeado obrigatório
# encerrado é um parâmetro nomeado opcional com valor padrão True
# **informacoes captura todos os argumentos nomeados adicionais como um dicionário


# - *eventos na definição da função indica que todos os argumentos posicionais adicionais fornecidos após os parâmetros obrigatórios serão capturados como uma tupla chamada eventos.
# - *times na chamada da função desempacota a lista times em argumentos posicionais individuais.
# - **informacoes na definição da função indica que todos os argumentos nomeados adicionais serão capturados como um dicionário chamado informacoes.
# - **dados na chamada da função desempacota o dicionário dados em argumentos nomeados individuais.