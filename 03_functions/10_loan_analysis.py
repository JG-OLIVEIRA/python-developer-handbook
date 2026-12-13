def calcular_comprometimento_renda(renda_mensal: float, valor_emprestimo: float) -> float:
    """
    Calcula o comprometimento da renda com base no valor do empréstimo.

    Args:
        renda_mensal (float): Renda mensal.
        valor_emprestimo (float): Valor do empréstimo.

    Returns:
        float: Percentual da renda comprometida.
    """
    return (valor_emprestimo / renda_mensal) * 100

def analisar_emprestimo(renda_mensal: float, valor_emprestimo: float) -> None:
    """
    Analisa o empréstimo com base no comprometimento da renda.

    Args:
        renda_mensal (float): Renda mensal.
        valor_emprestimo (float): Valor do empréstimo.
    """
    comprometimento = calcular_comprometimento_renda(renda_mensal, valor_emprestimo)
    if comprometimento > 40:
        return "Recusado"
    elif comprometimento <= 40 and valor_emprestimo > 5 * renda_mensal:
        return "Análise manual"
    else:
        return "Aprovado"

def calcular_total_pagamento(valor_parcela: float, numero_parcelas: int) -> float:
    """
    Calcula o total a ser pago com base no valor da parcela e no número de parcelas.

    Args:
        valor_parcela (float): Valor de cada parcela.
        numero_parcelas (int): Número de parcelas.

    Returns:
        float: Total a ser pago.
    """
    return valor_parcela * numero_parcelas

def exibir_resultado(valor_solicitado: float, percentual_comprometimento: float, total_pago: float, resultado_analise: str) -> None:
    print("--- Análise do empréstimo ---")
    print(f"Valor solicitado: R$ {valor_solicitado:.2f}")
    print(f"Comprometimento da renda: {percentual_comprometimento:.1f}%")
    print(f"Total a pagar: R$ {total_pago:.2f}")
    print()
    print(f"Resultado: {resultado_analise}")


valor_solicitado = 15000.00
renda_mensal = 5000
percentual_comprometimento = calcular_comprometimento_renda(renda_mensal, valor_solicitado)
total_pago = calcular_total_pagamento(1200, 12)
resultado_analise = analisar_emprestimo(renda_mensal, valor_solicitado)

exibir_resultado(valor_solicitado, percentual_comprometimento, total_pago, resultado_analise)