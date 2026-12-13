def calcular_media_avaliacoes(P1: float, P2: float, P3: float) -> float:
    """
    Calcula a média das três avaliações fornecidas.

    Args:
        P1 (float): Nota da primeira avaliação.
        P2 (float): Nota da segunda avaliação.
        P3 (float): Nota da terceira avaliação.

    Returns:
        float: A média das três avaliações.
    """
    return (P1 + P2 + P3) / 3

media = calcular_media_avaliacoes(7.5, 8.0, 9.0)
print(f"A média das avaliações é {media:.2f}")