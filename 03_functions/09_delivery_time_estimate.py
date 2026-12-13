def calcular_tempo_estimado(distancia: float, velocidade: float) -> float:
    """
    Calcula o tempo estimado de viagem com base na distância e velocidade.

    Args:
        distancia (float): Distância a ser percorrida em quilômetros.
        velocidade (float): Velocidade média em km/h.

    Returns:
        float: Tempo estimado de viagem em horas.
    """
    return distancia / velocidade

def classificar_entrega(tempo: float) -> str:
    """
    Classifica a entrega com base no tempo estimado.

    Args:
        tempo (float): Tempo estimado de viagem em horas.

    Returns:
        str: Classificação da entrega.
    """
    if tempo <= 1:
        return "Entrega rápida"
    elif tempo <= 3:
        return "Entrega normal"
    else:
        return "Entrega demorada"
    
def exibir_resumo_entrega(distancia: float, velocidade: float) -> None:
    """
    Exibe o resumo da entrega com base na distância e velocidade.

    Args:
        distancia (float): Distância a ser percorrida em quilômetros.
        velocidade (float): Velocidade média em km/h.
    """
    tempo = calcular_tempo_estimado(distancia, velocidade)
    classificacao = classificar_entrega(tempo)
    print(f"Tempo estimado: {tempo:.2f} horas")
    print(f"Classificação da entrega: {classificacao}")