def montar_confronto(time_a: str, time_b: str) -> str:
    '''Monta um confronto entre dois times.

    Args:
        time_a (str): Nome do primeiro time.
        time_b (str): Nome do segundo time.

    Returns:
        str: String no formato "time_a x time_b".
    '''
    return f"{time_a} x {time_b}"


times = ["Brasil", "Argentina"]

confronto = montar_confronto(*times) 
print(confronto)