set_selecoes = set()

for i in range(8):
    nome = input("Digite um nome de uma seleção: ")
    set_selecoes.add(nome)

print("As seleções classificadas: ", set_selecoes)
print("Número de seleções diferentes que foram cadastradas.", len(set_selecoes))

nome = input("Digite o nome de uma seleção para verificar se está classificada: ")

if nome in set_selecoes:
    print(f"A seleção {nome} está classificada.")
else:
    print(f"A seleção {nome} não está classificada.")


# o Set não permite elementos duplicados, então mesmo que o usuário digite o mesmo nome mais de uma vez, ele será armazenado apenas uma vez.