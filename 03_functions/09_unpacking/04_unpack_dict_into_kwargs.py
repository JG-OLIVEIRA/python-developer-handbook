jogador = { "nome": "Marta", "idade": 40, "posicao": "Atacante" }


def apresentar_jogador(nome: str, idade: int, posicao: str) -> None:
    '''Apresenta as informações de um jogador.

    Args:
        nome (str): Nome do jogador.
        idade (int): Idade do jogador.
        posicao (str): Posição do jogador.
    '''
    print(f"Nome: {nome}")
    print(f"Idade: {idade}")
    print(f"Posição: {posicao}")

apresentar_jogador(**jogador)

# Por que as chaves do dicionário precisam possuir os mesmos nomes dos parâmetros da função?
# Resposta: Quando usamos o desempacotamento de dicionário (**jogador), o Python associa cada valor do dicionário ao parâmetro da função que possui o mesmo nome da chave. 
# Se os nomes não coincidirem, o Python não saberá a qual parâmetro atribuir cada valor, resultando em um erro.