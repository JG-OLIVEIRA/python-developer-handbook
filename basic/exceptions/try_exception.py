isRunning = True

while isRunning:
    try:
        idade = int(input("Digite a idade: "))
        print("Idade registrada com sucesso.")
        isRunning = False
    except ValueError:
        print("Digite a idade utilizando apenas números.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")