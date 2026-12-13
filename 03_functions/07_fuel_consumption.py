def calcular_consumo_medio(distancia: float, combustivel: float) -> float:
    """
    Calcula o consumo médio de combustível de um veículo.

    Args:
        distancia (float): Distância percorrida em quilômetros.
        combustivel (float): Quantidade de combustível consumida em litros.

    Returns:
        float: Consumo médio em km/l.
    """
    return distancia / combustivel

def exibir_consumo(resultado: float) -> None:
    """
    Exibe o consumo médio de combustível.

    Args:
        resultado (float): Consumo médio em km/l.
    """
    print(f"Consumo médio: {resultado} km/l")

consumo = calcular_consumo_medio(420.0, 35.0)
exibir_consumo(consumo)