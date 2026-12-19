def converter_celsius_para_fahrenheit(celsius: float) -> float:
    """
    Converte uma temperatura de Celsius para Fahrenheit.

    Args:
        celsius (float): Temperatura em graus Celsius.

    Returns:
        float: Temperatura convertida em graus Fahrenheit.
    """
    return (celsius * 9/5) + 32

temperatura_fahrenheit = converter_celsius_para_fahrenheit(25.0)
print(f"A temperatura em Fahrenheit é {temperatura_fahrenheit:.2f}")