def registrar_gol(
        jogador: str,
        time: str,
        minuto: int
    ) -> None:
    print(f"{jogador} marcou para o {time} aos {minuto} minutos.")

registrar_gol("Alisson","Liverpool", minuto=33)