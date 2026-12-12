posicao = input("Digite a posição do jogador: ")

match posicao:
    case "goleiro":
        print("Responsável principalmente por defender o gol.")
    case "defesa":
        print("Responsável por proteger a área defensiva e impedir ataques adversários.")
    case "meio":
        print("Responsável por organizar o jogo e fazer a ligação entre defesa e ataque.")
    case "ataque":
        print("Responsável principalmente pela criação e finalização das jogadas ofensivas.")
    case _:
        print("Posição inválida.")