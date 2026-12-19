figurinhas = []

while True:
    resposta = input("Digite a figurinha da copa: (caso queira encerrar, digite 'fim') ")
    if resposta == "fim":
        break
    elif resposta == "":
        print("Não é permitido que o usuário cadastre uma figurinha vazia.")
    else:
        figurinhas.append(resposta)

for figurinha in figurinhas:
    print(f"Figurinha registrada:", figurinha)

print("Total de figurinhas registradas:", len(figurinhas))
print("A primeira figurinha registrada:", figurinhas[0])
print("A última figurinha registrada:", figurinhas[-1])