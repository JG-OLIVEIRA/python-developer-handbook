pontos = 7
vitorias = 2
saldo_gols = 4

print("A seleção possui mais de 5 pontos?", pontos > 5)
print("A seleção possui exatamente 3 vitórias?", vitorias == 3)
print("O saldo de gols é maior ou igual a 0?", saldo_gols >= 0)
print("A seleção possui mais de 5 pontos e saldo de gols positivo?", pontos > 5 and saldo_gols > 0)
print("A seleção possui 3 vitórias ou mais de 6 pontos?", vitorias == 3 or pontos > 6)
print("A seleção possui mais de 5 pontos ou saldo de gols positivo?", pontos > 5 or saldo_gols > 0)