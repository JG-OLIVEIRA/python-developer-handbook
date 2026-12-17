def criar_partida(
        time_a: str,
        time_b: str,
        estadio: str = "Estádio Nacional"   
    ) -> None:
    print(f"Partida: {time_a} x {time_b} no estádio {estadio}")

criar_partida(time_a="Barcelona", time_b="Real Madrid")
criar_partida(time_a="Liverpool", time_b="Manchester United", estadio="Anfield")