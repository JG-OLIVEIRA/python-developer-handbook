def calcular_percentual_meta(valor_meta: float, valor_vendido: float) -> float:
    """
    Calcula o percentual da meta atingida com base no valor vendido.

    Args:
        valor_meta (float): Valor da meta.
        valor_vendido (float): Valor vendido.

    Returns:
        float: Percentual da meta atingida.
    """
    return (valor_vendido / valor_meta) * 100

def exibir_status_meta(percentual: float) -> None:
    """
    Exibe o status da meta com base no percentual atingido.

    Args:
        percentual (float): Percentual da meta atingida.
    """
    if percentual >= 100:
        print(f"Meta atingida!")
    else:
        print(f"Meta não atingida")

percentual = calcular_percentual_meta(10000.0, 7500.0)
exibir_status_meta(percentual)