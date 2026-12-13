lista_figurinhas = []

print("1 - Adicionar figurinha")
print("2 - Remover figurinha")
print("3 - Buscar figurinha")
print("4 - Mostrar álbum")
print("5 - Encerrar")

while True:
    opcao = input("Escolha uma opção:")
    if opcao == "5":
        break
    elif opcao == "1":
        figurinha = input("Digite o nome da figurinha para adicionar: ")
        lista_figurinhas.append(figurinha)
        print(f"Figurinha {figurinha} adicionada.")
    elif opcao == "2":
        figurinha = input("Digite o nome da figurinha para remover: ")
        if figurinha in lista_figurinhas:
            lista_figurinhas.remove(figurinha)
            print(f"Figurinha {figurinha} removida.")
        else:
            print(f"Figurinha {figurinha} não encontrada.")
    elif opcao == "3":
        figurinha = input("Digite o nome da figurinha para buscar: ")
        if figurinha in lista_figurinhas:
            print(f"Figurinha {figurinha} encontrada.")
        else:
            print(f"Figurinha {figurinha} não encontrada.")
    elif opcao == "4":
        print("Álbum de figurinhas:")
        for figurinha in lista_figurinhas:
            print(figurinha)    
    else:
        print("Opção inválida")