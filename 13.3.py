from itertools import permutations, product

def pure_nash(game):
    rows, cols = range(len(game)), range(len(game[0]))
    return [
        (r, c) for r, c in product(rows, cols)
        if game[r][c][0] == max(game[k][c][0] for k in rows)
        and game[r][c][1] == max(game[r][k][1] for k in cols)
    ]

def dominates(first, second):
    pairs = list(zip(first, second))
    return all(x >= y for x, y in pairs) and any(x > y for x, y in pairs)

def show_dominance(player, payoffs, names):
    print(f"Доминирования у игрока {player}:")
    found = [(i, k) for i, k in permutations(range(len(names)), 2)
             if dominates(payoffs[i], payoffs[k])]
    for i, k in found:
        print(f"  {names[i]} доминирует {names[k]}")
    if not found:
        print("  отсутствуют")

game = [
    [(5, 5), (0, 3), (4, 2)],
    [(3, 0), (4, 4), (1, 5)],
    [(2, 4), (5, 1), (3, 3)],
]
rows = ["Top", "Middle", "Bottom"]
cols = ["Left", "Center", "Right"]

print("Равновесия Нэша в чистых стратегиях:")
for r, c in pure_nash(game):
    print(f"  ({rows[r]}, {cols[c]}) = {game[r][c]}")
print()
show_dominance("A", [[cell[0] for cell in row] for row in game], rows)
show_dominance("B", [[cell[1] for cell in col] for col in zip(*game)], cols)

print("\nДоминируемых стратегий нет, поэтому свести игру к 2x2 нельзя.")
print("Формула смешанного равновесия 2x2 здесь не применяется (игра остаётся 3x3).")
