def calcular_media(nota1: float, nota2: float, nota3: float, bonus: float = 0) -> float:
    '''Calcula a média de três notas, considerando um bônus opcional.

    Args:
        nota1 (float): Primeira nota.
        nota2 (float): Segunda nota.
        nota3 (float): Terceira nota.
        bonus (float, opcional): Bônus a ser adicionado à média. Padrão é 0.

    Returns:
        float: Média das notas mais o bônus.
    '''
    return (nota1 + nota2 + nota3) / 3 + bonus


notas = [8.5, 7.0, 9.5]
resultado = calcular_media(*notas) 
print(resultado)

notas = [8.5, 7.0, 9.5, 10.0]

resultado = calcular_media(*notas)
print(resultado)

# Explique por que o quarto valor deixa de representar uma nota e passa a ocupar o parâmetro bonus.
# Resposta: A função calcular_media foi definida para receber três notas obrigatórias (nota1, nota2, nota3) e um bônus opcional (bonus). 
# Quando passamos quatro valores usando o desempacotamento (*notas), os três primeiros valores são atribuídos às três notas obrigatórias, 
# e o quarto valor é automaticamente atribuído ao parâmetro bônus, pois ele é o próximo parâmetro na definição da função.