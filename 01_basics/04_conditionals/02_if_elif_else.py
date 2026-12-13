gols = 0

for i in range(5):
    resultado = input("Resultado da cobrança: gol ou perdeu? ")
    if resultado == "gol":
        gols += 1
    elif resultado == "perdeu":
        pass
    else:
        print("Opção não reconhecida.")

if gols >= 4:
    print("Ótimo desempenho nos pênaltis!")
elif gols >= 2:
    print("Desempenho regular nos pênaltis.")
else:
    print("Desempenho ruim nos pênaltis.")

print(f"Total de gols: {gols}")