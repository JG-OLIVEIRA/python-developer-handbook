def configurar_camisa(
    nome: str,
    numero: int,
    tamanho: str="M",
    cor: str="amarela"
    ) -> None:
    print(f"Jogador: {nome} | Número: {numero} | Tamanho: {tamanho} | Cor: {cor}")

configurar_camisa("Marta", 10, cor="azul")