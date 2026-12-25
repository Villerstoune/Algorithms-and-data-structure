from functools import reduce
from operator import xor

FIRST, SECOND = "Первый", "Второй"

def nim_sum(piles):
    return reduce(xor, piles, 0)

def solve_normal(piles):
    s = nim_sum(piles)
    if s == 0:
        return SECOND, None
    for idx, p in enumerate(piles):
        if (p ^ s) < p:
            return FIRST, (idx, p - (p ^ s))

def solve_misere(piles):
    if max(piles) <= 1:
        return FIRST if len(piles) % 2 == 0 else SECOND
    return FIRST if nim_sum(piles) else SECOND

piles = [7, 7, 7]
winner, move = solve_normal(piles)
print("Классический Ним (7, 7, 7):")
print(f"  Ним-сумма = {nim_sum(piles)}, побеждает: {winner}")
if move:
    print(f"  Нужный ход: из кучки {move[0]+1} взять {move[1]}")

print("\nНим в режиме misère (7, 7, 7):")
print(f"  Побеждает: {solve_misere(piles)}")

print("\nТестирование solve_misere:")
tests = [[1, 1, 1], [1, 1], [2, 2], [3, 4, 5], [1, 2, 3]]
for t in tests:
    print(f"  {tuple(t)}: побеждает {solve_misere(t)}")
