def somar_gols(*gols: int) -> int:
    total = sum(gols)
    return total

total = somar_gols(2, 1, 3, 2)
print(total)