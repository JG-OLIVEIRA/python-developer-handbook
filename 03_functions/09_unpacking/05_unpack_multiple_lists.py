def calcular_total_gols(*gols: int) -> int:
    '''Calcula o total de gols.

    Args:
        *gols (int): Gols marcados em diferentes partidas.

    Returns:
        int: Total de gols.
    '''
    return sum(gols)

primeiro_tempo = [1, 2, 1]
segundo_tempo = [2, 1]

total = calcular_total_gols(*primeiro_tempo, *segundo_tempo) 
print(total)


'''
A diferença entre 'def calcular_total_gols(*gols)' e 'calcular_total_gols(*primeiro_tempo)' é que na definição da função usamos *gols para indicar que ela pode receber um número variável de argumentos posicionais, 
enquanto ao chamar a função usamos *primeiro_tempo para desempacotar a lista e passar seus elementos como argumentos individuais.
'''