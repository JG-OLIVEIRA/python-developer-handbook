def calcular_valor_total(preco: float, quantidade: int, desconto: float) -> float:
    """
    Calcula o valor total de um pedido considerando preço, quantidade e desconto.

    Args:
        preco (float): Preço unitário do item.
        quantidade (int): Quantidade de itens.
        desconto (float): Desconto aplicado (valor entre 0 e 1).

    Returns:
        float: Valor total do pedido após aplicar o desconto.
    """
    return preco * quantidade * (1 - desconto)

def exibir_resumo_pedido(pedido: int, valor_final: float) -> None:
    """
    Exibe um resumo do pedido com o valor final.

    Args:
        pedido (int): Número do pedido.
        valor_final (float): Valor final do pedido.
    """
    print(f"Pedido #{pedido} finalizado. Total: R$ {valor_final:.2f}")

total = calcular_valor_total(100.0, 5, 0.1)
exibir_resumo_pedido(1, total)