def registrar_placar(time_a: str, time_b: str, /, gols_a: int, gols_b: int ) -> str:
    '''
    Registra o placar de uma partida entre dois times.

    Args:
        time_a (str): Nome do time A.
        time_b (str): Nome do time B.
        gols_a (int): Gols marcados pelo time A.
        gols_b (int): Gols marcados pelo time B.

    Returns:
        str: Placar formatado como "time_a gols_a x gols_b time_b".
    '''
    return f"{time_a} {gols_a} x {gols_b} {time_b}"

print(registrar_placar("Brasil", "Argentina", gols_a=2, gols_b=1))

print(registrar_placar(time_a="Brasil", time_b="Argentina", gols_a=2, gols_b=1))

# A função do / na assinatura indica que os parâmetros antes do / são posicionais obrigatórios.